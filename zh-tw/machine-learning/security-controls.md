---
title: "安全性控制項"
original_title: "Security controls"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/security-controls"
lastmod: "2026-11-20T00:25:16+00:00"
---

Gemini Enterprise Agent Platform 採用 Google Cloud 安全性控制項，協助保護您的
模型與訓練資料。Gemini Enterprise Agent Platform 中的生成式 AI 功能不支援
部分安全性控制項。下表列出 Gemini Enterprise Agent Platform 機器學習功能可用的
安全性控制項。

|   | [資料落地 (靜態資料)^1^](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/security-controls.md.txt#drz1) | [客戶自控加密金鑰 (CMEK)](https://docs.cloud.google.com/kms/docs/cmek.md.txt) | [VPC Service Controls (VPC-SC)](https://docs.cloud.google.com/vpc-service-controls/docs/overview.md.txt) | [存取透明度 (AXT)](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/overview.md.txt) |
|---|---|---|---|---|
| Gemini Enterprise Agent Platform | ✔ | ✔ | ✔ | ✔ |
| RAG Engine |   |   | ✔ |   |
| Vector Search | ✔ |   | ✔ |   |

^1^Gemini Enterprise Agent Platform 上的 Vertex AI Feature Store 與 Vertex Data Labeling 不符合靜態資料承諾。

展開 [General Service Terms](https://cloud.google.com/terms/service-terms#panel0-1) 並閱讀 **1. Data
Location**，進一步了解資料落地。

## 進一步了解

- 進一步了解 [生成式 AI 安全性控制項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt)。
