# China Industrial Sourcing Playbooks & 2027 Compliance Gates (`v1.0.0`)

[![Playbooks & CLI CI](https://github.com/iyunshow/china-sourcing-playbooks/actions/workflows/ci.yml/badge.svg)](https://github.com/iyunshow/china-sourcing-playbooks/actions/workflows/ci.yml)
[![Release](https://img.shields.io/badge/Release-v1.0.0-0A55D6?style=flat-square)](https://github.com/iyunshow/china-sourcing-playbooks/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-071525?style=flat-square)](./LICENSE)
[![Languages](https://img.shields.io/badge/Languages-EN%20%7C%20%E4%B8%AD%E6%96%87%20%7C%20DE%20%7C%20ES-08AEDD?style=flat-square)](https://iyunshow.github.io/)

> **English** · [简体中文](./README.zh-CN.md) · [Deutsch](./README.de.md) · [Español](./README.es.md)

Vendor-neutral **China industrial sourcing checklists, 2027 European compliance frameworks (EU CBAM & Battery Passport), formula-driven supplier quote workbooks, and a zero-dependency landed-cost normalizer CLI**, maintained by **YunShow Interactive Technology (Wuhan) Co., Ltd.**

Built for international sourcing directors, supply-chain engineers, and B2B procurement teams evaluating Chinese OEM and industrial manufacturers on one apples-to-apples written basis.

---

## Quick Start — Normalize Multi-Supplier Quotes in 10 Seconds

Two factory quotes showing identical unit prices routinely differ by **12%–18%** in real landed cost once tooling amortization, export clearance, ocean freight, import duty, and destination terminal handling charges (THC) are unpacked.

Requires **Python 3.9+** (standard library only — zero external packages):

```bash
# 1. Normalize synthetic multi-currency FOB / CIF / EXW quotes to USD landed unit cost
python3 tools/quote_normalizer.py --input examples/sample_quotes.csv --target-currency USD --lang en --format markdown

# 2. Output in German or Spanish for DACH / LATAM sourcing committees
python3 tools/quote_normalizer.py --input examples/sample_quotes.csv --target-currency EUR --lang de --format markdown
python3 tools/quote_normalizer.py --input examples/sample_quotes.csv --target-currency USD --lang es --format json

# 3. Execute automated unit tests
python3 -m unittest discover -s tests -v
```

---

## Playbook & Asset Directory

| Module | Scope & Practical Utility | Languages |
|---|---|---|
| [`playbooks/01-factory-verification-and-audit/`](./playbooks/01-factory-verification-and-audit/README.md) | 5-step pre-deposit legal & bank verification (18-digit USCC), Factory Audit vs. DUPRO vs. PSI framework, and OEM tooling ownership & bilingual NNN IP controls | EN · ZH · DE · ES |
| [`playbooks/02-eu-2027-cbam-and-battery-passport/`](./playbooks/02-eu-2027-cbam-and-battery-passport/README.md) | **2027 EU Compliance Gates**: EU CBAM 50-tonne cumulative mass threshold (definitive phase & verified emissions), EU Battery Passport (Reg 2023/1542, 18 Feb 2027), and Top 11 industrial certification benchmarks | EN · ZH · DE · ES |
| [`playbooks/03-incoterms-and-2027-lead-time-calendar/`](./playbooks/03-incoterms-and-2027-lead-time-calendar/README.md) | Incoterms® 2020 (EXW / FCA / FOB / CIF / DDP) landed-cost & risk transfer matrix + 2027 CNY (6 Feb 2027) shutdown & 141st Canton Fair sourcing timeline | EN · ZH · DE · ES |
| [`playbooks/04-sector-sourcing-brief-templates/`](./playbooks/04-sector-sourcing-brief-templates/README.md) | Ready-to-issue written RFQ briefs for 5 core sectors: CNC & Machinery, Energy Storage (BESS), Fasteners & Valves, Packaging, and Medical/IVD | EN · ZH · DE · ES |
| [`templates/`](./templates/) | Formula-driven Excel workbooks (`supplier-quote-comparison-{en,zh-CN,de,es}.xlsx`) with live landed-cost formulas & weighted pre-deposit scorecards | EN · ZH · DE · ES |
| [`tools/quote_normalizer.py`](./tools/quote_normalizer.py) | Zero-dependency Python 3 CLI converting multi-currency FOB/CIF/EXW/DDP quotes into standardized landed unit cost & compliance gap flags | Python 3 CLI |

---

## Companion Open-Source Tools & Guides

- **Interactive Browser Landed-Cost Comparator**: [iyunshow.github.io](https://iyunshow.github.io/) — Run quote normalization directly in your browser with zero sign-up.
- **Free China Sourcing Brief Builder**: [global.iyunshow.com/tools/sourcing-brief-builder/](https://global.iyunshow.com/tools/sourcing-brief-builder/)
- **2026 Q4 Global Industrial Sourcing Dataset (`N = 753`)**: [`iyunshow/yunshow-export-toolkit`](https://github.com/iyunshow/yunshow-export-toolkit)
- **B2B Storefront & RFQ Conversion Standards**: [`iyunshow/b2b-storefront-rfq-playbook`](https://github.com/iyunshow/b2b-storefront-rfq-playbook)

---

## License & Scope

Released under the [MIT License](./LICENSE). Cite using [`CITATION.cff`](./CITATION.cff). All sample quotes are synthetic; no proprietary systems, client records, or legal counsel representations are included.

Powered by YunShow Interactive · Ready for verified China factory matching? Explore YunShow Global: https://global.iyunshow.com/services/china-sourcing/
