# 中国工业直采实操手册与 2027 合规指南（`v1.0.0`）

[![Playbooks & CLI CI](https://github.com/iyunshow/china-sourcing-playbooks/actions/workflows/ci.yml/badge.svg)](https://github.com/iyunshow/china-sourcing-playbooks/actions/workflows/ci.yml)
[![Release](https://img.shields.io/badge/版本-v1.0.0-0A55D6?style=flat-square)](https://github.com/iyunshow/china-sourcing-playbooks/releases)
[![License: MIT](https://img.shields.io/badge/开源协议-MIT-071525?style=flat-square)](./LICENSE)
[![Languages](https://img.shields.io/badge/语种-EN%20%7C%20简体中文%20%7C%20DE%20%7C%20ES-08AEDD?style=flat-square)](https://iyunshow.github.io/zh/)

> [English](./README.md) · **简体中文** · [Deutsch](./README.de.md) · [Español](./README.es.md)

由 **云秀互动科技（武汉）有限公司（YunShow Interactive）** 维护的开放、中立 **中国工业直采实操手册、2027 欧盟合规门槛指南（CBAM 与电池护照）、原生公式多厂比价 Excel 工作簿及零依赖到岸成本归一化命令行工具**。

面向海外工业采购总监、供应链工程师及出口制造企业核心外贸团队——帮助买卖双方在同一书面基准上核验资质、核算真实到岸成本并对齐 2027 准入要求。

---

## 快速上手 — 10 秒拉齐多家工厂的真实到岸单价

两份看似单价一致的报价单，拆开模具摊销、出口报关、海运保费、进口关税与目的港港杂（THC）后，真实单件到岸成本往往相差 **12%–18%**。

仅需 **Python 3.9+**（纯标准库，零外部依赖）：

```bash
# 1. 将不同币种与 FOB / CIF / EXW 条款的示意报价归一化为美元单件到岸成本
python3 tools/quote_normalizer.py --input examples/sample_quotes.csv --target-currency USD --lang zh --format markdown

# 2. 按欧元输出德语版或按美元输出 JSON 供自动化流水线读取
python3 tools/quote_normalizer.py --input examples/sample_quotes.csv --target-currency EUR --lang de --format markdown
python3 tools/quote_normalizer.py --input examples/sample_quotes.csv --target-currency USD --lang zh --format json

# 3. 执行完整自动化单元测试
python3 -m unittest discover -s tests -v
```

---

## 核心手册与工具目录

| 模块 | 内容与实操价值 | 语种 |
|---|---|---|
| [`playbooks/01-factory-verification-and-audit/`](./playbooks/01-factory-verification-and-audit/README.zh-CN.md) | 打款前 5 步资质与对公账户核验（18 位统一社会信用代码）、验厂 / 中期检验（DUPRO）/ 装船前检验（PSI）分工，以及 OEM 模具归属与双语 NNN 知识产权控制 | 英 · 中 · 德 · 西 |
| [`playbooks/02-eu-2027-cbam-and-battery-passport/`](./playbooks/02-eu-2027-cbam-and-battery-passport/README.zh-CN.md) | **2027 欧盟硬合规门槛**：EU CBAM 年累计 50 吨门槛与实测排放数据、欧盟电池护照（法规 2023/1542，2027 年 2 月 18 日生效）及全球 11 项高频工业认证速查 | 英 · 中 · 德 · 西 |
| [`playbooks/03-incoterms-and-2027-lead-time-calendar/`](./playbooks/03-incoterms-and-2027-lead-time-calendar/README.zh-CN.md) | Incoterms® 2020（EXW / FCA / FOB / CIF / DDP）成本风险边界矩阵 ＋ 2027 春节（2 月 6 日）产线停工窗口与第 141 届春季广交会采购排程 | 英 · 中 · 德 · 西 |
| [`playbooks/04-sector-sourcing-brief-templates/`](./playbooks/04-sector-sourcing-brief-templates/README.zh-CN.md) | 5 大高频工业赛道标准书面采购简报模板：CNC 精密机加、储能 BESS、紧固件阀门、工业包装印刷、医疗器械与 IVD | 英 · 中 · 德 · 西 |
| [`templates/`](./templates/) | 四语原生公式比价工作簿（`supplier-quote-comparison-{en,zh-CN,de,es}.xlsx`），内置单件到岸成本、偏差测算与加权验厂评分卡 | 英 · 中 · 德 · 西 |
| [`tools/quote_normalizer.py`](./tools/quote_normalizer.py) | 零依赖 Python 3 命令行工具，自动完成多币种换算、模具摊销、到岸单价排名与合规缺口标红 | Python 3 CLI |

---

## 配套开源仓与在线免费工具

- **在线多供应商到岸成本对比计算器（中文版）**：[iyunshow.github.io/zh/](https://iyunshow.github.io/zh/)
- **2026 Q4 全球工业直采公开数据集（`N = 753`）**：[`iyunshow/yunshow-export-toolkit`](https://github.com/iyunshow/yunshow-export-toolkit)
- **外贸独立站转化与 B2B 询盘交接标准仓**：[`iyunshow/b2b-storefront-rfq-playbook`](https://github.com/iyunshow/b2b-storefront-rfq-playbook)
- **云秀出海 · 全球直采商机与出海支持**：[overseas.iyunshow.com](https://overseas.iyunshow.com/)

---

## 开源许可与范围

本仓库遵循 [MIT License](./LICENSE)（引用方式见 [`CITATION.cff`](./CITATION.cff)）。所有示例报价均为虚构测试数据，不含任何内部业务系统源码或真实客户信息。

Powered by YunShow Interactive · 需要系统核验全球高信用直采需求或升级外贸承接？了解云秀出海：https://overseas.iyunshow.com/
