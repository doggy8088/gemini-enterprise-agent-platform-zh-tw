---
title: "監控特徵"
original_title: "Monitor Features"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/monitor-features"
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

Vertex AI Feature Store 可讓您排程並執行特徵監控作業，以監控特徵資料、擷取特徵統計資料，以及
[偵測特徵漂移](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/monitor-features.md.txt#detect-drift)。只有在您已於特徵登錄庫（Feature Registry）中註冊特徵資料來源時，才能監控特徵資料。

如要監控特徵資料，您可以在 `FeatureGroup` 資源底下建立 `FeatureMonitor` 資源。建立 `FeatureMonitor` 資源時，您可以設定監控排程，定期對特徵資料執行監控作業。或者，您也可以手動執行特徵監控作業，在監控排程之外監控特徵資料。

對於每個已執行的監控作業，Vertex AI Feature Store 都會產生一個 `FeatureMonitorJob` 資源，您可以擷取該資源，查看特徵統計資料以及在特徵資料中偵測到的漂移資訊。

## 開始之前

使用 Vertex AI Feature Store 監控特徵之前，請先完成本節列出的必要條件。

### 註冊特徵資料來源

在特徵登錄庫中註冊來自 BigQuery 的特徵資料來源，方法是建立
[特徵群組](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featuregroup.md.txt)
和[特徵](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-feature.md.txt)。用來擷取及監控特徵統計資料的 `FeatureMonitor` 資源會與特徵群組建立關聯。

### 向 Agent Platform 驗證


to
Gemini Enterprise Agent Platform, unless you've done so already.

請選取您打算如何使用本頁範例的分頁：

### Python


如要在本機開發環境中使用本頁的 Python 範例，請安裝並初始化 gcloud CLI，然後以您的使用者憑證設定應用程式預設憑證。

1.
   [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

2. 如果您使用外部身分提供者（IdP），必須先
   [使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

3.

   如果您使用本機殼層，請為您的使用者帳戶建立本機驗證憑證：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用 Cloud Shell，則不需要執行這個步驟。


   如果系統傳回驗證錯誤，且您使用的是外部身分提供者（IdP），請確認您已
   [使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


詳情請參閱
[為本機開發環境設定驗證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication.md.txt#local-development)。

### REST


如要在本機開發環境中使用本頁的 REST API 範例，請使用您提供給 gcloud CLI 的憑證。

1. [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。
2. 如果您使用外部身分提供者（IdP），必須先[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


詳情請參閱 Google Cloud 驗證文件中的
[驗證以使用 REST](https://docs.cloud.google.com/docs/authentication/rest.md.txt)。

## 建立附監控排程的特徵監控器

如要擷取及監控特徵統計資料，請建立 `FeatureMonitor` 資源，並指定定期執行特徵監控作業的排程，以擷取在特徵群組中註冊之特徵的統計資料。

使用下列範例建立 `FeatureMonitor` 資源。如要為同一個特徵群組設定多個排程，您必須建立多個 `FeatureMonitor` 資源。

### REST


如要建立 [`FeatureMonitor`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.md.txt#FeatureMonitor) 資源並排程特徵監控作業，請使用
[featureMonitors.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors/create.md.txt)
方法傳送 `POST` 請求。


使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：您要建立特徵監控器的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREGROUP_NAME</var>：您要設定特徵監控的特徵群組名稱。
- <var translate="no">FEATURE_MONITOR_NAME</var>：您要建立的新特徵監控器名稱。
- <var translate="no">FEATURE_ID_1</var> 和 <var translate="no">FEATURE_ID_2</var>：您要監控的特徵 ID。
- <var translate="no">DRIFT_THRESHOLD_1</var> 和 <var translate="no">DRIFT_THRESHOLD_2</var>：特徵監控器中每個特徵的漂移閾值。漂移閾值用於偵測異常，例如特徵漂移。請輸入 `[0, 1)` 範圍內的值。如果您未輸入值，閾值預設為 `0.3`。  
  Vertex AI Feature Store 會比較連續特徵監控作業執行所產生的快照，並使用 [BigQuery 中的 ML.TFDV_VALIDATE 函式](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-tfdv-validate.md.txt)計算漂移。如要分類異常，類別特徵使用 [L-infinity 距離](https://en.wikipedia.org/wiki/Chebyshev_distance)，數值特徵使用 [Jensen-Shannon 散度](https://en.wikipedia.org/wiki/Jensen%E2%80%93Shannon_divergence)。
- <var translate="no">CRON</var>：代表執行特徵監控作業頻率的 Cron 排程運算式。詳情請參閱 [cron](https://en.wikipedia.org/wiki/Cron)。


HTTP 方法和網址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/featureMonitors?feature_monitor_id=FEATURE_MONITOR_NAME
```


請求 JSON 主體：

```
{
  "feature_selection_config": {
    "feature_configs": [
      {"feature_id":"FEATURE_ID_1", "drift_threshold": "DRIFT_THRESHOLD_1" },
      {"feature_id":"FEATURE_ID_2", "drift_threshold": "DRIFT_THRESHOLD_2" }
    ],
  },
  "schedule_config": {
    "cron": "CRON"
  }
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/featureMonitors?feature_monitor_id=FEATURE_MONITOR_NAME"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/featureMonitors?feature_monitor_id=FEATURE_MONITOR_NAME" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/featureMonitors/FEATURE_MONITOR_NAME/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1beta1.CreateFeatureMonitorOperationMetadata",
    "genericMetadata": {
      "createTime": "2024-12-15T19:35:03.975958Z",
      "updateTime": "2024-12-15T19:35:03.975958Z"
    }
  }
}
```

### Python


嘗試這個範例之前，請先按照
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定操作說明進行設定。


詳情請參閱
[Agent Platform Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest)。


如要向 Agent Platform 驗證，請設定應用程式預設憑證。
詳情請參閱

[為用戶端程式庫設定驗證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication.md.txt#client-libs)。

```python
from google.cloud import aiplatform
from vertexai.resources.preview import feature_store

def create_feature_monitor_sample(
    project: str,
    location: str,
    existing_feature_group_id: str,
    feature_monitor_id: str,
    feature_selection_configs: List[Tuple[str, float]]
    schedule_config: str # Cron string. For example, "0 * * * *" indicates hourly execution.
):
    aiplatform.init(project="PROJECT_ID", location="LOCATION_ID")
    feature_group = feature_store.FeatureGroup("FEATUREGROUP_NAME")
    feature_monitor = feature_group.create_feature_monitor(
        name= "FEATURE_MONITOR_NAME",
        feature_selection_configs=[("FEATURE_ID_1", DRIFT_THRESHOLD_1),("FEATURE_ID_2", DRIFT_THRESHOLD_2)],
        schedule_config="CRON"
        )

```

請替換下列項目：

- <var translate="no">LOCATION_ID</var>：您要建立特徵監控器的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREGROUP_NAME</var>：您要設定特徵監控的特徵群組名稱。
- <var translate="no">FEATURE_MONITOR_NAME</var>：您要建立的新特徵監控器名稱。
- <var translate="no">FEATURE_ID_1</var> 和 <var translate="no">FEATURE_ID_2</var>：您要監控的特徵 ID。
- <var translate="no">DRIFT_THRESHOLD_1</var> 和 <var translate="no">DRIFT_THRESHOLD_2</var>：特徵監控器中每個特徵的漂移閾值。漂移閾值用於偵測特徵漂移。請輸入 `0` 到 `1` 之間的值。如果您未輸入值，閾值預設為 `0.3`。  
  Vertex AI Feature Store 會將目前特徵監控作業的資料快照與前一次特徵監控作業期間的資料快照進行比較。請注意，如要計算分佈偏差，Vertex AI Feature Store 使用 [BigQuery 中的 ML.TFDV_VALIDATE 函式](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-tfdv-validate.md.txt)。  
  至於用來比較統計資料的指標，類別特徵使用 [L-infinity 距離](https://en.wikipedia.org/wiki/Chebyshev_distance)，數值特徵使用 [Jensen-Shannon 散度](https://en.wikipedia.org/wiki/Jensen%E2%80%93Shannon_divergence)。
- <var translate="no">CRON</var>：代表執行特徵監控作業頻率的 Cron 排程運算式。詳情請參閱 [cron](https://en.wikipedia.org/wiki/Cron)。

<br />

## 手動執行特徵監控作業

您可以略過連續排程特徵監控作業之間的等待，改為手動執行特徵監控作業。如果您想立即擷取監控資訊並偵測特徵資料中的異常，而不是等待下一次排程監控作業執行，這個做法就很實用。

### REST


如要透過建立 [`FeatureMonitorJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs.md.txt#FeatureMonitorJob) 資源來手動執行特徵監控作業，請使用
[featureMonitorJobs.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs/create.md.txt)
方法傳送 `POST` 請求。


使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：您要執行特徵監控作業的區域，例如 `us-central1`。
- <var translate="no">FEATUREGROUP_NAME</var>：包含 `FeatureMonitor` 資源的特徵群組名稱。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATURE_MONITOR_NAME</var>：您要為其執行特徵監控作業的 `FeatureMonitor` 資源名稱。


HTTP 方法和網址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/featureMonitors/FEATURE_MONITOR_ID/featureMonitorJobs
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/featureMonitors/FEATURE_MONITOR_ID/featureMonitorJobs"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/featureMonitors/FEATURE_MONITOR_ID/featureMonitorJobs" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/featureMonitors/FEATURE_MONITOR_NAME/featureMonitorJobs/FEATURE_MONITOR_JOB_ID"
}
```

### Python


嘗試這個範例之前，請先按照
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定操作說明進行設定。


詳情請參閱
[Agent Platform Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest)。


如要向 Agent Platform 驗證，請設定應用程式預設憑證。
詳情請參閱

[為用戶端程式庫設定驗證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication.md.txt#client-libs)。

```python
from google.cloud import aiplatform
from vertexai.resources.preview import feature_store

aiplatofrm.init(project="PROJECT_ID", location="LOCATION_ID")

feature_group = FeatureGroup.get("FEATUREGROUP_NAME}")
feature_monitor = feature_group.get_feature_monitor(FEATURE_MONITOR_NAME)
feature_monitor_job = feature_monitor.create_feature_monitor_job()

```

請替換下列項目：

- <var translate="no">LOCATION_ID</var>：您要執行特徵監控作業的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREGROUP_NAME</var>：包含 `FeatureMonitor` 資源的特徵群組名稱。
- <var translate="no">FEATURE_MONITOR_NAME</var>：您要為其執行特徵監控作業的 `FeatureMonitor` 資源名稱。

<br />

## 從監控作業擷取特徵統計資料

您可以擷取特徵監控作業中所有特徵的統計資料，方法是使用特徵監控作業執行期間產生的特徵監控作業 ID，擷取 `FeatureMonitorJob` 資源。您也可以擷取最近一次監控作業中特定資源的特徵統計資料。

### 列出特徵監控作業

下列範例說明如何擷取為指定 `FeatureMonitor` 資源建立的所有 `FeatureMonitorJob` 資源清單。

### REST


如要擷取指定 `FeatureMonitor` 資源的 [`FeatureMonitorJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs.md.txt#FeatureMonitorJob) 資源清單，請使用
[featureMonitorJobs.list](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs/list.md.txt)
方法傳送 `GET` 請求。


使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：`Feature` 資源所在的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREGROUP_NAME</var>：包含 `FeatureMonitor` 資源的特徵群組名稱。
- <var translate="no">FEATURE_MONITOR_NAME</var>：您要列出其特徵監控作業的 `FeatureMonitor` 資源名稱。


HTTP 方法和網址：

```
GET https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/featureMonitors/FEATURE_MONITOR_NAME/featureMonitorJobs
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/featureMonitors/FEATURE_MONITOR_NAME/featureMonitorJobs"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/featureMonitors/FEATURE_MONITOR_NAME/featureMonitorJobs" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應：

```
{
  "featureMonitorJobs": [
    {
      "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/featureMonitors/FEATURE_MONITOR_NAME/featureMonitorJobs/FEATURE_MONITOR_JOB_ID_1",
      "createTime": "2024-12-18T19:18:18.077161Z",
      "finalStatus": {},
      "featureSelectionConfig": {
        "featureConfigs": [
          {
            "featureId": "feature_name_1",
            "driftThreshold": 0.2
          },
          {
            "featureId": "feature_name_2",
            "driftThreshold": 0.2
          }
        ]
      }
    },
    {
      "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/featureMonitors/FEATURE_MONITOR_NAME/featureMonitorJobs/FEATURE_MONITOR_JOB_ID_2",
      "createTime": "2024-12-19T19:18:30.859921Z",
      "finalStatus": {},
      "featureSelectionConfig": {
        "featureConfigs": [
          {
            "featureId": "feature_name_1",
            "driftThreshold": 0.2
          },
          {
            "featureId": "feature_name_2",
            "driftThreshold": 0.2
          }
        ]
      }
    }
  ]
}
```

### Python


嘗試這個範例之前，請先按照
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定操作說明進行設定。


詳情請參閱
[Agent Platform Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest)。


如要向 Agent Platform 驗證，請設定應用程式預設憑證。
詳情請參閱

[為用戶端程式庫設定驗證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication.md.txt#client-libs)。

```python
from google.cloud import aiplatform
from vertexai.resources.preview import feature_store

aiplatofrm.init(project="PROJECT_ID", location="LOCATION_ID")

feature_group = FeatureGroup.get("FEATUREGROUP_NAME")
feature_monitor = feature_group.get_feature_monitor(FEATURE_MONITOR_NAME)
feature_monitor_jobs = feature_monitor.list_feature_monitor_jobs()

```

請替換下列項目：

- <var translate="no">LOCATION_ID</var>：`Feature` 資源所在的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREGROUP_NAME</var>：包含 `FeatureMonitor` 資源的特徵群組名稱。
- <var translate="no">FEATURE_MONITOR_NAME</var>：您要列出其特徵監控作業的 `FeatureMonitor` 資源名稱。

<br />

### 查看監控作業的特徵統計資料

下列範例說明如何查看特徵監控作業中所有特徵的統計資料。針對每個特徵，統計資料和異常都會以
[`FeatureNameStatistics`](https://www.tensorflow.org/tfx/tf_metadata/api_docs/python/tfmd/proto/statistics_pb2/FeatureNameStatistics) 格式顯示。

### REST


如要透過擷取 [`FeatureMonitorJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs.md.txt#FeatureMonitorJob) 資源來查看監控作業的特徵統計資料，請使用
[featureMonitorJobs.get](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs/get.md.txt)
方法傳送 `GET` 請求。


使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：執行特徵監控作業的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREGROUP_NAME</var>：包含 `FeatureMonitor` 資源的特徵群組名稱。
- <var translate="no">FEATURE_MONITOR_NAME</var>：執行特徵監控作業所針對的 `FeatureMonitor` 資源名稱。
- <var translate="no">FEATURE_MONITOR_JOB_ID</var>：您要擷取的 FeatureMonitorJob 資源 ID。


HTTP 方法和網址：

```
GET https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/featureMonitors/FEATURE_MONITOR_NAME/featureMonitorJobs/FEATURE_MONITOR_JOB_ID
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/featureMonitors/FEATURE_MONITOR_NAME/featureMonitorJobs/FEATURE_MONITOR_JOB_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/featureMonitors/FEATURE_MONITOR_NAME/featureMonitorJobs/FEATURE_MONITOR_JOB_ID" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/featureMonitors/FEATURE_MONITOR_NAME/featureMonitorJobs/FEATURE_MONITOR_JOB_ID",
  "createTime": "2024-12-19T19:18:18.077161Z",
  "finalStatus": {},
  "jobSummary": {
    "featureStatsAndAnomalies": [
      {
        "featureId": "feature_id_1",
        "featureStats": {
          "name": "feature_name_1",
          "type": "STRING",
          "stringStats": {
            "commonStats": {
              "numNonMissing": "6",
              "minNumValues": "1",
              "maxNumValues": "1",
              "avgNumValues": 1,
              "numValuesHistogram": {
                "buckets": [
                  {
                    "lowValue": 1,
                    "highValue": 1,
                    "sampleCount": 0.6
                  },
                  {
                    "lowValue": 1,
                    "highValue": 1,
                    "sampleCount": 0.6
                  }
                ],
                "type": "QUANTILES"
              },
              "totNumValues": "6"
            },
            "unique": "2",
            "topValues": [
              {
                "value": "59",
                "frequency": 2
              },
              {
                "value": "19",
                "frequency": 1
              }
            ],
            "avgLength": 2,
            "rankHistogram": {
              "buckets": [
                {
                  "label": "59",
                  "sampleCount": 2
                },
                {
                  "lowRank": "1",
                  "highRank": "1",
                  "label": "19",
                  "sampleCount": 1
                }
              ]
            }
          }
        },
        "statsTime": "2024-12-19T19:18:18.077161Z",
        "featureMonitorJobId": "FEATURE_MONITOR_JOB_ID",
        "featureMonitorId": "FEATURE_MONITOR_NAME"
      },
      {
        "featureId": "feature_id_2",
        "featureStats": {
          "name": "feature_name_1",
          "type": "STRING",
          "stringStats": {
            "commonStats": {
              "numNonMissing": "6",
              "minNumValues": "1",
              "maxNumValues": "1",
              "avgNumValues": 1,
              "numValuesHistogram": {
                "buckets": [
                  {
                    "lowValue": 1,
                    "highValue": 1,
                    "sampleCount": 0.6
                  },
                  {
                    "lowValue": 1,
                    "highValue": 1,
                    "sampleCount": 0.6
                  }
                ],
                "type": "QUANTILES"
              },
              "totNumValues": "6"
            },
            "unique": "2",
            "topValues": [
              {
                "value": "59",
                "frequency": 2
              },
              {
                "value": "19",
                "frequency": 1
              }
            ],
            "avgLength": 2,
            "rankHistogram": {
              "buckets": [
                {
                  "label": "59",
                  "sampleCount": 2
                },
                {
                  "lowRank": "1",
                  "highRank": "1",
                  "label": "19",
                  "sampleCount": 1
                }
              ]
            }
          }
        },
        "statsTime": "2024-12-19T19:18:18.077161Z",
        "featureMonitorJobId": "FEATURE_MONITOR_JOB_ID",
        "featureMonitorId": "FEATURE_MONITOR_NAME"
      }
    ]
  },
  "driftBaseFeatureMonitorJobId": "2250003330000300000",
  "driftBaseSnapshotTime": "2024-12-12T16:00:01.211686Z",
  "featureSelectionConfig": {
    "featureConfigs": [
      {
        "featureId": "feature_id_1",
        "driftThreshold": 0.2
      },
      {
        "featureId": "feature_id_2",
        "driftThreshold": 0.2
      }
    ]
  },
  "triggerType": "FEATURE_MONITOR_JOB_TRIGGER_ON_DEMAND"
}
```

### Python


嘗試這個範例之前，請先按照
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定操作說明進行設定。


詳情請參閱
[Agent Platform Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest)。


如要向 Agent Platform 驗證，請設定應用程式預設憑證。
詳情請參閱

[為用戶端程式庫設定驗證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication.md.txt#client-libs)。

```python
from google.cloud import aiplatform
from vertexai.resources.preview import feature_store

aiplatofrm.init(project="PROJECT_ID", location="LOCATION_ID")
feature_group = FeatureGroup.get("FEATUREGROUP_NAME"})

feature_monitor = feature_group.get_feature_monitor("FEATURE_MONITOR_NAME")
feature_monitor_job = feature_monitor.get_feature_monitor_job("FEATURE_MONITOR_JOB_ID)")

# Retrieve feature stats and anomalies
feature_stats_and_anomalies = feature_monitor_job.feature_stats_and_anomalies
print(feature_stats_and_anomalies)

```

請替換下列項目：

- <var translate="no">LOCATION_ID</var>：執行特徵監控作業的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREGROUP_NAME</var>：包含 `FeatureMonitor` 資源的特徵群組名稱。
- <var translate="no">FEATURE_MONITOR_NAME</var>：執行特徵監控作業所針對的 `FeatureMonitor` 資源名稱。
- <var translate="no">FEATURE_MONITOR_JOB_ID</var>：您要擷取的 `FeatureMonitorJob` 資源 ID。

<br />

### 查看特定特徵的特徵統計資料

您可以從最近執行的特徵監控作業中擷取特定特徵的統計資料，方法是擷取特徵詳細資料，並指定要擷取統計資料的監控作業數量。統計資料和異常會以
[`FeatureNameStatistics`](https://www.tensorflow.org/tfx/tf_metadata/api_docs/python/tfmd/proto/statistics_pb2/FeatureNameStatistics) 格式顯示。

下列範例說明如何查看特定特徵在指定數量之最近特徵監控作業中的統計資料。

### REST


如要查看 [`Feature`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features.md.txt#resource:-feature) 資源中特定特徵的統計資料，請使用
[features.get](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features/get.md.txt)
方法傳送 `GET` 請求，並指定要擷取統計資料的監控作業數量。


使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：執行特徵監控作業的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREGROUP_NAME</var>：包含該特徵的特徵群組名稱。
- <var translate="no">FEATURE_NAME</var>：您要擷取其特徵統計資料的 `Feature` 資源名稱。
- <var translate="no">LATEST_STATS_COUNT</var>：要擷取特徵統計資料的最近監控作業數量。


HTTP 方法和網址：

```
GET https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/features/FEATURE_NAME?feature_stats_and_anomaly_spec.latest_stats_count=LATEST_STATS_COUNT
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/features/FEATURE_NAME?feature_stats_and_anomaly_spec.latest_stats_count=LATEST_STATS_COUNT"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/features/FEATURE_NAME?feature_stats_and_anomaly_spec.latest_stats_count=LATEST_STATS_COUNT" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/features/FEATURE_NAME",
  "createTime": "2024-12-19T21:17:23.373559Z",
  "updateTime": "2024-12-19T21:17:23.373559Z",
  "etag": "sample_etag",
  "featureStatsAndAnomaly": [
    {
      "featureStats": {
        "name": "FEATURE_NAME",
        "type": "STRING",
        "stringStats": {
          "commonStats": {
            "numNonMissing": "4",
            "minNumValues": "1",
            "maxNumValues": "1",
            "avgNumValues": 1,
            "numValuesHistogram": {
              "buckets": [
                {
                  "lowValue": 1,
                  "highValue": 1,
                  "sampleCount": 0.4
                },
                {
                  "lowValue": 1,
                  "highValue": 1,
                  "sampleCount": 0.4
                },
                {
                  "lowValue": 1,
                  "highValue": 1,
                  "sampleCount": 0.4
                },
                {
                  "lowValue": 1,
                  "highValue": 1,
                  "sampleCount": 0.4
                }
              ],
              "type": "QUANTILES"
            },
            "totNumValues": "4"
          },
          "unique": "4",
          "topValues": [
            {
              "value": "feature_value_1",
              "frequency": 1
            },
            {
              "value": "feature_value_2",
              "frequency": 1
            },
            {
              "value": "feature_value_3",
              "frequency": 1
            },
            {
              "value": "feature_value_4",
              "frequency": 1
            }
          ],
          "avgLength": 4,
          "rankHistogram": {
            "buckets": [
              {
                "label": "label_1",
                "sampleCount": 1
              },
              {
                "lowRank": "1",
                "highRank": "1",
                "label": "label_2",
                "sampleCount": 1
              },
              {
                "lowRank": "2",
                "highRank": "2",
                "label": "label_3",
                "sampleCount": 1
              },
              {
                "lowRank": "3",
                "highRank": "3",
                "label": "label_4",
                "sampleCount": 1
              }
            ]
          }
        }
      },
      "driftDetectionThreshold": 0.1,
      "statsTime": "2024-12-19T22:00:02.734796Z",
      "featureMonitorJobId": "feature_monitor_job_id_1",
      "featureMonitorId": "feature_monitor_name_1"
    }
  ],
  "versionColumnName": "version_column_name"
}
```

### Python


嘗試這個範例之前，請先按照
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定操作說明進行設定。


詳情請參閱
[Agent Platform Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest)。


如要向 Agent Platform 驗證，請設定應用程式預設憑證。
詳情請參閱

[為用戶端程式庫設定驗證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication.md.txt#client-libs)。

```python
from google.cloud import aiplatform
from vertexai.resources.preview import feature_store

aiplatofrm.init(project="PROJECT_ID", location="LOCATION_ID")

feature_group = FeatureGroup.get("FEATUREGROUP_NAME"})
feature_stats_and_anomalies = feature_group.get_feature("FEATURE_NAME", latest_stats_count=LATEST_STATS_COUNT)
print(feature_stats_and_anomalies)

```

請替換下列項目：

- <var translate="no">LOCATION_ID</var>：執行特徵監控作業的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREGROUP_NAME</var>：包含 `FeatureMonitor` 資源的特徵群組名稱。
- <var translate="no">FEATURE_NAME</var>：您要擷取其特徵統計資料的特徵名稱。
- <var translate="no">LATEST_STATS_COUNT</var>：要擷取特徵統計資料的最近監控作業數量。

<br />

## 使用案例範例：使用特徵監控偵測特徵漂移

您可以使用特徵監控來偵測特徵資料中的異常，也就是特徵漂移。漂移是指 BigQuery 中的特徵資料隨著時間出現顯著且未預期的變化。Vertex AI Feature Store 會將監控作業執行當下的快照與前一次監控作業執行期間的資料快照進行比較，協助您識別特徵漂移。

對於特徵監控器中包含的任一特徵，如果兩個快照之間的差異超過 [`drift_threshold`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureSelectionConfig.md.txt#FeatureConfig) 參數中指定的閾值，Vertex AI Feature Store 就會識別出特徵漂移，並在 `FeatureMonitorJob` 資源中傳回下列資訊：

- `driftDetected` 參數設為 `true`。

- 兩個快照之間的分佈偏差。
  對於數值特徵，Vertex AI Feature Store 使用 [Jensen-Shannon 散度](https://en.wikipedia.org/wiki/Jensen-Shannon_Divergence)計算這個值。
  對於類別特徵，Vertex AI Feature Store 使用 [L-infinity 距離](https://en.wikipedia.org/wiki/Chebyshev_distance)計算這個值。

- 分佈偏差所超過的閾值。

下列範例說明如何擷取 `FeatureMonitorJob` 資源，並確認是否偵測到漂移。

### REST


如要擷取 [`FeatureMonitorJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs.md.txt#FeatureMonitorJob) 資源，請使用
[featureMonitorJobs.get](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs/get.md.txt)
方法傳送 `GET` 請求。


使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：執行特徵監控作業的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREGROUP_NAME</var>：包含 `FeatureMonitor` 資源的特徵群組名稱。
- <var translate="no">FEATURE_MONITOR_NAME</var>：執行特徵監控作業所針對的 `FeatureMonitor` 資源名稱。
- <var translate="no">FEATURE_MONITOR_JOB_ID</var>：您要擷取的 `FeatureMonitorJob` 資源 ID。


HTTP 方法和網址：

```
GET https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/featureMonitors/FEATURE_MONITOR_NAME/featureMonitorJobs/FEATURE_MONITOR_JOB_ID
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/featureMonitors/FEATURE_MONITOR_NAME/featureMonitorJobs/FEATURE_MONITOR_JOB_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/featureMonitors/FEATURE_MONITOR_NAME/featureMonitorJobs/FEATURE_MONITOR_JOB_ID" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/featureMonitors/FEATURE_MONITOR_NAME/featureMonitorJobs/FEATURE_MONITOR_JOB_ID",
  "createTime": "2024-12-14T19:45:30.026522Z",
  "finalStatus": {},
  "jobSummary": {
    "featureStatsAndAnomalies": [
      {
        "featureId": "feature_id_1",
        "featureStats": {
          "name": "feature_name_1",
          "type": "STRING",
          "stringStats": {
            "commonStats": {
              "numNonMissing": "3",
              "minNumValues": "1",
              "maxNumValues": "1",
              "avgNumValues": 1,
              "numValuesHistogram": {
                "buckets": [
                  {
                    "lowValue": 1,
                    "highValue": 1,
                    "sampleCount": 0.9
                  },
                  {
                    "lowValue": 1,
                    "highValue": 1,
                    "sampleCount": 0.9
                  },
                  {
                    "lowValue": 1,
                    "highValue": 1,
                    "sampleCount": 0.9
                  }
                ],
                "type": "QUANTILES"
              },
              "totNumValues": "3"
            },
            "unique": "3",
            "topValues": [
              {
                "value": "sample_value_1",
                "frequency": 1
              },
              {
                "value": "sample_value_2",
                "frequency": 1
              },
              {
                "value": "sample_value_3",
                "frequency": 1
              }
            ],
            "avgLength": 3,
            "rankHistogram": {
              "buckets": [
                {
                  "label": "sample_label_1",
                  "sampleCount": 1
                },
                {
                  "lowRank": "1",
                  "highRank": "1",
                  "label": "sample_label_2",
                  "sampleCount": 1
                },
                {
                  "lowRank": "2",
                  "highRank": "3",
                  "label": "sample_label_3",
                  "sampleCount": 1
                }
              ]
            }
          }
        },
        "distributionDeviation": 0.1388880008888000,
        "driftDetectionThreshold": 0.1,
        "driftDetected": true,
        "statsTime": "2024-12-15T19:45:37.026522Z",
        "featureMonitorJobId": "FEATURE_MONITOR_JOB_ID",
        "featureMonitorId": "FEATURE_MONITOR_NAME"
      }
    ]
  },
  "driftBaseFeatureMonitorJobId": "2250003330000300000",
  "driftBaseSnapshotTime": "2024-12-12T18:18:18.077161Z",
  "description": "sample_feature_monitor_job_description",
  "featureSelectionConfig": {
    "featureConfigs": [
      {
        "featureId": "feature_name",
        "driftThreshold": 0.1
      }
    ]
  },
  "triggerType": "FEATURE_MONITOR_JOB_TRIGGER_ON_DEMAND"
}
```

### Python


嘗試這個範例之前，請先按照
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定操作說明進行設定。


詳情請參閱
[Agent Platform Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest)。


如要向 Agent Platform 驗證，請設定應用程式預設憑證。
詳情請參閱

[為用戶端程式庫設定驗證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication.md.txt#client-libs)。

```python
from google.cloud import aiplatform
from vertexai.resources.preview import feature_store

aiplatofrm.init(project="PROJECT_ID", location="LOCATION_ID")
feature_group = FeatureGroup.get("FEATUREGROUP_NAME"})
feature_monitor = feature_group.get_feature_monitor("FEATURE_MONITOR_NAME")
feature_monitor_job = feature_monitor.get_feature_monitor_job("FEATURE_MONITOR_JOB_ID)")

# Retrieve feature stats and anomalies
feature_stats_and_anomalies = feature_monitor_job.feature_stats_and_anomalies
print(feature_stats_and_anomalies)

# Check whether drifts are detected
for feature_stats_and_anomalies in feature_monitor_job.feature_stats_and_anomalies:
    print("feature: ", feature_stats_and_anomalies.feature_id)
    print("distribution deviation: ", feature_stats_and_anomalies.distribution_deviation)
    print("drift detected: ", feature_stats_and_anomalies.drift_detected)

```

請替換下列項目：

- <var translate="no">LOCATION_ID</var>：執行特徵監控作業的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREGROUP_NAME</var>：包含 `FeatureMonitor` 資源的特徵群組名稱。
- <var translate="no">FEATURE_MONITOR_NAME</var>：執行特徵監控作業所針對的 `FeatureMonitor` 資源名稱。
- <var translate="no">FEATURE_MONITOR_JOB_ID</var>：您要擷取的 `FeatureMonitorJob` 資源 ID。

<br />
