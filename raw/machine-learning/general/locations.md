Support for Gemini Enterprise Agent Platform machine learning features varies by region.
This page lists the availability of specific features across different
[regions](https://cloud.google.com/about/locations). Google stores and
processes your data only in the region that you specify for all features
of Agent Platform except for any feature in
[experimental or preview launch status](https://cloud.google.com/products#product-launch-stages).

To see where Google and partner models and generative AI features are
supported, see
[Deployments and endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt).

To see supported locations for agents, see
[Supported locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt).

## Choosing your location

You can choose any supported location when you [create a dataset](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/overview.md.txt),
[train a custom-trained model](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview.md.txt) that doesn't use a managed
dataset, or when you [import an existing model](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model.md.txt). You should
typically use the region closest to your physical location or the physical
location of your intended users, but check that the Agent Platform
feature you want to use is [supported in your region](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability).
Agent Platform doesn't support a global location.

For operations other than creating a dataset or importing a model, you must use
the location of the resources you are operating on. For example, when you create
a training pipeline that uses a managed dataset, you must use the region
where the dataset is located.

### Specifying the location using Google Cloud console

When you use Google Cloud console, you specify the location by using the
location drop-down menu:

![locations drop-down menu](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/general/images/location-dropdown.png)

### Specifying the location using the Agent Platform API

You specify the location for a Agent Platform API request by using the
appropriate locational endpoint.

For example, to make a request in the `europe-west4` region, use
the following endpoint:

```
https://europe-west4-aiplatform.googleapis.com
```

To make a request in the `us-central1` region, use the following
endpoint:

```
https://us-central1-aiplatform.googleapis.com
```

When you specify a resource, you use the name of the resource's region as the
location. For example, a dataset in the `us-central1` region would be specified
using the following path:

`projects/PROJECT/locations/us-central1/datasets/DATASET_ID`

See the
[list of supported service endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest.md.txt#service-endpoint).

## Available locations for machine learning services

Agent Platform machine learning services are available in the
following regions:

### United States

- Columbus, Ohio (`us-east5`)
- Dallas, Texas (`us-south1`)
- Iowa (`us-central1`)
- Las Vegas, Nevada (`us-west4`)
- Los Angeles, California (`us-west2`)
- Moncks Corner, South Carolina (`us-east1`)
- Northern Virginia (`us-east4`)
- Oregon (`us-west1`)
- Salt Lake City, Utah (`us-west3`)

### Canada

- Montréal (`northamerica-northeast1`)
- Toronto (`northamerica-northeast2`)

### South America

- Santiago, Chile (`southamerica-west1`)
- São Paulo, Brazil (`southamerica-east1`)

### Africa

- Johannesburg, South Africa (`africa-south1`)

### Europe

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

### Asia Pacific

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

### Middle East

- Dammam, Saudi Arabia (`me-central2`)
- Doha, Qatar (`me-central1`)
- Tel Aviv (`me-west1`)

Google Cloud also provides
[additional regions](https://cloud.google.com/about/locations) for products
other than Agent Platform.

### Feature availability

Some Agent Platform features aren't available in all regions.
The following table lists the features that are available in each region.
Locations for some Agent Platform components are listed
separately. See the following:

- [Colab Enterprise
  locations](https://docs.cloud.google.com/colab/docs/locations)
- [Agent Platform Workbench
  locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations#workbench-locations)

The following sortable table lets you select different options to see where
Agent Platform features are available.
For example, to see a list of regions
where Feature Store on Gemini Enterprise Agent Platform is available in Europe,
you can select **Europe** from the **Select a location**
drop-down menu, and **Agent Platform Feature Store**
from the **Select a feature** drop-down menu.
Africa Asia Pacific Europe Middle East North America South America Agent Platform Feature StoreAgent Platform ML MetadataAgent Platform PipelinesAgent Platform VizierAgent RuntimeAutoML for image dataAutoML for tabular dataAutoML ForecastingCustom model batch inferenceCustom model online inferenceCustom model trainingGemini Enterprise Agent Platform ExperimentsModel MonitoringModel RegistryNeural Architecture Search on Agent PlatformRay on Agent PlatformVector SearchVertex AI TensorBoardVertex Explainable AI <button class="clear-all">Clear all</button>

| Region | Location | Features |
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

1. The service is available through the Agent Platform API but not in the Google Cloud console.

### Agent Platform Workbench locations

Agent Platform Workbench instances are available in
the following zones.
Asia Pacific Europe Middle East North America South America <button class="clear-all">Clear all</button>

| Region | Location | Zones |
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

1. This region doesn't support [running or
   scheduling notebooks by using the Agent Platform Workbench executor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/schedule-notebook-run-quickstart).
2. This region doesn't support the ability to schedule a notebook run, but all other abilities of the Agent Platform Workbench executor are supported.

## Region considerations

The following sections describe regional requirements and considerations for
accelerators, machine types, and storage resources in Agent Platform.

### Using accelerators

Accelerators are available on a region basis. The following table lists all
the available accelerators for each region.

You can search either by location or GPU model, or a combination of
both.

As a best practice, consider using only GPU accelerator types that are available
in multiple zones. That way, if a zonal outage occurs, the accelerator's
workload will try to fail over, capacity permitting.

> [!CAUTION]
> **Caution:** NVIDIA P100 GPUs reach end of support on September 15, 2026. For more information, see [NVIDIA P100 end of support](https://docs.cloud.google.com/compute/docs/eol/p100-eos.md.txt).

Asia Pacific Europe North America South America A100 40GB A100 80GB B200 GB200 RTX PRO 6000 H100 H100 Mega H200 L4 P4 P100 T4 TPU v2 TPU v2 Pod TPU v3 TPU v3 Pod TPU v5e TPU v6e TPU7x V100 <button class="clear-all">Clear all</button>

| Region | Location | Accelerators |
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

1. The specified accelerator isn't available for [training](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt).
2. The specified accelerator isn't available for [serving batch or online inferences](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt).
3. The specified accelerator is available on an allowlist-only basis for [serving batch or online inferences](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt).

If your job uses multiple types of GPUs, they must all be available in a single
zone in your region. For example, you can't run a job in
`australia-southeast1` using NVIDIA Tesla P4 GPUs, NVIDIA Tesla T4 GPUs,
and NVIDIA Tesla P100 GPUs. While all of these GPUs are available for
jobs in `australia-southeast1`, no single zone in that region provides all
three types of GPU. To learn more about the zone
availability of GPUs, see
[GPU locations](https://docs.cloud.google.com/compute/docs/regions-zones/gpu-regions-zones.md.txt).

### Machine type requirements

In the `me-west1` region, N1 series machine types are supported for online and
custom prediction only when combined with an NVIDIA Tesla T4 GPU accelerator.
Deploying a CPU-only N1 machine type in `me-west1` isn't supported.

### BigQuery location requirements

When you use a BigQuery table as a source for a managed tabular
dataset or tabular inference data, it must conform to the following location
requirements:

### Americas

- BigQuery tables can be either multi-regional (for example,
  `US`) or regional (for example, `us-central1`).

- BigQuery views must be regional (for example, `us-central1`).

- If the table or view is not in the same project that the
  Agent Platform job is running in, make sure that
  Agent Platform has [the correct roles](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#bq-roles).

### Europe

- BigQuery tables and views must be regional (for example,
  `europe-west4`).

- Location: The region that your Agent Platform job runs in (for
  example, `europe-west4`).

- If the table or view is not in the same project that the
  Agent Platform job is running in, make sure that
  Agent Platform has [the correct roles](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#bq-roles).

### Cloud Storage bucket requirements

Some Agent Platform tasks, such as importing data, use a
[Cloud Storage bucket](https://docs.cloud.google.com/storage/docs/creating-buckets.md.txt).

- For best performance, we recommend that you use the following settings when
  creating a Cloud Storage bucket to use with Agent Platform:

  - Location type: [`Region`](https://docs.cloud.google.com/storage/docs/locations.md.txt).
  - Location: The region where you are using Agent Platform; for example, `us-central1`, `europe-west4`, or `asia-east1`.
  - Storage class: [`Standard`](https://docs.cloud.google.com/storage/docs/storage-classes.md.txt).

  For Agent Platform training jobs, buckets must be regional.
- If the bucket is not in the same project that the Agent Platform job
  is running in, make sure Agent Platform has
  [the correct roles](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#storage-roles).

## Restricting resource locations

Organization policy administrators can restrict the regions available where you
can use Agent Platform by [creating a resource locations
constraint](https://docs.cloud.google.com/resource-manager/docs/organization-policy/defining-locations). Read
about [how a resource locations constraint applies to
Agent Platform](https://docs.cloud.google.com/resource-manager/docs/organization-policy/defining-locations-supported-services#ai-platform-unified)

## What's next

- Learn about [Google Cloud regions](https://docs.cloud.google.com/docs/geography-and-regions.md.txt).
- Learn about [Deployments and endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt) for Google and partner models and generative AI features.
- Learn about [Supported locations for agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt).