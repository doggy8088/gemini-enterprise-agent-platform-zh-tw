---
title: "滾動式部署"
original_title: "Rolling Deployment"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/rolling-deployment"
lastmod: "2026-11-20T00:25:09+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

在*滾動式部署*中，已部署的模型會由同一模型的新版本取代。新模型會重複使用先前模型的運算資源。

在滾動式部署請求中，流量分配與 `dedicatedResources` 的值與先前部署相同。滾動式部署完成後，流量分配會更新為顯示先前 `DeployedModel` 的所有流量都已遷移至新的部署。

`DeployedModel` 中的其他可設定欄位（例如 `serviceAccount`、`disableContainerLogging` 與 `enableAccessLogging`），預設會設定為與先前的 `DeployedModel` 相同的值。不過，您也可以選擇指定新的值。

使用滾動式部署來部署模型時，系統會建立新的 `DeployedModel`。新的 `DeployedModel` 會收到一個與先前不同的新 ID。它還會在 `rolloutOptions` 欄位中收到新的 `revisionNumber` 值。

如果有多個滾動式部署以相同的後端資源為目標，則 `revisionNumber` 最高的 `DeployedModel` 會被視為預期的最終狀態。

隨著滾動式部署進行，先前 `DeployedModel` 的所有現有副本都會由新 `DeployedModel` 的副本取代。這個過程很快，只要部署有足夠的可用副本或足夠的突增容量來啟動額外的副本，就會更新副本。

此外，隨著滾動式部署進行，舊 `DeployedModel` 的流量會逐漸遷移至新的 `DeployedModel`。流量會按照每個 `DeployedModel` 可提供服務的副本數量比例進行負載平衡。

如果滾動式部署的新副本因為健康狀態檢查路徑持續傳回非 200 的回應碼而始終無法就緒，流量就不會傳送至這些未就緒的副本。在這種情況下，滾動式部署最終會失敗，副本會還原為先前的 `DeployedModel`。

## 開始滾動式部署

如要開始滾動式部署，請如下列範例所示，在模型部署請求中加入 `rolloutOptions` 欄位。

### REST


在代入任何請求資料之前，
請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。 .
- <var translate="no">ENDPOINT_ID</var>：端點的 ID。
- <var translate="no">MODEL_ID</var>：要部署的模型的 ID。
- <var translate="no">PREVIOUS_DEPLOYED_MODEL</var>：同一端點上某個模型的 `DeployedModel` ID。此欄位指定要重複使用其後端資源的 `DeployedModel`。您可以呼叫 `GetEndpoint` 來取得端點上已部署模型的清單及其數字 ID。
- <var translate="no">MAX_UNAVAILABLE_REPLICAS</var>：滾動式部署期間可停用的模型副本數量。
- <var translate="no">MAX_SURGE_REPLICAS</var>：滾動式部署期間可啟用的額外模型副本數量。如果此值設為零，則只會使用現有容量。


HTTP 方法與網址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel
```


請求 JSON 主體：

```
{
  "deployedModel": {
    "model": "projects/PROJECT_ID/locations/LOCATION_ID/models/MODEL_ID",
    "rolloutOptions": {
      "previousDeployedModel": "PREVIOUS_DEPLOYED_MODEL",
      "maxUnavailableReplicas": "MAX_UNAVAILABLE_REPLICAS",
      "maxSurgeReplicas": "MAX_SURGE_REPLICAS"
    }
  }
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)


請將請求主體儲存為名為 `request.json` 的檔案，
然後執行下列指令：

```
curl -X POST \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel"
```

#### PowerShell (Windows)


請將請求主體儲存為名為 `request.json` 的檔案，
然後執行下列指令：

```
$headers = @{  }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel" | Select-Object -Expand Content
```

您應該會收到成功的狀態碼 (2xx) 與空白回應。

如果您想這麼做，也可以將 `maxSurgeReplicas` 與 `maxUnavailableReplicas` 或兩者替換為百分比值，如下列範例所示。

### REST


在代入任何請求資料之前，
請先進行下列替換：

- <var translate="no">MAX_UNAVAILABLE_PERCENTAGE</var>：滾動式部署期間可停用的模型副本百分比。
- <var translate="no">MAX_SURGE_PERCENTAGE</var>：滾動式部署期間可啟用的額外模型副本百分比。如果此值設為零，則只會使用現有容量。


HTTP 方法與網址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel
```


請求 JSON 主體：

```
{
  "deployedModel": {
    "model": "projects/PROJECT/locations/LOCATION_ID/models/MODEL_ID",
    "rolloutOptions": {
      "previousDeployedModel": "PREVIOUS_DEPLOYED_MODEL",
      "maxUnavailablePercentage": "MAX_UNAVAILABLE_PERCENTAGE",
      "maxSurgePercentage": "MAX_SURGE_PERCENTAGE"
    }
  }
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)


請將請求主體儲存為名為 `request.json` 的檔案，
然後執行下列指令：

```
curl -X POST \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel"
```

#### PowerShell (Windows)


請將請求主體儲存為名為 `request.json` 的檔案，
然後執行下列指令：

```
$headers = @{  }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel" | Select-Object -Expand Content
```

您應該會收到成功的狀態碼 (2xx) 與空白回應。

## 還原滾動式部署

如要還原滾動式部署，請使用進行中的滾動式部署的 `DeployedModel` ID 作為 `previousDeployedModel`，開始對先前模型進行新的滾動式部署。

如要取得進行中部署的 `DeployedModel` ID，請在呼叫 `GetEndpoint` 時設定參數 `allDeploymentStates=true`，如下列範例所示。

### REST


在代入任何請求資料之前，
請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。 .
- <var translate="no">ENDPOINT_ID</var>：端點的 ID。


HTTP 方法與網址：

```
GET https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID?allDeploymentStates=true
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前啟用的帳戶。


請執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID?allDeploymentStates=true"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前啟用的帳戶。


請執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID?allDeploymentStates=true" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID",
  "displayName": "rolling-deployments-endpoint",
  "deployedModels": [
    {
      "id": "2718281828459045",
      "model": "projects/PROJECT_ID/locations/LOCATION_ID/models/MODEL_ID@1",
      "displayName": "rd-test-model",
      "createTime": "2024-09-11T21:37:48.522692Z",
      "dedicatedResources": {
        "machineSpec": {
          "machineType": "e2-standard-2"
        },
        "minReplicaCount": 5,
        "maxReplicaCount": 5
      },
      "modelVersionId": "1",
      "state": "BEING_DEPLOYED"
    }
  ],
  "etag": "AMEw9yMs3TdZMn8CUg-3DY3wS74bkIaTDQhqJ7-Ld_Zp7wgT8gsEfJlrCOyg67lr9dwn",
  "createTime": "2024-09-11T21:22:36.588538Z",
  "updateTime": "2024-09-11T21:27:28.563579Z",
  "dedicatedEndpointEnabled": true,
  "dedicatedEndpointDns": "ENDPOINT_ID.LOCATION_ID-PROJECT_ID.prediction.vertexai.goog"
}
```

## 限制與約束

- 先前的 `DeployedModel` 必須與新的 `DeployedModel` 位於同一端點。
- 您無法使用相同的 `previousDeployedModel` 建立多個滾動式部署。
- 您無法在尚未完全部署的 `DeployedModel` 之上建立滾動式部署。例外情況：如果 `previousDeployedModel` 本身就是進行中的滾動式部署，則可以在其上建立新的滾動式部署。這可讓您還原開始失敗的部署。
- 先前的模型不會在滾動式部署成功完成後自動取消部署。您可以[手動取消部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/undeployModel.md.txt)。取消部署先前的模型時，請在流量遷移完成後至少等待 10--15 分鐘再開始取消部署請求，讓進行中的連線排空，並讓路由更新完全同步。
- 對於共用公開端點上的滾動式部署，新模型的 `predictRoute` 與 `healthRoute` 必須與先前模型的相同。
- 滾動式部署與[模型共置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/model-co-hosting.md.txt)不相容。
- 滾動式部署無法用於需要[線上解釋](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/getting-explanations.md.txt)的模型。
