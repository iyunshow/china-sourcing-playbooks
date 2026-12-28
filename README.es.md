# Manuales de Abastecimiento Industrial en China y Cumplimiento UE 2027 (`v1.0.0`)

[![Playbooks & CLI CI](https://github.com/iyunshow/china-sourcing-playbooks/actions/workflows/ci.yml/badge.svg)](https://github.com/iyunshow/china-sourcing-playbooks/actions/workflows/ci.yml)
[![Release](https://img.shields.io/badge/Versi%C3%B3n-v1.0.0-0A55D6?style=flat-square)](https://github.com/iyunshow/china-sourcing-playbooks/releases)
[![Licencia: MIT](https://img.shields.io/badge/Licencia-MIT-071525?style=flat-square)](./LICENSE)
[![Idiomas](https://img.shields.io/badge/Idiomas-EN%20%7C%20ZH%20%7C%20DE%20%7C%20Espa%C3%B1ol-08AEDD?style=flat-square)](https://iyunshow.github.io/es/)

> [English](./README.md) · [简体中文](./README.zh-CN.md) · [Deutsch](./README.de.md) · **Español**

Colección abierta y neutral de **manuales prácticos de abastecimiento industrial en China, guías de cumplimiento europeo 2027 (CBAM y Pasaporte de Baterías), plantillas Excel con fórmulas y un CLI sin dependencias para comparar costos puestos en destino (*landed cost*)** — mantenida por **YunShow Interactive Technology (Wuhan) Co., Ltd.**

Diseñada para directores de compras, ingenieros de cadena de suministro e importadores B2B en Europa y América Latina que evalúan fabricantes OEM en China sobre una base escrita homogénea.

---

## Inicio Rápido — Normalice Cotizaciones en 10 Segundos

Dos cotizaciones industriales con idéntico precio unitario suelen divergir entre un **12 % y un 18 %** en costo real puesto en destino al desglosar amortización de herramental, despacho de exportación, flete, aranceles y cargos portuarios en destino (THC).

Solo requiere **Python 3.9+** (biblioteca estándar únicamente):

```bash
# 1. Normalizar cotizaciones sintéticas multidivisa (FOB / CIF / EXW) a USD puesto en destino
python3 tools/quote_normalizer.py --input examples/sample_quotes.csv --target-currency USD --lang es --format markdown

# 2. Exportar en JSON estructurado para paneles de compras o automatización
python3 tools/quote_normalizer.py --input examples/sample_quotes.csv --target-currency EUR --lang es --format json

# 3. Ejecutar la suite completa de pruebas unitarias
python3 -m unittest discover -s tests -v
```

---

## Directorio de Manuales y Herramientas

| Módulo | Alcance y Utilidad Directa | Idiomas |
|---|---|---|
| [`playbooks/01-factory-verification-and-audit/`](./playbooks/01-factory-verification-and-audit/README.es.md) | Verificación legal y bancaria en 5 pasos (USCC de 18 dígitos), auditoría de fábrica vs. DUPRO vs. PSI, propiedad de moldes OEM y acuerdos NNN bilingües | ES · EN · ZH · DE |
| [`playbooks/02-eu-2027-cbam-and-battery-passport/`](./playbooks/02-eu-2027-cbam-and-battery-passport/README.es.md) | **Cumplimiento Europeo 2027**: umbral anual CBAM de 50 toneladas y emisiones reales verificadas, Pasaporte de Baterías UE (Reglamento 2023/1542, 18 feb 2027) y las 11 certificaciones industriales clave | ES · EN · ZH · DE |
| [`playbooks/03-incoterms-and-2027-lead-time-calendar/`](./playbooks/03-incoterms-and-2027-lead-time-calendar/README.es.md) | Matriz de costos y transferencia de riesgo Incoterms® 2020 (EXW / FCA / FOB / CIF / DDP) + calendario 2027 (Año Nuevo Chino 6 feb 2027 y 141.ª Feria de Cantón) | ES · EN · ZH · DE |
| [`playbooks/04-sector-sourcing-brief-templates/`](./playbooks/04-sector-sourcing-brief-templates/README.es.md) | Plantillas escritas de *Sourcing Brief* para 5 sectores: CNC y Maquinaria, Almacenamiento Energético (BESS), Fijaciones y Válvulas, Embalaje Industrial y Dispositivos Médicos/IVD | ES · EN · ZH · DE |
| [`templates/`](./templates/) | Libros Excel con fórmulas (`supplier-quote-comparison-{es,en,zh-CN,de}.xlsx`) con cálculo automático de *landed cost* y matriz ponderada de verificación | ES · EN · ZH · DE |
| [`tools/quote_normalizer.py`](./tools/quote_normalizer.py) | CLI en Python 3 sin dependencias para conversión multidivisa, amortización de moldes, ranking de costo real y alertas de cumplimiento | CLI Python 3 |

---

## Herramientas y Repositorios Complementarios

- **Comparador Interactivo de Costo Puesto en Destino (Español)**: [iyunshow.github.io/es/](https://iyunshow.github.io/es/)
- **Generador Gratuito de Sourcing Brief**: [global.iyunshow.com/tools/sourcing-brief-builder/](https://global.iyunshow.com/tools/sourcing-brief-builder/)
- **Benchmark Global de Compras Q4 2026 (`N = 753`)**: [`iyunshow/yunshow-export-toolkit`](https://github.com/iyunshow/yunshow-export-toolkit)
- **Estándares de Sitios B2B y Traspaso RFQ**: [`iyunshow/b2b-storefront-rfq-playbook`](https://github.com/iyunshow/b2b-storefront-rfq-playbook)

---

## Licencia y Alcance

Publicado bajo [Licencia MIT](./LICENSE) (citación en [`CITATION.cff`](./CITATION.cff)). Todas las cotizaciones de ejemplo son sintéticas; no incluye código propietario, registros de clientes ni asesoría legal vinculante.

Powered by YunShow Interactive · ¿Busca validación directa de fabricantes en China? Conozca YunShow Global: https://global.iyunshow.com/services/china-sourcing/
