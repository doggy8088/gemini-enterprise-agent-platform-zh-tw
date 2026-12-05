---
title: "安全性控制項"
original_title: "Security controls"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls"
lastmod: "2026-12-04T00:47:36+00:00"
---

Gemini Enterprise Agent Platform 實作了 Google Cloud 安全性控制項，協助保護您的模型與訓練資料。

> [!NOTE]
> **注意：** 預覽版模型不支援安全控制項。

下表列出生成式 AI 功能可用的安全性控制項：

|   | [資料落地（靜態資料）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt) | [客戶管理的加密金鑰（CMEK）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt) | [VPC Service Controls（VPC-SC）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt) | [存取透明度（AXT）](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/overview.md.txt) |
| **Gemini 4 Neon** |||||
|---|---|---|---|---|
| 線上預測 | Yes | Yes | Yes | Yes |
| 批次推論 | Yes | Yes | Yes | Yes |
| 上下文快取 | Yes | No | Yes | Yes |
| 線上預測 | Yes | Yes | Yes | Yes |
| 批次推論 | Yes | Yes | Yes | Yes |
| 上下文快取 | Yes | No | Yes | Yes |
| 線上預測 | Yes | Yes | Yes | Yes |
| 批次推論 | Yes | Yes | Yes | Yes |
| 上下文快取 | Yes | No | Yes | Yes |
| 線上預測 | Yes | Yes | Yes | Yes |
| 批次推論 | Yes | Yes | Yes | Yes |
| 上下文快取 | Yes | No | Yes | Yes |
| 線上預測 | Yes | Yes | Yes | Yes |
| 批次推論 | Yes | Yes | Yes | Yes |
| 上下文快取 | Yes | No | Yes | Yes |
| 線上預測 | Yes | Yes | Yes | Yes |
| 批次推論 | Yes | Yes | Yes | Yes |
| 上下文快取 | Yes | No | Yes | Yes |
| 線上預測 | Yes | Yes | Yes | Yes |
| 批次推論 | Yes | Yes | Yes | Yes |
| 上下文快取 | Yes | No | Yes | Yes |
| 線上預測 | Yes | Yes | Yes | Yes |
| 線上預測 | Yes | Yes | Yes | Yes |
| 上下文快取 | Yes | Yes | Yes | Yes |
| 線上預測 | Yes | Yes | Yes | Yes |
| 批次推論 | Yes | Yes | Yes | No |
| 微調 | Yes | Yes | Yes | No |
| 上下文快取 | Yes | Yes | Yes | Yes |
| 線上預測 | No | No | Yes | Yes |
| 線上預測 | Yes | Yes | Yes | Yes |
| 批次推論 | Yes | Yes | Yes | No |
| 上下文快取 | Yes | Yes | Yes | Yes |
| 線上預測 | Yes | Yes | Yes | Yes |
| 批次推論 | Yes | Yes | Yes | No |
| 上下文快取 | Yes | Yes | Yes | Yes |
| 線上預測 | Yes | Yes | Yes | Yes |
| 批次推論 | Yes | No | Yes | No |
| 上下文快取 | Yes | Yes | Yes | Yes |
| 線上預測 | Yes | Yes | Yes | Yes |
| 批次推論 | Yes | No | Yes | No |
| 上下文快取 | Yes | Yes | Yes | Yes |
| 線上預測 | Yes | Yes | Yes | Yes |
| 批次推論 | Yes | No | Yes | No |
| 上下文快取 | Yes | Yes | Yes | Yes |
| 線上預測 | Yes | Yes | Yes | Yes |
| 批次推論 | Yes | No | Yes | No |
| 上下文快取 | Yes | Yes | Yes | Yes |
| 線上預測 | Yes | Yes | Yes | Yes |
| 批次推論 | Yes | No | Yes | No |
| 上下文快取 | Yes | Yes | Yes | Yes |
| 線上預測 | Yes | Yes | Yes | Yes |
| 批次推論 | Yes | Yes | Yes | No |
| 微調 | Yes | Yes | Yes | No |
| 上下文快取 | Yes | Yes | Yes | Yes |
| 線上預測 | Yes | Yes | Yes | Yes |
| 批次推論 | Yes | No | Yes | No |
| 上下文快取 | Yes | Yes | Yes | Yes |
| 線上預測 | Yes | Yes | Yes | Yes |
| 批次推論 | Yes | No | Yes | No |
| 微調 | Yes | Yes | Yes | No |
| 上下文快取 | Yes | Yes | Yes | Yes |
| RAG Engine | No | Yes | Yes | No |
| 使用 Google 搜尋接地與使用 Google 地圖接地 | No | No | No | No |
| 線上預測 | Yes | Yes | Yes | Yes |
| 批次推論 | Yes | No | Yes | No |
| 線上預測 | Yes | Yes | Yes | Yes |
| 批次推論 | Yes | No | Yes | No |
| 微調 | Yes | Yes | Yes | No |
| 上下文快取 | Yes | Yes | Yes | Yes |
| RAG Engine | No | Yes | Yes | No |
| 使用 Google 搜尋接地與使用 Google 地圖接地 | No | No | No | No |
| 線上預測 | Yes | Yes | Yes | Yes |
| 批次推論 | Yes | No | Yes | No |
| 微調 | Yes | Yes | Yes | No |
| 上下文快取 | Yes | Yes | Yes | Yes |
| RAG Engine | No | Yes | Yes | No |
| 使用 Google 搜尋接地與使用 Google 地圖接地 | No | No | No | No |
| 線上預測 | Yes | No | Yes | Yes |
| 線上預測 | Yes | Yes | Yes | Yes |
| 延遲模型呼叫 | No | No | Yes | Yes |
| 線上預測 | No | No | Yes | No |
| 線上預測 | Yes | Yes | Yes | Yes |
| 批次預測 | Yes | Yes | Yes | Yes |
| 微調 | Yes | Yes | Yes | Yes |
| 線上預測 | Yes | Yes | Yes | Yes |
| 批次預測 | Yes | Yes | Yes | Yes |
| 微調 | Yes | Yes | Yes | Yes |
| RAG Engine | No | Yes | Yes | No |
| 線上預測 | Yes | No | No | Yes |
| 線上預測 | Yes | Yes | Yes | Yes |
| 線上預測 | Yes | Yes | Yes | Yes |

合作夥伴與開放模型（MaaS）的提示詞記錄功能預設為關閉，並遵循
[Agent Platform 零資料保留](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention.md.txt)
政策。

<br />

## Deferred 層級控制項

[Deferred 層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt)會將對話輪次排入佇列，並將其狀態保存在 `global` 端點上。除了上表中的控制項之外，下列控制項也適用於延遲模型呼叫：

- **支援**：Cloud Audit Logs 與 FedRAMP High。
- **VPC-SC 限制**：外部 `mcp_server` 工具不得在 VPC-SC 範圍內使用。
- **不支援**：無狀態零資料保留（ZDR）、DoD IL5 與 ITAR。延遲執行需要 `store=true`，因此設定 `store=false` 或強制執行 `constraints/vertexai.disableAPIStorage` 機構政策會失敗，並傳回 HTTP `400`（`"code": "invalid_request"`）。
