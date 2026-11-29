---
title: "表格工作流程的服務帳戶"
original_title: "Service Accounts"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/service-accounts"
lastmod: "2026-11-20T00:25:30+00:00"
---

本頁說明下列表格工作流程的服務帳戶：

- [端到端 AutoML 表格工作流程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/service-accounts.md.txt#e2e-automl)
- [預測表格工作流程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/service-accounts.md.txt#forecasting)
- [Wide \& Deep 表格工作流程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/service-accounts.md.txt#fte-workflow)
- [Prophet](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/service-accounts.md.txt#fte-workflow)
- [ARIMA+](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/service-accounts.md.txt#arima)

## 端到端 AutoML 表格工作流程的服務帳戶

此工作流程使用下列服務帳戶：

| 服務帳戶 | 說明 | 預設主體 | 預設名稱 | 可覆寫 |
|---|---|---|---|---|
| [Gemini Enterprise Agent Platform Pipelines 的服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/service-accounts.md.txt#e2e-automl-pipelines) | 執行管道的服務帳戶 | `PROJECT_NUMBER-compute@developer.gserviceaccount.com` | `Compute Engine default service account` | 是 |
| [Dataflow 工作站的服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/service-accounts.md.txt#e2e-automl-dataflow) | 執行 Dataflow 工作站的服務帳戶 | `PROJECT_NUMBER-compute@developer.gserviceaccount.com` | `Compute Engine default service account` | 是 |
| [AI Platform Service Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/service-accounts.md.txt#e2e-automl-aip) | 執行訓練容器的服務帳戶。 | `service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com` | `AI Platform Service Agent` | 否 |

您可以將部分服務帳戶變更為您選擇的帳戶。 詳情請參閱[使用端到端 AutoML 表格工作流程訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl-train.md.txt)，以瞭解 Google Cloud 控制台或 API 的專屬操作說明。

### Gemini Enterprise Agent Platform Pipelines 的服務帳戶

請在管道專案中，將下列角色授予 Gemini Enterprise Agent Platform Pipelines 的服務帳戶：

| 角色 | 權限 |
|---|---|
| [Agent Platform User](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#predefined-roles) | `aiplatform.metadataStores.get` 可讓服務帳戶建立管道工作。 `aiplatform.models.upload` 可讓服務帳戶上傳模型。 |
| [Storage Object Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | Storage Object Admin 的 `storage.objects.get` 與 `storage.objects.create` 權限可讓服務帳戶存取管道工作根目錄的值區。 即使您未使用 Cloud Storage 資料來源，服務帳戶仍需要這些權限。 |
| [Dataflow Developer](https://docs.cloud.google.com/dataflow/docs/concepts/access-control.md.txt#dataflow.developer) | `dataflow.jobs.create` 可讓服務帳戶在評估期間建立 Dataflow 工作。 |
| [Service Account User](https://docs.cloud.google.com/iam/docs/roles-permissions/iam.md.txt#iam.serviceAccountUser) | `iam.serviceAccounts.actAs` 可讓 Agent Platform Pipelines 服務帳戶在評估期間擔任 Dataflow 工作站服務帳戶。 |

### Dataflow 工作站的服務帳戶

請在管道專案中，將下列角色授予 Dataflow 工作站的服務帳戶：

| 角色 | 權限 |
|---|---|
| [Dataflow Worker](https://docs.cloud.google.com/dataflow/docs/concepts/access-control.md.txt#dataflow.worker) | 此角色可讓服務帳戶存取執行 Dataflow 工作所需的資源。 |
| [Storage Object Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 此角色可讓服務帳戶存取 Cloud Storage 值區。 即使您未使用 Cloud Storage 資料來源，服務帳戶仍需要這些權限。 此角色包含 [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) 角色授予的所有權限。 |

此外，請根據您的資料來源類型，將下列角色授予 Dataflow 工作站服務帳戶：

| 資料來源 | 角色 | 授予角色的位置 |
|---|---|---|
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables) | [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | 執行管道的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables) | [BigQuery Job User](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.jobUser) | 執行管道的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 資料表所屬的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables)的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | 執行管道的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables)的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Job User](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.jobUser) | 執行管道的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables)的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 檢視表所屬的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables)的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 資料表所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) （來源為 Cloud Storage 檔案） | [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | 執行管道的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) （來源為 Cloud Storage 檔案） | [BigQuery Job User](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.jobUser) | 執行管道的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) （來源為 Cloud Storage 檔案） | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 外部資料表所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) （來源為 Cloud Storage 檔案） | [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 來源檔案所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)（來源為 Cloud Storage 檔案）的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | 執行管道的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)（來源為 Cloud Storage 檔案）的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Job User](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.jobUser) | 執行管道的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)（來源為 Cloud Storage 檔案）的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 檢視表所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)（來源為 Cloud Storage 檔案）的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 外部資料表所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)（來源為 Cloud Storage 檔案）的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 來源檔案所屬的專案 |
| Cloud Storage 檔案 | [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 檔案所屬的專案 |

下表說明這些角色：

| 角色 | 權限 |
|---|---|
| [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | `bigquery.jobs.get` 與 `bigquery.jobs.create` 權限可讓服務帳戶使用 BigQuery 資料集。 `bigquery.jobs.create` 可讓服務帳戶在統計資料與範例產生期間建立暫存 BigQuery 資料集。 此角色包含 [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) 角色授予的所有權限。 |
| [BigQuery Job User](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.jobUser) | `bigquery.jobs.create` 可讓服務帳戶使用 BigQuery 資料集。 |
| [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 此角色為服務帳戶提供 BigQuery 資料集的存取權。 |
| [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | `storage.objects.get` 可讓服務帳戶存取 Cloud Storage 檔案。 |

### AI Platform Service Agent

請確認管道專案中的 AI Platform Service Agent 具備下列角色：

| 角色 | 權限 |
|---|---|
| [Vertex AI Service Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#service-agents) | 此角色會授予服務代理程式權限。 這些權限包括 `storage.object.get` 權限，以及 Artifact Registry 存放區中容器映像檔的存取權。 |

如果您的資料來源是來自其他專案的 BigQuery 資料集，請將下列角色授予資料集專案中的 AI Platform Service Agent：

| 角色 | 權限 |
|---|---|
| [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | `bigquery.tables.get` 可讓服務帳戶在啟動 Dataflow 工作前取得 BigQuery 資料集的資訊。 |

如果您的資料來源是來自其他專案的 Cloud Storage 檔案，請將下列角色授予檔案專案中的 AI Platform Service Agent：

|---|---|
| [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | `storage.objects.list` 可讓服務帳戶在啟動 Dataflow 工作前取得 Cloud Storage 檔案的資訊。 |

## 預測表格工作流程的服務帳戶

此工作流程使用下列服務帳戶：

| 服務帳戶 | 說明 | 預設主體 | 預設名稱 | 可覆寫 |
|---|---|---|---|---|
| [Gemini Enterprise Agent Platform Pipelines 的服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/service-accounts.md.txt#forecasting-pipelines) | 執行管道的服務帳戶 | `PROJECT_NUMBER-compute@developer.gserviceaccount.com` | `Compute Engine default service account` | 是 |
| [Dataflow 工作站的服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/service-accounts.md.txt#forecasting-dataflow) | 執行 Dataflow 工作站的服務帳戶 | `PROJECT_NUMBER-compute@developer.gserviceaccount.com` | `Compute Engine default service account` | 是 |
| [AI Platform Service Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/service-accounts.md.txt#forecasting-aip) | 執行訓練容器的服務帳戶。 | `service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com` | `AI Platform Service Agent` | 否 |

您可以將部分服務帳戶變更為您選擇的帳戶。 詳情請參閱[使用預測表格工作流程訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/forecasting-train.md.txt).

### Gemini Enterprise Agent Platform Pipelines 的服務帳戶


請在管道專案中，將下列角色授予 Gemini Enterprise Agent Platform Pipelines 的服務帳戶：

| 角色 | 權限 |
|---|---|
| [Agent Platform User](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#predefined-roles) | `aiplatform.metadataStores.get` 可讓服務帳戶建立管道工作。 `aiplatform.models.upload` 可讓服務帳戶上傳模型。 |
| [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | `bigquery.tables.create` 可讓服務帳戶在啟動 Dataflow 工作前，為特徵轉換引擎建立暫存資料表。 即使您的資料來源不是 BigQuery 資料集，服務帳戶仍需要此權限。 此角色包含 [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) 角色授予的所有權限。 |
| [BigQuery Job User](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.jobUser) | `bigquery.jobs.create` 可讓服務帳戶在啟動 Dataflow 工作前，為特徵轉換引擎執行 BigQuery 工作。 即使您的資料來源不是 BigQuery 資料集，服務帳戶仍需要此權限。 |
| [Service Account User](https://docs.cloud.google.com/iam/docs/roles-permissions/iam.md.txt#iam.serviceAccountUser) | `iam.serviceAccounts.actAs` 可讓 Agent Platform Pipelines 服務帳戶在評估期間擔任 Dataflow 工作站服務帳戶。 |
| [Dataflow Developer](https://docs.cloud.google.com/dataflow/docs/concepts/access-control.md.txt#dataflow.developer) | 此角色提供執行 Dataflow 工作所需的資源存取權。 |

此外，請根據您的資料來源類型，將下列角色授予 Gemini Enterprise Agent Platform Pipelines 服務帳戶：

| 資料來源 | 角色 | 授予角色的位置 |
|---|---|---|
| Cloud Storage 檔案 | [Storage Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 檔案所屬的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables) | [Storage Object Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 執行管道的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 資料表所屬的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables)的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [Storage Object Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 執行管道的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables)的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 檢視表所屬的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables)的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 資料表所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) （來源為 Cloud Storage 檔案） | [Storage Object Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 執行管道的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) （來源為 Cloud Storage 檔案） | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 外部資料表所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) （來源為 Cloud Storage 檔案） | [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 來源檔案所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)（來源為 Cloud Storage 檔案）的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [Storage Object Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 執行管道的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)（來源為 Cloud Storage 檔案）的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 檢視表所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)（來源為 Cloud Storage 檔案）的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 外部資料表所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)（來源為 Cloud Storage 檔案）的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 來源檔案所屬的專案 |

下表說明這些角色：

|---|---|
| [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | `bigquery.tables.get` 為服務帳戶提供資料集的存取權。 服務帳戶在管道特徵轉換引擎步驟中啟動 Dataflow 工作前，需要此存取權。 |
| [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | `storage.objects.get` 可讓服務帳戶存取來源 Cloud Storage 檔案。 |
| [Storage Object Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | `storage.objects.get` 與 `storage.objects.create` 權限可讓服務帳戶存取管道工作根目錄的值區。 即使您的資料來源不是 Cloud Storage 檔案，服務帳戶在管道專案中仍需要這些權限。 此角色包含 [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) 角色授予的所有權限。 |
| [Storage Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | `storage.buckets.*` 權限可讓服務帳戶在管道特徵轉換引擎步驟中驗證 Cloud Storage 值區。 此角色包含 [Storage Object Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) 角色授予的所有權限。 |

<br />

如果您執行模型評估，請提供一個 BigQuery 資料集，作為預測範例的目的地。在含有此資料集的專案中，請將下列角色授予 Gemini Enterprise Agent Platform Pipelines 服務帳戶：

| 角色 | 權限 |
|---|---|
| [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 此角色可讓服務帳戶查看 BigQuery 資料。 |
| [BigQuery Job User](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.jobUser) | `bigquery.jobs.create` 可讓服務帳戶建立 BigQuery 工作。 |

### Dataflow 工作站的服務帳戶


請在管道專案中，將下列角色授予 Dataflow 工作站的服務帳戶：

| 角色 | 權限 |
|---|---|
| [Storage Object Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 此角色可讓服務帳戶存取 Cloud Storage 值區。 即使您的資料來源不是 Cloud Storage 檔案，服務帳戶仍需要這些權限。 |
| [BigQuery Job User](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.jobUser) | `bigquery.jobs.create` 可讓服務帳戶執行管道的特徵轉換引擎步驟。 即使您的資料來源不是 BigQuery 資料集，服務帳戶仍需要此權限。 |
| [Dataflow Worker](https://docs.cloud.google.com/dataflow/docs/concepts/access-control.md.txt#dataflow.worker) | 服務帳戶需要此角色授予的所有權限。 |

此外，請根據您的資料來源類型，將下列角色授予 Dataflow 工作站服務帳戶：

| 資料來源 | 角色 | 授予角色的位置 |
|---|---|---|
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables) | [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | 執行管道的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 資料表所屬的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables)的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | 執行管道的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables)的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 檢視表所屬的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables)的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 資料表所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) （來源為 Cloud Storage 檔案） | [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | 執行管道的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) （來源為 Cloud Storage 檔案） | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 外部資料表所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) （來源為 Cloud Storage 檔案） | [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 來源檔案所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)（來源為 Cloud Storage 檔案）的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | 執行管道的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)（來源為 Cloud Storage 檔案）的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 檢視表所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)（來源為 Cloud Storage 檔案）的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 外部資料表所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)（來源為 Cloud Storage 檔案）的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 來源檔案所屬的專案 |
| Cloud Storage 檔案 | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 執行管道的專案 |

下表說明這些角色：

| 角色 | 權限 |
|---|---|
| [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | `bigquery.tables.get` 提供管道特徵轉換引擎步驟中資料集的存取權。 即使您的資料來源不是 BigQuery 資料集，服務帳戶仍需要此權限。 |
| [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | 此角色可讓服務帳戶在管道特徵轉換引擎步驟期間查詢資料表並建立暫存資料表。 此角色包含 [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) 角色授予的所有權限。 |
| [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | `storage.objects.get` 可讓服務帳戶存取 Cloud Storage 檔案。 |

<br />

### AI Platform Service Agent


請確認管道專案中的 AI Platform Service Agent 具備下列角色：

| 角色 | 權限 |
|---|---|
| [Vertex AI Service Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#service-agents) | 此角色會授予服務代理程式權限。 這些權限包括 `storage.object.get` 權限，以及 Artifact Registry 存放區中容器映像檔的存取權。 |

<br />

如果您執行模型評估，請提供一個 BigQuery 資料集，作為預測範例的目的地。在含有此資料集的專案中，請將下列角色授予 Gemini Enterprise Agent Platform Pipelines 服務帳戶：

| 角色 | 權限 |
|---|---|
| [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | 此角色可讓服務帳戶編輯 BigQuery 資料。 |
| [BigQuery Job User](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.jobUser) | `bigquery.jobs.create` 可讓服務帳戶建立 BigQuery 工作。 |

## Wide \& Deep 表格工作流程與 Prophet 的服務帳戶

這些工作流程使用下列服務帳戶：

| 服務帳戶 | 說明 | 預設主體 | 預設名稱 | 可覆寫 |
|---|---|---|---|---|
| [Gemini Enterprise Agent Platform Pipelines 的服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/service-accounts.md.txt#fte-workflow-pipelines) | 執行管道的服務帳戶 | `PROJECT_NUMBER-compute@developer.gserviceaccount.com` | `Compute Engine default service account` | 是 |
| [Dataflow 工作站的服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/service-accounts.md.txt#fte-workflow-dataflow) | 執行 Dataflow 工作站的服務帳戶 | `PROJECT_NUMBER-compute@developer.gserviceaccount.com` | `Compute Engine default service account` | 是 |
| [AI Platform Service Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/service-accounts.md.txt#fte-workflow-aip) | 執行訓練容器的服務帳戶。 | `service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com` | `AI Platform Service Agent` | 否 |

您可以將部分服務帳戶變更為您選擇的帳戶。
如需 Prophet 的操作說明，請參閱 [使用 Prophet 進行預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-prophet.md.txt).

### Gemini Enterprise Agent Platform Pipelines 的服務帳戶


請在管道專案中，將下列角色授予 Gemini Enterprise Agent Platform Pipelines 的服務帳戶：

| 角色 | 權限 |
|---|---|
| [Agent Platform User](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#predefined-roles) | `aiplatform.metadataStores.get` 可讓服務帳戶建立管道工作。 `aiplatform.models.upload` 可讓服務帳戶上傳模型。 |
| [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | `bigquery.tables.create` 可讓服務帳戶在啟動 Dataflow 工作前，為特徵轉換引擎建立暫存資料表。 即使您的資料來源不是 BigQuery 資料集，服務帳戶仍需要此權限。 此角色包含 [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) 角色授予的所有權限。 |
| [BigQuery Job User](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.jobUser) | `bigquery.jobs.create` 可讓服務帳戶在啟動 Dataflow 工作前，為特徵轉換引擎執行 BigQuery 工作。 即使您的資料來源不是 BigQuery 資料集，服務帳戶仍需要此權限。 |
| [Service Account User](https://docs.cloud.google.com/iam/docs/roles-permissions/iam.md.txt#iam.serviceAccountUser) | `iam.serviceAccounts.actAs` 可讓 Agent Platform Pipelines 服務帳戶在評估期間擔任 Dataflow 工作站服務帳戶。 |
| [Dataflow Developer](https://docs.cloud.google.com/dataflow/docs/concepts/access-control.md.txt#dataflow.developer) | 此角色提供執行 Dataflow 工作所需的資源存取權。 |

此外，請根據您的資料來源類型，將下列角色授予 Gemini Enterprise Agent Platform Pipelines 服務帳戶：

| 資料來源 | 角色 | 授予角色的位置 |
|---|---|---|
| Cloud Storage 檔案 | [Storage Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 檔案所屬的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables) | [Storage Object Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 執行管道的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 資料表所屬的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables)的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [Storage Object Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 執行管道的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables)的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 檢視表所屬的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables)的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 資料表所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) （來源為 Cloud Storage 檔案） | [Storage Object Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 執行管道的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) （來源為 Cloud Storage 檔案） | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 外部資料表所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) （來源為 Cloud Storage 檔案） | [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 來源檔案所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)（來源為 Cloud Storage 檔案）的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [Storage Object Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 執行管道的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)（來源為 Cloud Storage 檔案）的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 檢視表所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)（來源為 Cloud Storage 檔案）的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 外部資料表所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)（來源為 Cloud Storage 檔案）的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 來源檔案所屬的專案 |

下表說明這些角色：

|---|---|
| [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | `bigquery.tables.get` 為服務帳戶提供資料集的存取權。 服務帳戶在管道特徵轉換引擎步驟中啟動 Dataflow 工作前，需要此存取權。 |
| [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | `storage.objects.get` 可讓服務帳戶存取來源 Cloud Storage 檔案。 |
| [Storage Object Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | `storage.objects.get` 與 `storage.objects.create` 權限可讓服務帳戶存取管道工作根目錄的值區。 即使您的資料來源不是 Cloud Storage 檔案，服務帳戶在管道專案中仍需要這些權限。 此角色包含 [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) 角色授予的所有權限。 |
| [Storage Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | `storage.buckets.*` 權限可讓服務帳戶在管道特徵轉換引擎步驟中驗證 Cloud Storage 值區。 此角色包含 [Storage Object Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) 角色授予的所有權限。 |

<br />

### Dataflow 工作站的服務帳戶


請在管道專案中，將下列角色授予 Dataflow 工作站的服務帳戶：

| 角色 | 權限 |
|---|---|
| [Storage Object Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 此角色可讓服務帳戶存取 Cloud Storage 值區。 即使您的資料來源不是 Cloud Storage 檔案，服務帳戶仍需要這些權限。 |
| [BigQuery Job User](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.jobUser) | `bigquery.jobs.create` 可讓服務帳戶執行管道的特徵轉換引擎步驟。 即使您的資料來源不是 BigQuery 資料集，服務帳戶仍需要此權限。 |
| [Dataflow Worker](https://docs.cloud.google.com/dataflow/docs/concepts/access-control.md.txt#dataflow.worker) | 服務帳戶需要此角色授予的所有權限。 |

此外，請根據您的資料來源類型，將下列角色授予 Dataflow 工作站服務帳戶：

| 資料來源 | 角色 | 授予角色的位置 |
|---|---|---|
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables) | [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | 執行管道的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 資料表所屬的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables)的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | 執行管道的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables)的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 檢視表所屬的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables)的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 資料表所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) （來源為 Cloud Storage 檔案） | [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | 執行管道的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) （來源為 Cloud Storage 檔案） | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 外部資料表所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) （來源為 Cloud Storage 檔案） | [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 來源檔案所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)（來源為 Cloud Storage 檔案）的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | 執行管道的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)（來源為 Cloud Storage 檔案）的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 檢視表所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)（來源為 Cloud Storage 檔案）的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 外部資料表所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)（來源為 Cloud Storage 檔案）的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 來源檔案所屬的專案 |
| Cloud Storage 檔案 | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 執行管道的專案 |

下表說明這些角色：

| 角色 | 權限 |
|---|---|
| [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | `bigquery.tables.get` 提供管道特徵轉換引擎步驟中資料集的存取權。 即使您的資料來源不是 BigQuery 資料集，服務帳戶仍需要此權限。 |
| [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | 此角色可讓服務帳戶在管道特徵轉換引擎步驟期間查詢資料表並建立暫存資料表。 此角色包含 [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) 角色授予的所有權限。 |
| [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | `storage.objects.get` 可讓服務帳戶存取 Cloud Storage 檔案。 |

<br />

### AI Platform Service Agent


請確認管道專案中的 AI Platform Service Agent 具備下列角色：

| 角色 | 權限 |
|---|---|
| [Vertex AI Service Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#service-agents) | 此角色會授予服務代理程式權限。 這些權限包括 `storage.object.get` 權限，以及 Artifact Registry 存放區中容器映像檔的存取權。 |

<br />

## ARIMA+ 的服務帳戶

此工作流程使用下列服務帳戶：

| 服務帳戶 | 說明 | 預設主體 | 預設名稱 | 可覆寫 |
|---|---|---|---|---|
| [Gemini Enterprise Agent Platform Pipelines 的服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/service-accounts.md.txt#arima-pipelines) | 執行管道的服務帳戶 | `PROJECT_NUMBER-compute@developer.gserviceaccount.com` | `Compute Engine default service account` | 是 |
| [AI Platform Service Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/service-accounts.md.txt#arima-aip) | 執行訓練容器的服務帳戶。 | `service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com` | `AI Platform Service Agent` | 否 |

您可以將 Gemini Enterprise Agent Platform Pipelines 服務帳戶變更為您選擇的帳戶。 詳情請參閱[使用 ARIMA+ 進行預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-arima/overview.md.txt)。

### Gemini Enterprise Agent Platform Pipelines 的服務帳戶


請在管道專案中，將下列角色授予 Gemini Enterprise Agent Platform Pipelines 的服務帳戶：

| 角色 | 權限 |
|---|---|
| [Agent Platform User](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#predefined-roles) | `aiplatform.metadataStores.get` 可讓服務帳戶建立管道工作。 `aiplatform.models.upload` 可讓服務帳戶上傳模型。 |
| [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | `bigquery.tables.create` 可讓服務帳戶在啟動 Dataflow 工作前，為特徵轉換引擎建立暫存資料表。 即使您的資料來源不是 BigQuery 資料集，服務帳戶仍需要此權限。 此角色包含 [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) 角色授予的所有權限。 |
| [BigQuery Job User](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.jobUser) | `bigquery.jobs.create` 可讓服務帳戶在啟動 Dataflow 工作前，為特徵轉換引擎執行 BigQuery 工作。 即使您的資料來源不是 BigQuery 資料集，服務帳戶仍需要此權限。 |
| [Service Account User](https://docs.cloud.google.com/iam/docs/roles-permissions/iam.md.txt#iam.serviceAccountUser) | `iam.serviceAccounts.actAs` 可讓 Agent Platform Pipelines 服務帳戶在評估期間擔任 Dataflow 工作站服務帳戶。 |
| [Dataflow Developer](https://docs.cloud.google.com/dataflow/docs/concepts/access-control.md.txt#dataflow.developer) | 此角色提供執行 Dataflow 工作所需的資源存取權。 |

此外，請根據您的資料來源類型，將下列角色授予 Gemini Enterprise Agent Platform Pipelines 服務帳戶：

| 資料來源 | 角色 | 授予角色的位置 |
|---|---|---|
| Cloud Storage 檔案 | [Storage Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 檔案所屬的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables) | [Storage Object Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 執行管道的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 資料表所屬的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables)的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [Storage Object Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 執行管道的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables)的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 檢視表所屬的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables)的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 資料表所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) （來源為 Cloud Storage 檔案） | [Storage Object Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 執行管道的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) （來源為 Cloud Storage 檔案） | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 外部資料表所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) （來源為 Cloud Storage 檔案） | [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 來源檔案所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)（來源為 Cloud Storage 檔案）的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [Storage Object Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 執行管道的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)（來源為 Cloud Storage 檔案）的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 檢視表所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)（來源為 Cloud Storage 檔案）的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 外部資料表所屬的專案 |
| [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)（來源為 Cloud Storage 檔案）的[BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 來源檔案所屬的專案 |

下表說明這些角色：

|---|---|
| [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | `bigquery.tables.get` 為服務帳戶提供資料集的存取權。 服務帳戶在管道特徵轉換引擎步驟中啟動 Dataflow 工作前，需要此存取權。 |
| [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | `storage.objects.get` 可讓服務帳戶存取來源 Cloud Storage 檔案。 |
| [Storage Object Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | `storage.objects.get` 與 `storage.objects.create` 權限可讓服務帳戶存取管道工作根目錄的值區。 即使您的資料來源不是 Cloud Storage 檔案，服務帳戶在管道專案中仍需要這些權限。 此角色包含 [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) 角色授予的所有權限。 |
| [Storage Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | `storage.buckets.*` 權限可讓服務帳戶在管道特徵轉換引擎步驟中驗證 Cloud Storage 值區。 此角色包含 [Storage Object Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) 角色授予的所有權限。 |

<br />

### AI Platform Service Agent


請確認管道專案中的 AI Platform Service Agent 具備下列角色：

| 角色 | 權限 |
|---|---|
| [Vertex AI Service Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#service-agents) | 此角色會授予服務代理程式權限。 這些權限包括 `storage.object.get` 權限，以及 Artifact Registry 存放區中容器映像檔的存取權。 |

<br />