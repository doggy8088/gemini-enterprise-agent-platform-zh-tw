---
title: "DeployResponse"
original_title: "DeployResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/DeployResponse"
lastmod: "2026-06-09T17:56:36+00:00"
---

# DeployResponse

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/deploy#google.cloud.aiplatform.v1.ModelGardenService.Deploy` 的回應訊息。
欄位 `publisherModel` `string` 僅供輸出。PublisherModel 資源的名稱。格式：`publishers/{publisher}/models/{publisherModel}@{versionId}`，或 `publishers/hf-{hugging-face-author}/models/{hugging-face-model-name}@001`
`endpoint` `string` 僅供輸出。已建立的 Endpoint 名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`
`model` `string` 僅供輸出。已建立的 Model 名稱。格式：`projects/{project}/locations/{location}/models/{model}`

| JSON 表示法 |
|---|
| ``` { "publisherModel": string, "endpoint": string, "model": string } ``` |
