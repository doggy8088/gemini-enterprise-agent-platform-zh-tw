---
title: "DeploymentStage"
original_title: "DeploymentStage"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DeploymentStage"
lastmod: "2026-06-09T17:57:29+00:00"
---

# DeploymentStage

表示部署目前進度的階段欄位。

| 列舉 ||
|---|---|
| `DEPLOYMENT_STAGE_UNSPECIFIED` | 預設值。此值未使用。 |
| `STARTING_DEPLOYMENT` | 部署正在初始化並設定環境。 |
| `PREPARING_MODEL` | 部署正在準備模型資產。 |
| `CREATING_SERVING_CLUSTER` | 部署正在建立底層服務叢集。 |
| `ADDING_NODES_TO_CLUSTER` | 部署正在將節點加入服務叢集。 |
| `GETTING_CONTAINER_IMAGE` | 部署正在取得模型伺服器的容器映像檔。 |
| `STARTING_MODEL_SERVER` | 部署正在啟動模型伺服器。 |
| `FINISHING_UP` | 部署正在執行收尾步驟。 |
| `DEPLOYMENT_TERMINATED` | 部署已終止。 |
| `SUCCESSFULLY_DEPLOYED` | 部署已成功。 |
| `FAILED_TO_DEPLOY` | 部署已失敗。 |