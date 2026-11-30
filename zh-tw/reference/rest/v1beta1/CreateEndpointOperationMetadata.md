---
title: "CreateEndpointOperationMetadata"
original_title: "CreateEndpointOperationMetadata"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/CreateEndpointOperationMetadata"
lastmod: "2026-06-09T17:57:11+00:00"
---

# CreateEndpointOperationMetadata

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/create#google.cloud.aiplatform.v1beta1.EndpointService.CreateEndpoint` 的執行階段作業資訊。
欄位 `genericMetadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenericOperationMetadata`)`` 作業的一般資訊。
`deploymentStage` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DeploymentStage`)`` 僅供輸出。模型的部署階段。僅在這個 CreateEndpoint 請求同時部署模型時才會填入。

| JSON 表示法 |
|---|
| ``` { "genericMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenericOperationMetadata`) }, "deploymentStage": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DeploymentStage`) } ``` |
