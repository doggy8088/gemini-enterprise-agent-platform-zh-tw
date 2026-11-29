---
title: "API 參考"
original_title: "API reference"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/express-mode/api-reference"
lastmod: "2026-11-20T00:25:30+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

Gemini Enterprise Agent Platform 的快速模式可讓您使用透過 `x-goog-api-key` HTTP 標頭（或 `key` 查詢參數）傳遞的快速模式 API 金鑰，試用 Agent Platform 的部分功能。本文件列出快速模式下 Agent Platform 可用的 REST 資源。

與 Google Cloud 上的標準 REST 資源端點不同，使用 Agent Platform 快速模式時可用的端點使用全域端點 `aiplatform.googleapis.com`，且不包含 `projects` 或 `locations`。在下列 REST 資源路徑中，`{model}` 使用資源路徑格式 `publishers/google/models/MODEL_ID`：

- **標準 Agent Platform 端點格式**：`https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent`
- **Agent Platform 快速模式的端點格式**：`https://aiplatform.googleapis.com/v1/publishers/google/models/MODEL_ID:generateContent`

## REST 資源：[v1.publishers.models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/express-mode/rest/v1/publishers.models.md.txt)

| Methods ||
|---|---|
| `countTokens` | `POST /v1/{endpoint}:countTokens` 執行 token 計數。 |
| `generateContent` | `POST /v1/{model}:generateContent` 使用多模態輸入產生內容。 |
| `streamGenerateContent` | `POST /v1/{model}:streamGenerateContent` 使用多模態輸入產生內容，並支援串流。 |

## REST 資源：[v1beta1.publishers.models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/express-mode/rest/v1beta1/publishers.models.md.txt)

| Methods ||
|---|---|
| `countTokens` | `POST /v1beta1/{endpoint}:countTokens` 執行 token 計數。 |
| `generateContent` | `POST /v1beta1/{model}:generateContent` 使用多模態輸入產生內容。 |
| `streamGenerateContent` | `POST /v1beta1/{model}:streamGenerateContent` 使用多模態輸入產生內容，並支援串流。 |
