---
title: "DeployOperationMetadata"
original_title: "DeployOperationMetadata"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/DeployOperationMetadata"
lastmod: "2026-06-09T17:57:07+00:00"
---

# DeployOperationMetadata

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/deploy#google.cloud.aiplatform.v1.ModelGardenService.Deploy` 的執行階段作業資訊。
欄位 `genericMetadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GenericOperationMetadata`)`` 作業的一般資訊。
`publisherModel` `string` 僅供輸出。模型資源的名稱。
`destination` `string` 僅供輸出。要部署模型的 Location 資源名稱。格式：`projects/{project}/locations/{location}`
`projectNumber` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。傳送部署模型請求的專案編號。
`modelId` `string` 僅供輸出。查詢時要使用的模型 ID。

| JSON 表示法 |
|---|
| ``` { "genericMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GenericOperationMetadata`) }, "publisherModel": string, "destination": string, "projectNumber": string, "modelId": string } ``` |
