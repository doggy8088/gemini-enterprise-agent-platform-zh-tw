---
title: "建立已啟用 Dataproc 的執行個體"
original_title: "Create a Dataproc-enabled instance"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-dataproc-enabled"
lastmod: "2026-11-20T00:25:16+00:00"
---

**Dataproc Serverless** 現已更名為 **Managed Service for Apache Spark**。在更新之前，Google Cloud 控制台與 JupyterLab 頁面仍會使用舊名稱。

本頁說明如何建立已啟用 Managed Service for Apache Spark Spark 的 Gemini Enterprise Agent Platform Workbench 執行個體。本頁也說明 Managed Service for Apache Spark JupyterLab 擴充功能的優點，並概述如何搭配 Managed Service for Apache Spark 與 Compute Engine 上的 Managed Service for Apache Spark 使用該擴充功能。

## Managed Service for Apache Spark JupyterLab 擴充功能總覽

自 `M113` 版起，Agent Platform Workbench 執行個體已預先安裝 Managed Service for Apache Spark JupyterLab 擴充功能。

> [!NOTE]
> **注意：**您也可以在 [本機或 Compute Engine VM 執行個體上安裝並使用 Managed Service for Apache Spark JupyterLab 擴充功能](https://docs.cloud.google.com/dataproc-serverless/docs/quickstarts/jupyterlab-sessions)。

Managed Service for Apache Spark JupyterLab 擴充功能提供兩種執行 Apache Spark 筆記本工作的方式：Managed Service for Apache Spark 叢集與 Managed Service for Apache Spark。

- **Managed Service for Apache Spark 叢集**提供豐富的功能集，可控制 Spark 執行的基礎架構。您可以選擇 Spark 叢集的大小與設定，進而自訂並控制環境。這種方法適合複雜的工作負載、長時間執行的作業，以及精細的資源管理。
- **Managed Service for Apache Spark** 可免除基礎架構方面的顧慮。您提交 Spark 工作，Google 會在幕後處理資源的佈建、擴縮與最佳化。這種無伺服器方法為資料科學與機器學習工作負載提供具成本效益的選項。

使用這兩種選項，您都可以使用 Spark 進行資料處理與分析。選擇 Managed Service for Apache Spark 叢集或 Managed Service for Apache Spark，取決於您的工作負載需求、所需的控制程度與資源使用模式。

使用 Managed Service for Apache Spark 處理資料科學與機器學習工作負載的優點包括：

- **無需管理叢集**：您無需擔心佈建、設定或管理 Spark 叢集，可節省時間與資源。
- **自動擴縮**：Managed Service for Apache Spark 會根據工作負載自動擴大與縮小，因此您只需支付實際使用的資源費用。
- **高效能**：Managed Service for Apache Spark 經過效能最佳化，並善用 Google Cloud 的基礎架構。
- **與其他 Google Cloud 技術整合**：Managed Service for Apache Spark 可與其他 Google Cloud 產品整合，例如 BigQuery 與 Knowledge Catalog。

詳情請參閱 [Managed Service for Apache Spark 說明文件](https://docs.cloud.google.com/dataproc-serverless/docs)。

## 開始之前

<br />

### 必要角色


要確保服務帳戶具備在 Managed Service for Apache Spark 叢集或 Managed Service for Apache Spark 叢集上執行筆記本檔案所需的權限，

請要求管理員將下列 IAM 角色授予服務帳戶：

**重要事項：**您必須將這些角色授予服務帳戶，*而非*授予您的使用者帳戶。將角色授予錯誤的主體可能會導致權限錯誤。

- [Dataproc Worker](https://docs.cloud.google.com/iam/docs/roles-permissions/dataproc.md.txt#dataproc.worker) (`roles/dataproc.worker`)，授予您的專案
- [Dataproc Editor](https://docs.cloud.google.com/iam/docs/roles-permissions/dataproc.md.txt#dataproc.editor) (`roles/dataproc.editor`)，授予叢集，以取得 `dataproc.clusters.use` 權限


如要進一步瞭解授予角色的相關資訊，請參閱 [管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


這些預先定義的角色包含在 Managed Service for Apache Spark 叢集或 Managed Service for Apache Spark 叢集上執行筆記本檔案所需的權限。要查看確切的必要權限，請展開 **必要權限** 部分：


#### 必要權限

在 Managed Service for Apache Spark 叢集或 Managed Service for Apache Spark 叢集上執行筆記本檔案需要下列權限：

- `dataproc.agents.create`
- `dataproc.agents.delete`
- `dataproc.agents.get`
- `dataproc.agents.update`
- `dataproc.tasks.lease`
- `dataproc.tasks.listInvalidatedLeases`
- `dataproc.tasks.reportStatus`
- `dataproc.clusters.use`


管理員或許也可以透過 [自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt) 或其他 [預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview.md.txt#predefined)，授予服務帳戶這些權限。

## 建立已啟用 Managed Service for Apache Spark 的執行個體

要建立已啟用 Managed Service for Apache Spark 的 Agent Platform Workbench 執行個體，請執行下列操作：

1. 在 Google Cloud 控制台中，前往 **Instances** 頁面。

   [前往 Instances](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 按一下 **Create new**。

3. 在 **New instance** 對話方塊中，按一下 **Advanced options**。

4. 在 **Create instance** 對話方塊的 **Details** 部分，確認已選取 **Enable Dataproc Serverless Interactive Sessions**。

5. 確認 **Workbench type** 已設為 **Instance**。

6. 在 **Environment** 部分，確認使用最新版本或編號為 `M113` 以上的版本。

7. 按一下 **Create**。

   Agent Platform Workbench 會建立執行個體並自動啟動。當執行個體可供使用時，Agent Platform Workbench 會啟用 **Open JupyterLab** 連結。

> [!NOTE]
> **注意：**特定網路設定可能會影響您使用 Managed Service for Apache Spark 擴充功能的能力。如要瞭解如何確保網路設定相容，請參閱 [網路設定選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create.md.txt#network-options)。

## 開啟 JupyterLab

在執行個體名稱旁邊，按一下 **Open JupyterLab**。

JupyterLab 的 **Launcher** 分頁會在瀏覽器中開啟。依預設，其中包含 **Managed Service for Apache Spark Notebooks** 與 **Managed Service for Apache Spark Jobs and Sessions** 部分。如果所選專案與區域中有可供 Jupyter 使用的叢集，還會有一個名為 **Managed Service for Apache Spark Cluster Notebooks** 的部分。

## 搭配 Managed Service for Apache Spark 使用擴充功能

與 Agent Platform Workbench 執行個體位於相同區域與專案中的 Managed Service for Apache Spark 執行階段範本，會出現在 JupyterLab **Launcher** 分頁的 **Managed Service for Apache Spark Notebooks** 部分。

要建立執行階段範本，請參閱 [建立 Managed Service for Apache Spark 執行階段範本](https://docs.cloud.google.com/dataproc-serverless/docs/quickstarts/jupyterlab-sessions#create_a_serverless_runtime_template)。

要開啟新的無伺服器 Spark 筆記本，請按一下執行階段範本。遠端 Spark 核心大約需要一分鐘才能啟動。核心啟動後，您就可以開始編寫程式碼。

## 搭配 Compute Engine 上的 Managed Service for Apache Spark 使用擴充功能

如果您已建立 [Compute Engine 上的 Managed Service for Apache Spark Jupyter 叢集](https://docs.cloud.google.com/dataproc/docs/concepts/components/jupyter#install_jupyter)，**Launcher** 分頁會有 **Managed Service for Apache Spark Cluster Notebooks** 部分。

每個可供 Jupyter 使用的 Managed Service for Apache Spark 叢集會顯示四張卡片，這些叢集位於該區域與專案中，且您有權存取。

要變更區域與專案，請執行下列操作：

1. 依序選取 **Settings \> Cloud Managed Service for Apache Spark Settings**。

2. 在 **Setup Config** 分頁的 **Project Info** 下方，變更 **Project ID** 與 **Region**，然後按一下 **Save**。

   這些變更要到重新啟動 JupyterLab 後才會生效。
3. 要重新啟動 JupyterLab，請依序選取 **File \> Shut Down**，然後在 **Agent Platform Workbench instances** 頁面上按一下 **Open JupyterLab**。

要建立新的筆記本，請按一下卡片。Managed Service for Apache Spark 叢集上的遠端核心啟動後，您就可以開始撰寫程式碼，然後在叢集上執行。

## 使用 gcloud CLI 與 API 管理執行個體上的 Managed Service for Apache Spark

本節說明在 Agent Platform Workbench 執行個體上管理 Managed Service for Apache Spark 的方法。

### 變更 Managed Service for Apache Spark 叢集的區域

Agent Platform Workbench 執行個體的預設核心（例如 Python 與 TensorFlow）是在執行個體 VM 中執行的本機核心。在已啟用 Managed Service for Apache Spark Spark 的 Agent Platform Workbench 執行個體上，您的筆記本會透過遠端核心在 Managed Service for Apache Spark 叢集上執行。遠端核心在執行個體 VM 之外的服務上執行，讓您可以存取同一專案內的任何 Managed Service for Apache Spark 叢集。

依預設，Agent Platform Workbench 會使用與執行個體相同區域內的 Managed Service for Apache Spark 叢集，但只要 Managed Service for Apache Spark 叢集上已啟用 [Component Gateway](https://docs.cloud.google.com/dataproc/docs/concepts/accessing/dataproc-gateways) 與 [選用的 Jupyter 元件](https://docs.cloud.google.com/dataproc/docs/concepts/components/jupyter)，您就可以 [變更 Managed Service for Apache Spark 區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-dataproc-enabled#dataproc-compute)。

### 測試存取權

Managed Service for Apache Spark JupyterLab 擴充功能在 Agent Platform Workbench 執行個體上預設為啟用。要測試 Managed Service for Apache Spark 的存取權，您可以將下列 curl 要求傳送至 `kernels.googleusercontent.com` 網域，檢查執行個體遠端核心的存取權：

```sh
curl --verbose -H "Authorization: Bearer $(gcloud auth print-access-token)" https://PROJECT_ID-dot-REGION.kernels.googleusercontent.com/api/kernelspecs | jq .
```

如果 curl 指令失敗，請確認下列事項：

1. 您的 DNS 項目已正確設定。

2. 同一專案中有可用的叢集（如果沒有，您需要建立一個）。

3. 您的叢集已啟用 [Component Gateway](https://docs.cloud.google.com/dataproc/docs/concepts/accessing/dataproc-gateways) 與 [選用的 Jupyter 元件](https://docs.cloud.google.com/dataproc/docs/concepts/components/jupyter)。

### 關閉 Managed Service for Apache Spark

Agent Platform Workbench 執行個體在建立時預設會啟用 Managed Service for Apache Spark。您可以將 `disable-mixer` `metadata` 鍵設為 `true`，建立已關閉 Managed Service for Apache Spark 的 Agent Platform Workbench 執行個體。

```bash
gcloud workbench instances create INSTANCE_NAME --metadata=disable-mixer=true
```

### 啟用 Managed Service for Apache Spark

您可以更新中繼資料值，在已停止的 Agent Platform Workbench 執行個體上啟用 Managed Service for Apache Spark。

```bash
gcloud workbench instances update INSTANCE_NAME --metadata=disable-mixer=false
```

## 使用 Terraform 管理 Managed Service for Apache Spark

Terraform 上的 Agent Platform Workbench 執行個體的 Managed Service for Apache Spark，是使用中繼資料欄位中的 `disable-mixer` 鍵進行管理。將 `disable-mixer` `metadata` 鍵設為 `false` 可開啟 Managed Service for Apache Spark。將 `disable-mixer` 中繼資料鍵設為 `true` 可關閉 Managed Service for Apache Spark。

<br />

要瞭解如何套用或移除 Terraform 設定，請參閱 [基本 Terraform 指令](https://docs.cloud.google.com/docs/terraform/basic-commands.md.txt)。

<br />

```terraform
resource "google_workbench_instance" "default" {
  name     = "workbench-instance-example"
  location = "us-central1-a"

  gce_setup {
    machine_type = "n1-standard-1"
    vm_image {
      project = "cloud-notebooks-managed"
      family  = "workbench-instances"
    }
    metadata = {
      disable-mixer = "false"
    }
  }
}
```

## 疑難排解

要診斷並解決建立已啟用 Managed Service for Apache Spark Spark 的執行個體相關問題，請參閱 [疑難排解 Agent Platform Workbench](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench#dataproc-instances)。

## 後續步驟

- 如要進一步瞭解 Managed Service for Apache Spark JupyterLab 擴充功能，請參閱 [使用 JupyterLab 擴充功能開發無伺服器 Spark 工作負載](https://docs.cloud.google.com/dataproc-serverless/docs/quickstarts/jupyterlab-sessions)。

- 要進一步瞭解 Managed Service for Apache Spark，請參閱 [Managed Service for Apache Spark 說明文件](https://docs.cloud.google.com/dataproc-serverless/docs)

- [瞭解如何在不佈建及管理叢集的情況下執行 Managed Service for Apache Spark 工作負載。](https://cloud.google.com/blog/products/data-analytics/serverless-spark-on-google-cloud-interactive-tutorial)

- 要進一步瞭解如何搭配 Google Cloud 產品與服務使用 Spark，請參閱 [Google Cloud 上的 Spark](https://docs.cloud.google.com/solutions/spark)。

- 瀏覽 GitHub 上提供的 [Managed Service for Apache Spark 範本](https://github.com/GoogleCloudPlatform/dataproc-templates)。

- 透過 GitHub 上的 [`serverless-spark-workshop`](https://github.com/GoogleCloudPlatform/serverless-spark-workshop) 瞭解無伺服器 Spark。

- 閱讀 [Apache Spark 說明文件](https://spark.apache.org/docs/latest/)。
