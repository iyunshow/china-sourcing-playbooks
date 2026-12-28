# China-Sourcing-Leitfäden & EU-Compliance 2027 (`v1.0.0`)

[![Playbooks & CLI CI](https://github.com/iyunshow/china-sourcing-playbooks/actions/workflows/ci.yml/badge.svg)](https://github.com/iyunshow/china-sourcing-playbooks/actions/workflows/ci.yml)
[![Release](https://img.shields.io/badge/Version-v1.0.0-0A55D6?style=flat-square)](https://github.com/iyunshow/china-sourcing-playbooks/releases)
[![Lizenz: MIT](https://img.shields.io/badge/Lizenz-MIT-071525?style=flat-square)](./LICENSE)
[![Sprachen](https://img.shields.io/badge/Sprachen-EN%20%7C%20ZH%20%7C%20Deutsch%20%7C%20ES-08AEDD?style=flat-square)](https://iyunshow.github.io/de/)

> [English](./README.md) · [简体中文](./README.zh-CN.md) · **Deutsch** · [Español](./README.es.md)

Herstellerneutrale **Praxisleitfäden für den Industrieeinkauf in China, EU-Compliance-Prüflisten 2027 (EU-CBAM & EU-Batteriepass), formelbasierte Excel-Angebotsvergleiche und ein abhängigkeitsfreies Landed-Cost-CLI** — bereitgestellt von der **YunShow Interactive Technology (Wuhan) Co., Ltd.**

Konzipiert für Einkaufsleiter, Supply-Chain-Manager und Qualitätsingenieure im DACH- und EU-Raum, die chinesische Fertiger auf einer belastbaren, vergleichbaren schriftlichen Grundlage bewerten.

---

## Schnellstart — Lieferantenangebote in 10 Sekunden vergleichbar machen

Zwei Werksangebote mit identischem Stückpreis unterscheiden sich bei den tatsächlichen Landed Costs regelmäßig um **12 % bis 18 %**, sobald Werkzeugumlage, Exportabfertigung, Seefracht, Einfuhrzoll und Zielhafen-THC offengelegt werden.

Erfordert lediglich **Python 3.9+** (ausschließlich Standardbibliothek):

```bash
# 1. Fiktive Mehrwährungs-Angebote (FOB / CIF / EXW) auf effektive EUR-Landed-Costs normieren
python3 tools/quote_normalizer.py --input examples/sample_quotes.csv --target-currency EUR --lang de --format markdown

# 2. Strukturierte JSON-Ausgabe für Einkaufs-Workflows oder BI-Pipelines
python3 tools/quote_normalizer.py --input examples/sample_quotes.csv --target-currency EUR --lang de --format json

# 3. Vollständige Unit-Testsuite ausführen
python3 -m unittest discover -s tests -v
```

---

## Leitfäden & Arbeitshilfen

| Modul | Inhalt & Einkaufsnutzen | Sprachen |
|---|---|---|
| [`playbooks/01-factory-verification-and-audit/`](./playbooks/01-factory-verification-and-audit/README.de.md) | 5-Schritte-Lieferantenprüfung vor Anzahlung (18-stellige USCC & Kontoprüfung), Werksaudit vs. DUPRO vs. PSI sowie Werkzeugeigentum & zweisprachiger NNN-IP-Schutz | DE · EN · ZH · ES |
| [`playbooks/02-eu-2027-cbam-and-battery-passport/`](./playbooks/02-eu-2027-cbam-and-battery-passport/README.de.md) | **EU-Compliance 2027**: EU-CBAM 50-Tonnen-Jahresschwelle & verifizierte Echtdaten, EU-Batteriepass (VO (EU) 2023/1542 ab 18. Feb. 2027) sowie die 11 wichtigsten Industriezertifikate | DE · EN · ZH · ES |
| [`playbooks/03-incoterms-and-2027-lead-time-calendar/`](./playbooks/03-incoterms-and-2027-lead-time-calendar/README.de.md) | Incoterms® 2020 (EXW / FCA / FOB / CIF / DDP) Kosten- und Gefahrenübergangsmatrix + Produktionskalender 2027 (Chinesisches Neujahr am 6. Feb. 2027 & 141. Kanton-Messe) | DE · EN · ZH · ES |
| [`playbooks/04-sector-sourcing-brief-templates/`](./playbooks/04-sector-sourcing-brief-templates/README.de.md) | Schriftliche RFQ-Vorlagen für 5 Kernbranchen: CNC & Maschinenbau, Batteriespeicher (BESS), Verbindungselemente & Armaturen, Industrieverpackung sowie Medizintechnik/IVD | DE · EN · ZH · ES |
| [`templates/`](./templates/) | Formelbasierte Excel-Arbeitsmappen (`supplier-quote-comparison-{de,en,zh-CN,es}.xlsx`) inkl. Landed-Cost-Rechner & gewichteter Due-Diligence-Scorecard | DE · EN · ZH · ES |
| [`tools/quote_normalizer.py`](./tools/quote_normalizer.py) | Abhängigkeitsfreies Python-3-CLI für Währungsumrechnung, Werkzeugumlage, Landed-Cost-Ranking und Compliance-Prüfung | Python 3 CLI |

---

## Begleitende Werkzeuge & Repositories

- **Interaktiver Landed-Cost-Rechner im Browser (Deutsch)**: [iyunshow.github.io/de/](https://iyunshow.github.io/de/)
- **Kostenfreier China-Sourcing-Brief-Generator**: [global.iyunshow.com/tools/sourcing-brief-builder/](https://global.iyunshow.com/tools/sourcing-brief-builder/)
- **Globaler Beschaffungsbenchmark Q4 2026 (`N = 753`)**: [`iyunshow/yunshow-export-toolkit`](https://github.com/iyunshow/yunshow-export-toolkit)
- **B2B-Website- & RFQ-Übergabestandards**: [`iyunshow/b2b-storefront-rfq-playbook`](https://github.com/iyunshow/b2b-storefront-rfq-playbook)

---

## Lizenz & Hinweis

Veröffentlicht unter der [MIT-Lizenz](./LICENSE) (Zitierdaten in [`CITATION.cff`](./CITATION.cff)). Sämtliche Angebotsbeispiele sind rein fiktiv; das Repository enthält keinen proprietären Quellcode, keine Kundendaten und stellt keine Rechtsberatung dar.

Powered by YunShow Interactive · Verifizierte Werksauswahl und Angebotsprüfung vor Ort in China: https://global.iyunshow.com/services/china-sourcing/
