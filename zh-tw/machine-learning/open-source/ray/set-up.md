---
title: "設定"
original_title: "Set up"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/set-up"
lastmod: "2026-11-20T00:25:16+00:00"
---

> [!NOTE]
> 如要查看在叢集管理上開始使用 Ray 的範例，請在下列其中一個環境中執行「Ray on cluster management」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/ray_on_vertex_ai/ray_cluster_management.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fray_on_vertex_ai%2Fray_cluster_management.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/ray_on_vertex_ai/ray_cluster_management.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/ray_on_vertex_ai/ray_cluster_management.ipynb)

開始在 Agent Platform 上使用 Ray 之前，請依照下列步驟設定您的 Google 專案與：

1. 為您的專案設定帳單、[安裝 gcloud CLI](https://docs.cloud.google.com/sdk/docs/install)，並啟用 Agent Platform API。做法請參閱[設定專案與開發環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/cloud-environment)。

   [啟用 Agent Platform API](https://console.cloud.google.com/apis/enableflow?apiid=aiplatform.googleapis.com)
2. 必要條件：您必須知道如何使用[開放原始碼 Ray](https://docs.ray.io/en/latest/ray-overview/index.html) 開發程式。

3. 此處使用的 Ray on Agent Platform Python SDK，是包含 [Ray Client](https://docs.ray.io/en/latest/cluster/running-applications/job-submission/ray-client.html) 功能、Ray BigQuery 連接器、Gemini Enterprise Agent Platform 上的 Ray 叢集管理，以及 Gemini Enterprise Agent Platform 上的預測功能的 Agent Platform Python SDK 版本。

   - 如果您在 Google Cloud 控制台中使用 Ray on Agent Platform，[建立 Ray 叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt)後，Colab Enterprise 筆記本會引導您完成 Agent Platform Python SDK 的安裝流程。

   - 如果您在 Vertex AI Workbench 或其他互動式 Python 環境中使用 Ray on Agent Platform，請安裝 Agent Platform Python SDK：

     ```
     # The latest image in the Ray cluster includes Ray 2.47
     # The latest supported Python version is Python 3.11.
     $ pip install google-cloud-aiplatform[ray]
     ```

     安裝 SDK 後，請在匯入套件之前重新啟動核心。

     > [!NOTE]
     > **注意：** 如果您使用 Vertex AI Workbench 筆記本作為用戶端環境，並使用 [Deep Learning VM](https://docs.cloud.google.com/deep-learning-vm/docs/introduction.md.txt) 作為機器映像，Ray 與 Agent Platform Python SDK 已預先安裝在 Python、TensorFlow Enterprise

4. 選用：如果您打算從 BigQuery 讀取資料，請建立新的 BigQuery 資料集，或使用現有的資料集。做法請參閱[建立新的 BigQuery 資料集](https://docs.cloud.google.com/bigquery/docs/datasets.md.txt)。

   > [!NOTE]
   > **注意：** 如果您在 Gemini Enterprise Agent Platform 上的 Ray 叢集上執行會與 BigQuery 等 Google 服務互動的程式碼，[Gemini Enterprise Agent Platform Custom Code Service Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#service-agents) 會進行驗證。

5. （選用）為降低資料從 Agent Platform 外洩的風險，請啟用 VPC Service Controls，並在建立叢集時指定 VPC 網路。詳情請參閱 [Agent Platform 的 VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls)。

   如果您啟用 VPC Service Controls，就無法存取範圍外的資源，例如 Cloud Storage 值區中的檔案。

   > [!NOTE]
   > **注意：** Ray on Agent Platform 的最佳設定是每個專案使用一個自動模式 VPC 網路。如果您使用自訂模式 VPC 網路，或在同一個專案中使用多個 VPC 網路來建立叢集，可能會遇到問題。

6. （選用）如要使用自訂容器映像，請將其代管在 [Artifact Registry](https://docs.cloud.google.com/artifact-registry/docs/overview.md.txt) 上。自訂映像可讓您新增預先建置的容器映像未包含的 Python 相依套件。如要建置自訂映像，請參閱 [Docker 文件](https://docs.docker.com/build/building/packaging/)中的「Packing your software」。

7. （選用）如果您在 Gemini Enterprise Agent Platform 上建立 Ray 叢集時指定 VPC 網路，強烈建議您在專案中使用自動模式 VPC 網路。同一個專案中的自訂模式 VPC 網路與多個 VPC 網路不受支援，可能導致叢集建立失敗。

## 保護您的叢集

請遵循 [Ray 最佳做法與指南](https://docs.ray.io/en/latest/ray-security/index.html#best-practices)，包括在受信任的網路上執行受信任的程式碼，以保護您的 Ray 工作負載。在雲端執行個體中部署 ray.io 適用[共同責任](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/shared-responsibility.md.txt)模式。

如需瞭解 Google Cloud 最佳做法的詳情，請參閱 [GCP-2024-020 安全性公告](https://docs.cloud.google.com/support/bulletins.md.txt#gcp-2024-020)。

## 支援的位置

[功能可用性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#available-regions)表格列出了自訂模型訓練適用的 Ray on Agent Platform 位置。

## 後續步驟

- [在 Gemini Enterprise Agent Platform 上建立 Ray 叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt)
