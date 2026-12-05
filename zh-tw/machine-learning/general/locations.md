---
title: "位置"
original_title: "Locations"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations"
lastmod: "2026-12-04T00:47:36+00:00"
---

Gemini Enterprise Agent Platform 機器學習功能的支援情況因區域而異。本頁列出特定功能在不同[區域](https://cloud.google.com/about/locations)中的可用性。對於 Agent Platform 的所有功能，Google 僅會在您指定的區域中儲存及處理您的資料，任何處於[實驗或預覽發布狀態](https://cloud.google.com/products#product-launch-stages)的功能除外。

如要查看 Google 與合作夥伴模型及生成式 AI 功能的支援位置，請參閱[部署與端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。

如要查看代理程式支援的位置，請參閱[支援的位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)。

## 選擇您的位置

當您[建立資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/overview.md.txt)、[訓練不使用代管資料集的自訂訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview.md.txt)，或[匯入現有模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model.md.txt)時，可以選擇任何支援的位置。一般而言，您應使用距離您實際位置或目標使用者實際位置最近的區域，但請確認您想使用的 Agent Platform 功能[在您的區域中受到支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability)。Agent Platform 不支援全域位置。

對於建立資料集或匯入模型以外的作業，您必須使用所操作資源的位置。例如，當您建立使用代管資料集的訓練管線時，必須使用資料集所在的區域。

### 使用 Google Cloud 主控台指定位置

使用 Google Cloud 主控台時，您可以透過位置下拉式選單指定位置：

![位置下拉式選單](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/general/images/location-dropdown.png)

### 使用 Agent Platform API 指定位置

您可以透過使用適當的區域端點，為 Agent Platform API 請求指定位置。

例如，如要在 `europe-west4` 區域中發出請求，請使用下列端點：

```
https://europe-west4-aiplatform.googleapis.com
```

如要在 `us-central1` 區域中發出請求，請使用下列端點：

```
https://us-central1-aiplatform.googleapis.com
```

指定資源時，您要以資源所在區域的名稱作為位置。例如，位於 `us-central1` 區域的資料集會使用下列路徑指定：

`projects/PROJECT/locations/us-central1/datasets/DATASET_ID`

請參閱[支援的服務端點清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest.md.txt#service-endpoint)。

## 機器學習服務的可用位置

Agent Platform 機器學習服務可在下列區域中使用：

### 美國

- Columbus, Ohio (`us-east5`)
- Dallas, Texas (`us-south1`)
- Iowa (`us-central1`)
- Las Vegas, Nevada (`us-west4`)
- Los Angeles, California (`us-west2`)
- Moncks Corner, South Carolina (`us-east1`)
- Northern Virginia (`us-east4`)
- Oregon (`us-west1`)
- Salt Lake City, Utah (`us-west3`)

### 加拿大

- Montréal (`northamerica-northeast1`)
- Toronto (`northamerica-northeast2`)

### 南美洲

- Santiago, Chile (`southamerica-west1`)
- São Paulo, Brazil (`southamerica-east1`)

### 非洲

- Johannesburg, South Africa (`africa-south1`)

### 歐洲

- Belgium (`europe-west1`)
- Finland (`europe-north1`)
- Frankfurt, Germany (`europe-west3`)
- London, United Kingdom (`europe-west2`)
- Madrid, Spain (`europe-southwest1`)
- Milan, Italy (`europe-west8`)
- Netherlands (`europe-west4`)
- Paris, France (`europe-west9`)
- Turin, Italy (`europe-west12`)
- Warsaw, Poland (`europe-central2`)
- Zürich, Switzerland (`europe-west6`)

### 亞太地區

- Hong Kong, China (`asia-east2`)
- Jakarta, Indonesia (`asia-southeast2`)
- Melbourne, Australia (`australia-southeast2`)
- Mumbai, India (`asia-south1`)
- Delhi, India (`asia-south2`)
- Osaka, Japan (`asia-northeast2`)
- Seoul, Korea (`asia-northeast3`)
- Singapore (`asia-southeast1`)
- Sydney, Australia (`australia-southeast1`)
- Taiwan (`asia-east1`)
- Tokyo, Japan (`asia-northeast1`)

### 中東

- Dammam, Saudi Arabia (`me-central2`)
- Doha, Qatar (`me-central1`)
- Tel Aviv (`me-west1`)

Google Cloud 也為 Agent Platform 以外的產品提供[其他區域](https://cloud.google.com/about/locations)。

### 功能可用性

部分 Agent Platform 功能並非在所有區域都可使用。下表列出每個區域可使用的功能。部分 Agent Platform 元件的位置會另行列出，請參閱下列內容：

- [Colab Enterprise 位置](https://docs.cloud.google.com/colab/docs/locations)
- [Agent Platform Workbench 位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations#workbench-locations)

下方的可排序表格可讓您選取不同選項，查看 Agent Platform 功能的可用位置。例如，如要查看 Feature Store on Gemini Enterprise Agent Platform 在歐洲可用的區域清單，您可以從 **Select a location** 下拉式選單中選取 **Europe**，並從 **Select a feature** 下拉式選單中選取 **Agent Platform Feature Store**。
Africa Asia Pacific Europe Middle East North America South America Agent Platform Feature StoreAgent Platform ML MetadataAgent Platform PipelinesAgent Platform VizierAgent RuntimeAutoML for image dataAutoML for tabular dataAutoML ForecastingCustom model batch inferenceCustom model online inferenceCustom model trainingGemini Enterprise Agent Platform ExperimentsModel MonitoringModel RegistryNeural Architecture Search on Agent PlatformRay on Agent PlatformVector SearchVertex AI TensorBoardVertex Explainable AI <button class="clear-all">Clear all</button>

| 區域 | 位置 | 功能 |
|---|---|---|
| `asia-east1` | Changhua County, Taiwan, Asia Pacific | - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - Agent Runtime - AutoML for tabular data - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Monitoring - Model Registry - Neural Architecture Search on Agent Platform - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `africa-south1` | Johannesburg, South Africa, Africa | - Agent Platform Feature Store - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - Custom model batch inference - Custom model online inference - Custom model training - Model Registry - Ray on Agent Platform - Vertex AI TensorBoard - Vertex Explainable AI |
| `asia-east2` | Hong Kong, Asia Pacific | - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - AutoML for tabular data - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Monitoring - Model Registry - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `asia-northeast1` | Tokyo, Japan, Asia Pacific | - Agent Platform Feature Store - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - Agent Runtime - AutoML for tabular data - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Monitoring - Model Registry - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `asia-northeast2` | Osaka, Japan, Asia Pacific | - Agent Platform Feature Store^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#locations-footnote)^ - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - AutoML for tabular data - AutoML Forecasting - Custom model batch inference - Custom model online inference - Custom model training - Model Registry - Vector Search - Vertex AI TensorBoard |
| `asia-northeast3` | Seoul, South Korea, Asia Pacific | - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - AutoML for tabular data - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Monitoring - Model Registry - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `asia-south1` | Mumbai, India, Asia Pacific | - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - Agent Runtime - AutoML for tabular data - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Monitoring - Model Registry - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `asia-southeast1` | Jurong West, Singapore, Asia Pacific | - Agent Platform Feature Store - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - Agent Runtime - AutoML for tabular data - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Monitoring - Model Registry - Neural Architecture Search on Agent Platform - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `asia-southeast2` | Jakarta, Indonesia, Asia Pacific | - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - AutoML for tabular data - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Monitoring - Model Registry - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `australia-southeast1` | Sydney, Australia, Asia Pacific | - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - AutoML for tabular data - AutoML Forecasting - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Monitoring - Model Registry - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `australia-southeast2` | Melbourne, Australia, Asia Pacific | - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - Agent Runtime - AutoML for tabular data - AutoML Forecasting - Custom model batch inference - Custom model online inference - Custom model training - Model Registry - Vector Search - Vertex AI TensorBoard |
| `europe-central2` ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg)[Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | Warsaw, Poland, Europe | - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - AutoML for tabular data - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Monitoring - Model Registry - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `europe-north1` ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg)[Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | Hamina, Finland, Europe | - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - AutoML for tabular data - AutoML Forecasting - Custom model batch inference - Custom model online inference - Custom model training - Model Registry - Vector Search - Vertex AI TensorBoard |
| `europe-southwest1` ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg)[Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | Madrid, Spain, Europe | - Agent Platform Feature Store - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - Agent Runtime - AutoML for tabular data - AutoML Forecasting - Custom model batch inference - Custom model online inference - Custom model training - Model Registry - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `europe-west1` ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg)[Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | St. Ghislain, Belgium, Europe | - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - Agent Runtime - AutoML for tabular data - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Monitoring - Model Registry - Neural Architecture Search on Agent Platform - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `europe-west2` ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg)[Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | London, England, Europe | - Agent Platform Feature Store - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - Agent Runtime - AutoML for tabular data - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Monitoring - Model Registry - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `europe-west3` | Frankfurt, Germany, Europe | - Agent Platform Feature Store - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - Agent Runtime - AutoML for tabular data - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Monitoring - Model Registry - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `europe-west4` ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg)[Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | Eemshaven, Netherlands, Europe | - Agent Platform Feature Store - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - Agent Runtime - AutoML for image data - AutoML for tabular data - AutoML Forecasting - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Monitoring - Model Registry - Neural Architecture Search on Agent Platform - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `europe-west6` ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg)[Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | Zürich, Switzerland, Europe | - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - AutoML for tabular data - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Monitoring - Model Registry - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `europe-west8` ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg)[Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | Milan, Italy, Europe | - Agent Platform Feature Store^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#locations-footnote)^ - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - AutoML for tabular data - AutoML Forecasting - Custom model batch inference - Custom model online inference - Custom model training - Model Registry - Vector Search - Vertex AI TensorBoard |
| `europe-west9` ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg)[Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | Paris, France, Europe | - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - AutoML for tabular data - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Monitoring - Model Registry - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `europe-west12` ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg)[Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | Turin, Italy, Europe | - Agent Platform Feature Store - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - AutoML for tabular data - AutoML Forecasting - Custom model batch inference - Custom model online inference - Custom model training - Model Registry - Ray on Agent Platform - Vertex AI TensorBoard - Vertex Explainable AI |
| `me-central1` | Doha, Qatar, Middle East | - Agent Platform Feature Store - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - Custom model batch inference - Custom model online inference - Custom model training - Model Registry - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `me-central2` | Dammam, Saudi Arabia, Middle East | - Agent Platform Feature Store - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - Custom model batch inference - Custom model online inference - Custom model training - Model Registry - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `me-west1` | Tel Aviv, Israel, Middle East | - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - AutoML for tabular data - AutoML Forecasting - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Registry - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `northamerica-northeast1` ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg)[Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | Montréal, Québec, North America | - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - AutoML for tabular data - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Monitoring - Model Registry - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `northamerica-northeast2` ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg)[Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | Toronto, Ontario, North America | - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - AutoML for tabular data - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Monitoring - Model Registry - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `southamerica-east1` ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg)[Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | Osasco, São Paulo, Brazil, South America | - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - AutoML for tabular data - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Monitoring - Model Registry - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `southamerica-west1` ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg)[Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | Santiago, Chile, South America | - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - AutoML for tabular data - AutoML Forecasting - Custom model batch inference - Custom model online inference - Custom model training - Model Registry - Vector Search - Vertex AI TensorBoard |
| `us-central1` ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg)[Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | Council Bluffs, Iowa, North America | - Agent Platform Feature Store - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - Agent Runtime - AutoML for image data - AutoML for tabular data - AutoML Forecasting - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Monitoring - Model Registry - Neural Architecture Search on Agent Platform - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `us-east1` | Moncks Corner, South Carolina, North America | - Agent Platform Feature Store - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - AutoML for tabular data - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Monitoring - Model Registry - Neural Architecture Search on Agent Platform - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `us-east4` | Ashburn, Virginia, North America | - Agent Platform Feature Store - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - Agent Runtime - AutoML for tabular data - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Monitoring - Model Registry - Neural Architecture Search on Agent Platform - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `us-east5` | Columbus, Ohio, North America | - Agent Platform Feature Store - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - Custom model batch inference - Custom model online inference - Custom model training - Model Registry - Ray on Agent Platform - Vertex AI TensorBoard - Vertex Explainable AI |
| `us-south1` ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg)[Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | Dallas, Texas, North America | - Agent Platform Feature Store - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - AutoML for tabular data - AutoML Forecasting - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Registry - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `us-west1` ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg)[Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | The Dalles, Oregon, North America | - Agent Platform Feature Store - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - Agent Runtime - AutoML for tabular data - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Monitoring - Model Registry - Neural Architecture Search on Agent Platform - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `us-west2` | Los Angeles, California, North America | - Agent Platform Feature Store - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - AutoML for tabular data - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Monitoring - Model Registry - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `us-west3` | Salt Lake City, Utah, North America | - Agent Platform Feature Store - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - AutoML for tabular data - AutoML Forecasting - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Monitoring - Model Registry - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |
| `us-west4` | Las Vegas, Nevada, North America | - Agent Platform ML Metadata - Agent Platform Pipelines - Agent Platform Vizier - AutoML for tabular data - Custom model batch inference - Custom model online inference - Custom model training - Gemini Enterprise Agent Platform Experiments - Model Monitoring - Model Registry - Ray on Agent Platform - Vector Search - Vertex AI TensorBoard - Vertex Explainable AI |

1. 該服務可透過 Agent Platform API 使用，但無法在 Google Cloud 主控台中使用。

### Agent Platform Workbench 位置

Agent Platform Workbench 執行個體可在下列可用區中使用。
Asia Pacific Europe Middle East North America South America <button class="clear-all">Clear all</button>

| 區域 | 位置 | 可用區 |
|---|---|---|
| `asia-east1`^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#instances-footnote-1)^ | Changhua County, Taiwan, Asia Pacific | `asia-east1-a` `asia-east1-b` `asia-east1-c` |
| `asia-east2` | Hong Kong, Asia Pacific | `asia-east2-a` `asia-east2-b` `asia-east2-c` |
| `asia-northeast1` | Tokyo, Japan, Asia Pacific | `asia-northeast1-a` `asia-northeast1-b` `asia-northeast1-c` |
| `asia-northeast3` | Seoul, South Korea, Asia Pacific | `asia-northeast3-a` `asia-northeast3-b` `asia-northeast3-c` |
| `asia-south1` | Mumbai, India, Asia Pacific | `asia-south1-a` `asia-south1-b` `asia-south1-c` |
| `asia-south2` | Delhi, India, Asia Pacific | `asia-south2-a` `asia-south2-b` `asia-south2-c` |
| `asia-southeast1` | Jurong West, Singapore, Asia Pacific | `asia-southeast1-a` `asia-southeast1-b` `asia-southeast1-c` |
| `asia-southeast2`^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#instances-footnote-1)^ | Jakarta, Indonesia, Asia Pacific | `asia-southeast2-a` `asia-southeast2-b` `asia-southeast2-c` |
| `australia-southeast1` | Sydney, Australia, Asia Pacific | `australia-southeast1-a` `australia-southeast1-b` `australia-southeast1-c` |
| `europe-central2`^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#instances-footnote-1)^ ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg) [Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | Warsaw, Poland, Europe | `europe-central2-a` `europe-central2-b` `europe-central2-c` |
| `europe-west1` ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg) [Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | St. Ghislain, Belgium, Europe | `europe-west1-b` `europe-west1-c` `europe-west1-d` |
| `europe-west2`^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#instances-footnote-1)^ ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg) [Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | London, England, Europe | `europe-west2-a` `europe-west2-b` `europe-west2-c` |
| `europe-west3`^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#instances-footnote-1)^ | Frankfurt, Germany, Europe | `europe-west3-a` `europe-west3-b` `europe-west3-c` |
| `europe-west4`^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#instances-footnote-2)^ ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg) [Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | Eemshaven, Netherlands, Europe | `europe-west4-a` `europe-west4-b` `europe-west4-c` |
| `europe-west6`^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#instances-footnote-1)^ ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg) [Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | Zürich, Switzerland, Europe | `europe-west6-a` `europe-west6-b` `europe-west6-c` |
| `europe-west12`^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#instances-footnote-1)^ | Turin, Italy, Europe | `europe-west12-a` `europe-west12-b` `europe-west12-c` |
| `me-central1`^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#instances-footnote-1)^ | Doha, Qatar, Middle East | `me-central1-a` `me-central1-b` `me-central1-c` |
| `me-central2`^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#instances-footnote-1)^ | Dammam, Saudi Arabia, Middle East | `me-central2-a` `me-central2-b` `me-central2-c` |
| `me-west1`^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#instances-footnote-1)^ | Tel Aviv, Israel, Middle East | `me-west1-a` `me-west1-b` `me-west1-c` |
| `northamerica-northeast1` ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg) [Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | Montréal, Québec, North America | `northamerica-northeast1-a` `northamerica-northeast1-b` `northamerica-northeast1-c` |
| `northamerica-northeast2`^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#instances-footnote-1)^ ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg) [Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | Toronto, Ontario, North America | `northamerica-northeast2-a` `northamerica-northeast2-b` `northamerica-northeast2-c` |
| `southamerica-east1` ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg) [Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | Osasco, São Paulo, Brazil, South America | `southamerica-east1-a` `southamerica-east1-b` `southamerica-east1-c` |
| `us-central1` ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg) [Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | Council Bluffs, Iowa, North America | `us-central1-a` `us-central1-b` `us-central1-c` |
| `us-east1`^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#instances-footnote-1)^ | Moncks Corner, South Carolina, North America | `us-east1-b` `us-east1-c` `us-east1-d` |
| `us-east4`^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#instances-footnote-1)^ | Ashburn, Virginia, North America | `us-east4-a` `us-east4-b` `us-east4-c` |
| `us-east5`^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#instances-footnote-1)^ | Columbus, Ohio, North America | `us-east5-a` `us-east5-b` `us-east5-c` |
| `us-south1`^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#instances-footnote-1)^ ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg) [Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | Dallas, Texas, North America | `us-south1-a` `us-south1-b` `us-south1-c` |
| `us-west1` ![leaf icon](https://cloud.google.com/sustainability/region-carbon/gleaf.svg) [Low CO~2~](https://cloud.google.com/sustainability/region-carbon#region-picker) | The Dalles, Oregon, North America | `us-west1-a` `us-west1-b` `us-west1-c` |
| `us-west2`^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#instances-footnote-1)^ | Los Angeles, California, North America | `us-west2-a` `us-west2-b` `us-west2-c` |
| `us-west3`^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#instances-footnote-1)^ | Salt Lake City, Utah, North America | `us-west3-a` `us-west3-b` `us-west3-c` |
| `us-west4` | Las Vegas, Nevada, North America | `us-west4-a` `us-west4-b` `us-west4-c` |

1. 此區域不支援[使用 Agent Platform Workbench 執行器執行或排程筆記本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/schedule-notebook-run-quickstart)。

2. 此區域不支援排程筆記本執行的功能，但 Agent Platform Workbench 執行器的所有其他功能皆受到支援。

## 區域注意事項

下列各節說明 Agent Platform 中加速器、機器類型與儲存資源的區域需求與注意事項。

### 使用加速器

加速器以區域為單位提供。下表列出每個區域的所有可用加速器。

您可以依位置或 GPU 型號搜尋，或兩者組合搜尋。

最佳做法是，只使用在多個可用區中皆可用的 GPU 加速器類型。如此一來，如果發生可用區中斷，在容量允許的情況下，加速器的工作負載會嘗試容錯移轉。

> [!CAUTION]
> **注意：** NVIDIA P100 GPU 將於 2026 年 9 月 15 日終止支援。詳情請參閱 [NVIDIA P100 終止支援](https://docs.cloud.google.com/compute/docs/eol/p100-eos.md.txt)。

Asia Pacific Europe North America South America A100 40GB A100 80GB B200 GB200 RTX PRO 6000 H100 H100 Mega H200 L4 P4 P100 T4 TPU v2 TPU v2 Pod TPU v3 TPU v3 Pod TPU v5e TPU v6e TPU7x V100 <button class="clear-all">Clear all</button>

| 區域 | 位置 | 加速器 |
|---|---|---|
| `asia-east1` | Changhua County, Taiwan, Asia Pacific | L4^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-1)^, P100, T4, TPU v2^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^, V100, H100 Mega^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^ |
| `asia-east2` | Hong Kong, Asia Pacific | T4 |
| `asia-northeast1` | Tokyo, Japan, Asia Pacific | A100 40GB^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-1)^, H100, H100 Mega, B200^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^, L4^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-1)^, T4, TPU v6e |
| `asia-northeast3` | Seoul, South Korea, Asia Pacific | A100 40GB, H100, L4, T4 |
| `asia-south1` | Mumbai, India, Asia Pacific | H100, L4, T4, H200 |
| `asia-south2` | Delhi, India, Asia Pacific | H200, RTX PRO 6000 |
| `asia-southeast1` | Jurong West, Singapore, Asia Pacific | A100 40GB, A100 80GB, B200, H100, H100 Mega, L4, P4, T4, RTX PRO 6000 |
| `asia-southeast2` | Jakarta, Indonesia, Asia Pacific | T4 |
| `australia-southeast1` | Sydney, Australia, Asia Pacific | H100 Mega, P4, T4 |
| `europe-central2` | Warsaw, Poland, Europe | T4^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-1)^ |
| `europe-north1` | Hamina, Finland, Europe | H100 Mega^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^ |
| `europe-west1` | St. Ghislain, Belgium, Europe | H100^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-1)^, H100 Mega, H200, L4^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-1)^, P100, T4 |
| `europe-west2` | London, England, Europe | H100^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-1)^, L4, T4 |
| `europe-west3` | Frankfurt, Germany, Europe | H100, H100 Mega^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^, L4^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-1)^, T4 |
| `europe-west4` | Eemshaven, Netherlands, Europe | A100 40GB, A100 80GB, H100, H100 Mega, H200, B200^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^, L4, P4, T4, V100, P100^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^, RTX PRO 6000, TPU v2^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^, TPU v2 Pod^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^, TPU v3^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^, TPU v3 Pod^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^, TPU v5e^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-1)^, TPU v6e |
| `europe-west6` | Zurich, Switzerland, Europe | L4^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-1)^ |
| `me-central2` | Dammam, Saudi Arabia, Middle East | L4 |
| `me-west1` | Tel Aviv, Israel, Middle East | A100 40GB, A100 80GB^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-1)^, T4^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-1)^ |
| `northamerica-northeast1` | Montréal, Québec, North America | P4, T4 |
| `northamerica-northeast2` | Toronto, Ontario, North America | H100, L4 |
| `southamerica-east1` | Osasco, São Paulo, Brazil, South America | T4 |
| `southamerica-west1` | Osasco, São Paulo, Brazil, South America | T4^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-1)^,TPU v6e^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^ |
| `us-central1` | Council Bluffs, Iowa, North America | A100 40GB, A100 80GB, B200, H100, H100 Mega, GB200, H200, L4, P4, P100, T4, RTX PRO 6000, TPU v2^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^, TPU v2 Pod^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^, TPU v3^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^, TPU v5e^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^, TPU v6e, TPU7x, V100 |
| `us-east1` | Moncks Corner, South Carolina, North America | A100 40GB^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^, B200^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^, L4, P100, T4, RTX PRO 6000, TPU v5e^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^, TPU v6e^[3](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-3)^, V100 |
| `us-east4` | Ashburn, Virginia, North America | A100 80GB, H100, H100 Mega, H200, B200^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^, GB200^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^, L4, P4, T4, RTX PRO 6000 |
| `us-east5` | Columbus, Ohio, North America | A100 80GB, H100, H100 Mega, H200^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^, TPU v6e |
| `us-south1` | Dallas, Texas, North America | TPU v5e^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-1)^, TPU v6e^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^, B200^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^, H200 |
| `us-west1` | The Dalles, Oregon, North America | H100 Mega, H200, L4, P100, T4, H100, TPU v5e, V100 |
| `us-west2` | Los Angeles, California, North America | P4, T4, B200 |
| `us-west3` | Salt Lake City, Utah, North America | A100 40GB, B200^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^ |
| `us-west4` | Las Vegas, Nevada, North America | A100 40GB^[2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-2)^, H100, H100 Mega, L4^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators-footnote-1)^, T4, TPU v5e |

1. 指定的加速器無法用於[訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt)。

2. 指定的加速器無法用於[提供批次或線上推論服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt)。

3. 指定的加速器僅以許可清單方式提供，用於[提供批次或線上推論服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt)。

如果您的工作使用多種類型的 GPU，它們必須全部能在您區域中的單一可用區內使用。例如，您無法在 `australia-southeast1` 中使用 NVIDIA Tesla P4 GPU、NVIDIA Tesla T4 GPU 與 NVIDIA Tesla P100 GPU 執行工作。雖然這三種 GPU 都能在 `australia-southeast1` 的工作中使用，但該區域中沒有任何單一可用區同時提供這三種類型的 GPU。如要進一步瞭解 GPU 的可用區可用性，請參閱 [GPU 位置](https://docs.cloud.google.com/compute/docs/regions-zones/gpu-regions-zones.md.txt)。

### 機器類型需求

在 `me-west1` 區域中，N1 系列機器類型僅在搭配 NVIDIA Tesla T4 GPU 加速器時，才支援線上與自訂預測。在 `me-west1` 中部署僅使用 CPU 的 N1 機器類型不受支援。

### BigQuery 位置需求

當您將 BigQuery 表格用作代管表格式資料集或表格式推論資料的來源時，它必須符合下列位置需求：

### 美洲

- BigQuery 表格可以是多區域（例如 `US`）或區域（例如 `us-central1`）。

- BigQuery 檢視表必須是區域性（例如 `us-central1`）。

- 如果表格或檢視表與 Agent Platform 工作執行的專案不同，請確保 Agent Platform 具有[正確的角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#bq-roles)。

### Europe

- BigQuery 表格與檢視表必須是區域性（例如 `europe-west4`）。

- 位置：您的 Agent Platform 工作執行的區域（例如 `europe-west4`）。

- 如果表格或檢視表與 Agent Platform 工作執行的專案不同，請確保 Agent Platform 具有[正確的角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#bq-roles)。

### Cloud Storage 值區需求

部分 Agent Platform 工作（例如匯入資料）會使用 [Cloud Storage 值區](https://docs.cloud.google.com/storage/docs/creating-buckets.md.txt)。

- 為獲得最佳效能，建議您在建立供 Agent Platform 使用的 Cloud Storage 值區時，使用下列設定：

  - 位置類型：[`Region`](https://docs.cloud.google.com/storage/docs/locations.md.txt)。
  - 位置：您使用 Agent Platform 的區域；例如 `us-central1`、`europe-west4` 或 `asia-east1`。
  - 儲存空間級別：[`Standard`](https://docs.cloud.google.com/storage/docs/storage-classes.md.txt)。

  對於 Agent Platform 訓練工作，值區必須是區域性。
- 如果值區與 Agent Platform 工作執行的專案不同，請確保 Agent Platform 具有[正確的角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#storage-roles)。

## 限制資源位置

組織政策管理員可以透過[建立資源位置限制](https://docs.cloud.google.com/resource-manager/docs/organization-policy/defining-locations)，限制您可以使用 Agent Platform 的可用區域。請參閱[資源位置限制如何套用至 Agent Platform](https://docs.cloud.google.com/resource-manager/docs/organization-policy/defining-locations-supported-services#ai-platform-unified)

## 後續步驟

- 瞭解 [Google Cloud 區域](https://docs.cloud.google.com/docs/geography-and-regions.md.txt)。
- 瞭解 Google 與合作夥伴模型及生成式 AI 功能的[部署與端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。
- Learn about [Supported locations for agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt).