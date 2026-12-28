#!/usr/bin/env python3
"""Zero-dependency multi-supplier quote normalizer & landed-cost comparator.

Converts heterogeneous industrial factory quotes (different currencies, MOQs,
tooling charges, Incoterms 2020 freight/insurance/duty/THC structures) onto one
apples-to-apples effective landed unit cost basis.

Standard library only (Python 3.9+). Zero external dependencies.
"""

from __future__ import annotations

import argparse
import csv
import io
import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

DEFAULT_FX_TO_USD = {
    "USD": 1.0,
    "EUR": 1.08,
    "CNY": 0.138,
    "GBP": 1.26,
}

HEADERS = {
    "en": ("Supplier", "Incoterm", "Landed / Unit", "Tooling / Unit", "Annual Total", "Delta vs Best", "Lead (d)", "Flags"),
    "zh": ("供应商", "贸易术语", "到岸单价", "模具分摊/件", "年度总成本", "较最低价偏差", "交期(天)", "合规提示"),
    "de": ("Lieferant", "Incoterm", "Landed / Stk.", "Werkzeug / Stk.", "Jahreskosten", "Abw. vs. Best", "Lieferzeit (T)", "Hinweise"),
    "es": ("Proveedor", "Incoterm", "Costo / Ud.", "Molde / Ud.", "Total Anual", "Var. vs. Menor", "Plazo (d)", "Alertas"),
}

FLAG_TEXT = {
    "missing_31": {
        "en": "No EN 10204 3.1 MTC",
        "zh": "缺 3.1 材质单",
        "de": "Kein EN 10204 3.1",
        "es": "Sin cert. EN 10204 3.1",
    },
    "missing_cbam": {
        "en": "No CBAM actuals",
        "zh": "缺 CBAM 实测排放",
        "de": "Keine CBAM-Echtdaten",
        "es": "Sin datos reales CBAM",
    },
    "exw_origin_risk": {
        "en": "EXW export clearance on buyer",
        "zh": "EXW 需买方承担出口清关",
        "de": "EXW: Exportabfertigung beim Käufer",
        "es": "EXW: despacho exportación a cargo comprador",
    },
    "ok": {
        "en": "Clean",
        "zh": "齐备",
        "de": "Vollständig",
        "es": "Completo",
    },
}


@dataclass(frozen=True)
class NormalizedQuote:
    supplier: str
    incoterm: str
    source_currency: str
    target_currency: str
    annual_qty: int
    moq: int
    base_unit_cost: float
    amortized_tooling_unit: float
    freight_insurance_unit: float
    duty_unit: float
    dest_thc_unit: float
    landed_unit_cost: float
    annual_landed_total: float
    delta_vs_best_pct: float
    lead_time_days: int
    flags: list[str]


def convert_currency(amount: float, src: str, dst: str, fx_to_usd: dict[str, float]) -> float:
    src_u = src.upper().strip()
    dst_u = dst.upper().strip()
    if src_u not in fx_to_usd:
        raise ValueError(f"Unsupported source currency: {src_u}")
    if dst_u not in fx_to_usd:
        raise ValueError(f"Unsupported target currency: {dst_u}")
    usd_val = amount * fx_to_usd[src_u]
    return usd_val / fx_to_usd[dst_u]


def parse_bool(value: str) -> bool:
    return str(value).strip().lower() in {"1", "true", "yes", "y", "ja", "si", "sí"}


BASELINE_LABEL = {
    "en": "Baseline",
    "zh": "基准最低",
    "de": "Bestpreis",
    "es": "Base",
}


def normalize_quotes(
    rows: list[dict[str, str]],
    target_currency: str = "USD",
    fx_to_usd: dict[str, float] | None = None,
    lang: str = "en",
) -> list[NormalizedQuote]:
    norm_lang = "zh" if lang.lower().startswith("zh") else lang.lower()
    if norm_lang not in HEADERS:
        raise ValueError(f"Unsupported language: {lang}")
    fx = dict(DEFAULT_FX_TO_USD)
    if fx_to_usd:
        fx.update({k.upper(): float(v) for k, v in fx_to_usd.items()})
    target = target_currency.upper().strip()
    if target not in fx:
        raise ValueError(f"Unsupported target currency: {target}")
    if not rows:
        raise ValueError("Input CSV contains zero supplier quote rows.")

    prelim: list[dict[str, Any]] = []
    for row in rows:
        src_ccy = row["currency"].upper().strip()
        annual_qty = int(row["annual_qty"])
        if annual_qty <= 0:
            raise ValueError(f"annual_qty must be > 0 for {row['supplier']}")
        moq = int(row["moq"])
        raw_unit = float(row["unit_price"])
        raw_tooling = float(row["tooling_fee"])
        raw_freight = float(row["freight_insurance_per_unit"])
        duty_pct = float(row["duty_rate_pct"])
        raw_thc = float(row["dest_thc_customs_per_unit"])
        lead_days = int(row["lead_time_days"])
        if any(v < 0 for v in (moq, raw_unit, raw_tooling, raw_freight, duty_pct, raw_thc, lead_days)):
            raise ValueError(f"Negative numeric field rejected for {row['supplier']}")

        unit_price = convert_currency(raw_unit, src_ccy, target, fx)
        tooling_total = convert_currency(raw_tooling, src_ccy, target, fx)
        amort_tooling = tooling_total / annual_qty
        freight_ins = convert_currency(raw_freight, src_ccy, target, fx)
        duty_rate = duty_pct / 100.0
        dest_thc = convert_currency(raw_thc, src_ccy, target, fx)

        dutiable_base = unit_price + amort_tooling + freight_ins
        duty_unit = dutiable_base * duty_rate
        landed_unit = round(dutiable_base + duty_unit + dest_thc, 2)
        annual_total = round(landed_unit * annual_qty, 2)

        flag_codes: list[str] = []
        if not parse_bool(row.get("includes_en10204_31", "false")):
            flag_codes.append("missing_31")
        if not parse_bool(row.get("includes_cbam_actuals", "false")):
            flag_codes.append("missing_cbam")
        if row["incoterm"].strip().upper().startswith("EXW"):
            flag_codes.append("exw_origin_risk")

        flags = [FLAG_TEXT[code][norm_lang] for code in flag_codes] if flag_codes else [FLAG_TEXT["ok"][norm_lang]]

        prelim.append(
            {
                "supplier": row["supplier"].strip(),
                "incoterm": row["incoterm"].strip(),
                "source_currency": src_ccy,
                "target_currency": target,
                "annual_qty": annual_qty,
                "moq": moq,
                "base_unit_cost": round(unit_price, 4),
                "amortized_tooling_unit": round(amort_tooling, 4),
                "freight_insurance_unit": round(freight_ins, 4),
                "duty_unit": round(duty_unit, 4),
                "dest_thc_unit": round(dest_thc, 4),
                "landed_unit_cost": landed_unit,
                "annual_landed_total": annual_total,
                "lead_time_days": lead_days,
                "flags": flags,
            }
        )

    best_unit = min(item["landed_unit_cost"] for item in prelim)
    results: list[NormalizedQuote] = []
    for item in sorted(prelim, key=lambda x: x["landed_unit_cost"]):
        delta_pct = round(((item["landed_unit_cost"] - best_unit) / best_unit) * 100.0, 2) if best_unit > 0 else 0.0
        results.append(NormalizedQuote(delta_vs_best_pct=delta_pct, **item))
    return results


def render_output(quotes: list[NormalizedQuote], fmt: str = "markdown", lang: str = "en") -> str:
    norm_lang = "zh" if lang.lower().startswith("zh") else lang.lower()
    if fmt == "json":
        return json.dumps([asdict(q) for q in quotes], ensure_ascii=False, indent=2)

    if not quotes:
        return ""

    if fmt == "csv":
        buf = io.StringIO()
        fieldnames = list(asdict(quotes[0]).keys())
        writer = csv.DictWriter(buf, fieldnames=fieldnames)
        writer.writeheader()
        for q in quotes:
            d = asdict(q)
            d["flags"] = "; ".join(d["flags"])
            writer.writerow(d)
        return buf.getvalue().strip()

    ccy = quotes[0].target_currency
    hdr = HEADERS.get(norm_lang, HEADERS["en"])
    base_lbl = BASELINE_LABEL.get(norm_lang, BASELINE_LABEL["en"])
    if fmt == "markdown":
        lines = [
            f"| {hdr[0]} | {hdr[1]} | {hdr[2]} ({ccy}) | {hdr[3]} ({ccy}) | {hdr[4]} ({ccy}) | {hdr[5]} | {hdr[6]} | {hdr[7]} |",
            "|---|---|---:|---:|---:|---:|---:|---|",
        ]
        for q in quotes:
            delta_str = base_lbl if q.delta_vs_best_pct == 0.0 else f"+{q.delta_vs_best_pct:.2f}%"
            lines.append(
                f"| {q.supplier} | {q.incoterm} | {q.landed_unit_cost:,.2f} | {q.amortized_tooling_unit:,.2f} | "
                f"{q.annual_landed_total:,.2f} | {delta_str} | {q.lead_time_days} | {'; '.join(q.flags)} |"
            )
        return "\n".join(lines)

    # Plain table
    lines = [
        f"{hdr[0]:<34} {hdr[1]:<14} {hdr[2] + ' (' + ccy + ')':>18} {hdr[5]:>14}  {hdr[7]}",
        "-" * 104,
    ]
    for q in quotes:
        delta_str = base_lbl if q.delta_vs_best_pct == 0.0 else f"+{q.delta_vs_best_pct:.2f}%"
        lines.append(
            f"{q.supplier:<34} {q.incoterm:<14} {q.landed_unit_cost:>18,.2f} {delta_str:>14}  {'; '.join(q.flags)}"
        )
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Normalize heterogeneous industrial supplier quotes into apples-to-apples landed unit cost."
    )
    parser.add_argument("--input", required=True, help="Path to supplier quotes CSV file.")
    parser.add_argument("--target-currency", default="USD", choices=["USD", "EUR", "CNY", "GBP"])
    parser.add_argument("--fx-eur", type=float, default=DEFAULT_FX_TO_USD["EUR"], help="EUR to USD exchange rate.")
    parser.add_argument("--fx-cny", type=float, default=DEFAULT_FX_TO_USD["CNY"], help="CNY to USD exchange rate.")
    parser.add_argument("--fx-gbp", type=float, default=DEFAULT_FX_TO_USD["GBP"], help="GBP to USD exchange rate.")
    parser.add_argument("--lang", default="en", choices=["en", "zh", "zh-cn", "de", "es"])
    parser.add_argument("--format", default="markdown", choices=["table", "markdown", "json", "csv"])
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    with Path(args.input).open("r", encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    fx = dict(DEFAULT_FX_TO_USD)
    fx["EUR"] = args.fx_eur
    fx["CNY"] = args.fx_cny
    fx["GBP"] = args.fx_gbp
    quotes = normalize_quotes(rows, target_currency=args.target_currency, fx_to_usd=fx, lang=args.lang)
    print(render_output(quotes, fmt=args.format, lang=args.lang))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
