---
title: "監控健康狀態"
original_title: "Monitor Health"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/monitor-health"
lastmod: "2026-11-20T00:25:16+00:00"
---

Gemini Enterprise Agent Platform Workbench 執行個體提供多種監控筆記本健康狀態的方法。本頁說明如何使用每種方法。

## 監控健康狀態的方法

您可以透過幾種不同的方式，監控 Agent Platform Workbench 執行個體的健康狀態。本頁說明如何使用下列方法：

- [使用客體屬性回報系統健康狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/monitor-health.md.txt#guest-attributes)

- [將自訂指標回報至 Cloud Monitoring](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/monitor-health.md.txt#report-custom-metrics)

- [透過在 Agent Platform Workbench 執行個體上安裝 Monitoring，將系統與應用程式指標回報至 Monitoring](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/monitor-health#install-monitoring)

- [使用診斷工具](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/monitor-health.md.txt#diagnostic-tool)

### 開始之前

<br />

## 使用客體屬性回報系統健康狀態

您可以使用客體屬性，回報下列核心服務的系統健康狀態：

- Docker 服務
- Docker 反向 Proxy 代理程式
- Jupyter 服務
- Jupyter API

*客體屬性*是一種特定類型的自訂中繼資料，應用程式可在 Agent Platform Workbench 執行個體上執行時寫入。如要進一步瞭解客體屬性，請參閱[關於 VM 中繼資料](https://docs.cloud.google.com/compute/docs/metadata/overview.md.txt#guest_attributes)。

### 執行個體如何使用客體屬性回報系統健康狀態

`notebooks-collection-agent` 服務會在背景執行 Python 處理程序，驗證 Agent Platform Workbench 執行個體核心服務的狀態，並將客體屬性更新為 `1`（未偵測到問題）或 `-1`（偵測到失敗）。

如要使用 `notebooks-collection-agent` 服務回報 Agent Platform Workbench 執行個體的健康狀態，您必須在建立 Agent Platform Workbench 執行個體時啟用下列客體屬性：

- `enable-guest-attributes=TRUE`：在 Agent Platform Workbench 執行個體上啟用客體屬性。所有新執行個體預設都會啟用此屬性。
- `report-event-health=TRUE`：將系統健康狀態檢查結果記錄到客體屬性。

`notebooks-collection-agent` 服務不需要任何特殊權限，即可寫入執行個體的客體屬性。

> [!NOTE]
> **注意：** `notebooks-collection-agent` 服務在背景執行時，約使用 50 MB 的記憶體。

### 建立已啟用系統健康狀態客體屬性的 Agent Platform Workbench 執行個體

如要使用系統健康狀態客體屬性，回報 Agent Platform Workbench 執行個體的健康狀態，您必須在建立 Agent Platform Workbench 執行個體時，勾選**啟用系統健康狀態報告**核取方塊。

您可以透過 Google Cloud 主控台或 Google Cloud CLI 啟用系統健康狀態報告。

### 主控台

1. 在 Google Cloud 主控台中，前往**執行個體**頁面。

   [前往執行個體](https://console.cloud.google.com/agent-platform/workbench/instances?project)
2. 按一下**建立新的執行個體**。

3. 在**新執行個體**對話方塊中，按一下**進階選項**。

4. 在**建立執行個體**對話方塊的**詳細資料**區段中，為新執行個體提供下列資訊：

   - **名稱**：為新執行個體提供名稱。

   - **區域**與**可用區**：為新執行個體選取區域與可用區。為獲得最佳網路效能，請選取地理位置最接近您的區域。請參閱可用的 [Agent Platform Workbench 位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations#workbench-locations)。

5. 在**系統健康狀態**區段的**回報**中，選取**回報系統健康狀態**。

6. 完成執行個體建立對話方塊的其餘部分，然後按一下**建立**。

### gcloud

1. 從 [Cloud Shell](https://docs.cloud.google.com/shell/docs/starting-cloud-shell) 或任何已安裝 [Google Cloud CLI](https://docs.cloud.google.com/sdk/docs.md.txt) 的環境，輸入下列 [Google Cloud CLI](https://docs.cloud.google.com/sdk/gcloud.md.txt) 指令：

   ```bash
   gcloud workbench instances create INSTANCE_NAME \
       --vm-image-project=cloud-notebooks-managed \
       --vm-image-family=IMAGE_FAMILY \
       --machine-type=MACHINE_TYPE \
       --location=ZONE \
       --metadata=enable-guest-attributes=TRUE,report-event-health=TRUE
   ```

   請替換下列內容：
   - `INSTANCE_NAME`：新執行個體的名稱
   - `IMAGE_FAMILY`：要用來建立執行個體的映像檔系列名稱
   - `MACHINE_TYPE`：執行個體 VM 的[機器類型](https://docs.cloud.google.com/compute/docs/machine-resource)；例如 `n1-standard-4`
   - `ZONE`：新執行個體所在的可用區，例如 `us-west1-a`
2. 從 [Google Cloud 主控台](https://console.cloud.google.com/agent-platform/workbench/instances?project)存取您的執行個體。

### 透過客體屬性監控系統健康狀態

對於已[啟用相關客體屬性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/monitor-health.md.txt#enable-guest-attributes)的 Agent Platform Workbench 執行個體，您可以使用 Google Cloud 主控台、搭配 Compute Engine 指令的 Google Cloud CLI，或搭配 Gemini Enterprise Agent Platform Workbench 指令的 Google Cloud CLI，擷取系統健康狀態客體屬性的值。

### 主控台

1. 在 Google Cloud 主控台中，前往**執行個體**頁面。

   [前往執行個體](https://console.cloud.google.com/agent-platform/workbench/instances?project)
2. 按一下要查看系統健康狀態的執行個體名稱。

3. 在**執行個體詳細資料**頁面上，按一下**健康狀態**分頁。查看執行個體及其核心服務的狀態。

### 使用 Compute Engine 的 gcloud

```bash
gcloud compute instances get-guest-attributes INSTANCE_NAME \
    --zone ZONE
```

請替換下列內容：

- `INSTANCE_NAME`：執行個體的名稱
- `ZONE`：執行個體所在的可用區

如果核心服務正常，結果會如下所示。值為 `1` 表示未偵測到失敗。

     NAMESPACE   KEY                         VALUE
     notebooks   docker_proxy_agent_status   1
     notebooks   docker_status               1
     notebooks   jupyterlab_api_status       1
     notebooks   jupyterlab_status           1
     notebooks   system-health               1
     notebooks   updated                     2023-06-20 17:00:00.12345

如果四項核心服務中有任何一項失敗，system-health 會回報 `-1` 值，表示系統失敗。在大多數情況下，系統失敗表示無法存取 JupyterLab。

失敗結果的範例如下所示。

     NAMESPACE   KEY                         VALUE
     notebooks   docker_proxy_agent_status   -1
     notebooks   docker_status               -1
     notebooks   jupyterlab_api_status       1
     notebooks   jupyterlab_status           1
     notebooks   system-health               -1
     notebooks   updated                     2023-06-20 17:00:00.12345

## 將自訂指標回報至 Monitoring

Agent Platform Workbench 執行個體可讓您收集系統狀態與 JupyterLab 指標，並回報至 Cloud Monitoring。這些自訂指標與您[在 Agent Platform Workbench 執行個體上安裝 Monitoring](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/monitor-health#install-monitoring) 時所回報的標準指標不同。

回報至 Monitoring 的自訂指標包括下列項目：

- 下列 Agent Platform Workbench 核心服務的系統健康狀態：

  - Docker 服務
  - Docker 反向 Proxy 代理程式
  - Jupyter 服務
  - Jupyter API
- 下列 JupyterLab 指標：

  - 核心數量
  - 終端機數量
  - 連線數量
  - 工作階段數量
  - 記憶體上限
  - 高記憶體用量
  - 目前記憶體用量

### 執行個體如何將自訂指標回報至 Monitoring

如要將自訂指標回報至 Monitoring，您必須在建立 Agent Platform Workbench 執行個體時，啟用 `report-notebook-metrics` 中繼資料設定。

您也必須確認 Agent Platform Workbench 執行個體的服務帳戶具有 Monitoring Metric Writer (`roles/monitoring.metricWriter`) 權限。如需更多資訊，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

### 建立會將自訂指標回報至 Monitoring 的 Gemini Enterprise Agent Platform Workbench 執行個體

如要回報自訂指標至 Monitoring，您必須在建立 Agent Platform Workbench 執行個體時，勾選**將自訂指標回報至 Cloud Monitoring**核取方塊。

您可以透過 Google Cloud 主控台或 gcloud CLI，啟用將自訂指標回報至 Cloud Monitoring。

### 主控台

1. 在 Google Cloud 主控台中，前往**執行個體**頁面。

   [前往執行個體](https://console.cloud.google.com/agent-platform/workbench/instances?project)
2. 按一下**建立新的執行個體**。

3. 在**新執行個體**對話方塊中，按一下**進階選項**。

4. 在**建立執行個體**對話方塊的**詳細資料**區段中，為新執行個體提供下列資訊：

   - **名稱**：為新執行個體提供名稱。
   - **區域**與**可用區**：為新執行個體選取區域與可用區。為獲得最佳網路效能，請選取地理位置最接近您的區域。請參閱可用的 [Agent Platform Workbench 位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations#workbench-locations)。
5. 在**系統健康狀態**區段的**回報**中，選取**將自訂指標回報至 Cloud Monitoring**。

6. 完成執行個體建立對話方塊的其餘部分，然後按一下**建立**。

### gcloud

1. 從 [Cloud Shell](https://docs.cloud.google.com/shell/docs/starting-cloud-shell) 或任何已安裝 [Google Cloud CLI](https://docs.cloud.google.com/sdk/docs.md.txt) 的環境，輸入下列 [Google Cloud CLI](https://docs.cloud.google.com/sdk/gcloud.md.txt) 指令：

   ```bash
   gcloud workbench instances create INSTANCE_NAME \
       --vm-image-project=cloud-notebooks-managed \
       --vm-image-family=IMAGE_FAMILY \
       --machine-type=MACHINE_TYPE \
       --location=ZONE \
       --metadata=report-notebook-metrics=TRUE
   ```

   請替換下列內容：
   - `INSTANCE_NAME`：新執行個體的名稱
   - `IMAGE_FAMILY`：要用來建立執行個體的映像檔系列名稱
   - `MACHINE_TYPE`：執行個體 VM 的[機器類型](https://docs.cloud.google.com/compute/docs/machine-resource)，例如 `n1-standard-4`
   - `ZONE`：新執行個體所在的可用區，例如 `us-west1-a`
2. 從 [Google Cloud 主控台](https://console.cloud.google.com/agent-platform/workbench/instances?project)存取您的執行個體。

### 授予服務帳戶 Monitoring Metric Writer 權限

建立新的 Agent Platform Workbench 執行個體後，請授予 Agent Platform Workbench 執行個體的服務帳戶 Monitoring Metric Writer 權限 (`roles/monitoring.metricWriter`)。如需更多資訊，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access)。

### 透過 Monitoring 監控自訂指標

對於已[啟用自訂指標回報](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/monitor-health.md.txt#report-custom-metrics)的 Agent Platform Workbench 執行個體，您可以使用 Google Cloud 主控台監控自訂指標。

1. 在 Google Cloud 主控台中，前往**執行個體**頁面。

   [前往執行個體](https://console.cloud.google.com/agent-platform/workbench/instances?project)
2. 按一下要查看自訂指標的執行個體名稱。

3. 在**執行個體詳細資料**頁面上，按一下**監控**分頁。查看執行個體的自訂指標。

## 在執行個體上安裝 Monitoring

此選項會自動安裝 Monitoring。安裝需要 256 MB 的磁碟空間。指標回報至 Monitoring 時需要網際網路連線。

### 執行個體如何回報系統與應用程式指標

如要透過在 Agent Platform Workbench 執行個體上安裝 Cloud Monitoring 來回報系統與應用程式指標，您必須在建立 Agent Platform Workbench 執行個體時，勾選**安裝 Cloud Monitoring 代理程式**核取方塊。這些指標與您[啟用 `report-notebook-metrics` 中繼資料設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/monitor-health#report-custom-metrics)時所回報的自訂指標不同。

### 建立會將系統與應用程式指標回報至 Monitoring 的 Agent Platform Workbench 執行個體

如要在 Agent Platform Workbench 執行個體上安裝 Monitoring，您可以使用 Google Cloud 主控台或 gcloud CLI。

### 主控台

1. 在 Google Cloud 主控台中，前往**執行個體**頁面。

   [前往執行個體](https://console.cloud.google.com/agent-platform/workbench/instances?project)
2. 按一下**建立新的執行個體**。

3. 在**新執行個體**對話方塊中，按一下**進階選項**。

4. 在**建立執行個體**對話方塊的**詳細資料**區段中，為新執行個體提供下列資訊：

   - **名稱**：為新執行個體提供名稱。
   - **區域**與**可用區**：為新執行個體選取區域與可用區。為獲得最佳網路效能，請選取地理位置最接近您的區域。請參閱可用的 [Agent Platform Workbench 位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations#workbench-locations)。
5. 在**系統健康狀態**區段的**回報**中，選取**安裝 Cloud Monitoring**。

6. 完成執行個體建立對話方塊的其餘部分，然後按一下**建立**。

### gcloud

1. 從 [Cloud Shell](https://docs.cloud.google.com/shell/docs/starting-cloud-shell) 或任何已安裝 [Google Cloud CLI](https://docs.cloud.google.com/sdk/docs.md.txt) 的環境，輸入下列 [Google Cloud CLI](https://docs.cloud.google.com/sdk/gcloud.md.txt) 指令：

   ```bash
   gcloud workbench instances create INSTANCE_NAME \
       --vm-image-project=cloud-notebooks-managed \
       --vm-image-family=IMAGE_FAMILY \
       --machine-type=MACHINE_TYPE \
       --location=ZONE \
       --metadata=install-monitoring-agent=TRUE
   ```

   請替換下列內容：
   - `INSTANCE_NAME`：新執行個體的名稱
   - `IMAGE_FAMILY`：要用來建立執行個體的映像檔系列名稱
   - `MACHINE_TYPE`：執行個體 VM 的[機器類型](https://docs.cloud.google.com/compute/docs/machine-resource)，例如 `n1-standard-4`
   - `ZONE`：新執行個體所在的可用區，例如 `us-west1-a`
2. 從 [Google Cloud 主控台](https://console.cloud.google.com/agent-platform/workbench/instances?project)存取您的執行個體。

### 透過 Monitoring 監控系統與應用程式指標

對於已[安裝 Monitoring](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/monitor-health.md.txt#install-monitoring)的 Agent Platform Workbench 執行個體，您可以使用 Google Cloud 主控台監控系統與應用程式指標：

1. 在 Google Cloud 主控台中，前往**執行個體**頁面。

   [前往執行個體](https://console.cloud.google.com/agent-platform/workbench/instances?project)
2. 按一下要查看系統與應用程式指標的執行個體名稱。

3. 在**執行個體詳細資料**頁面上，按一下**監控**分頁。查看執行個體的系統與應用程式指標。如要瞭解如何解讀這些指標，請參閱[查看資源指標](https://docs.cloud.google.com/compute/docs/instances/observe-monitor-vms#review_resource_metrics)。

## 使用診斷工具監控系統健康狀態

Agent Platform Workbench 執行個體內建診斷工具，可協助您監控執行個體的系統健康狀態。

### 診斷工具執行的任務

診斷工具會執行下列任務：

- 驗證下列 Agent Platform Workbench 核心服務的狀態：

  - Docker 服務
  - Docker 反向 Proxy 代理程式
  - Jupyter 服務
  - Jupyter API
- 檢查開機磁碟與資料磁碟的磁碟空間用量是否超過 85% 門檻。

- 安裝 [`lsof`](https://github.com/lsof-org/lsof)（需要網際網路連線）。

- 收集下列執行個體記錄：

  - 網路資訊（`ifconfig`、`netstat`）
  - `/var/log/` 資料夾中的記錄
  - Docker 狀態資訊
  - `lsof`（開啟的檔案）資料
  - Docker 服務狀態
  - Proxy 反向代理程式狀態
  - Jupyter 服務狀態
  - Jupyter API 狀態
  - Proxy 代理程式設定檔
  - Python 處理程序
- 執行下列指令並收集結果：

  - pip freeze
  - conda list
  - gcloud compute instances describe `INSTANCE_NAME`
  - gcloud config list

### 執行診斷工具

如果執行個體使用自訂容器，請參閱 Agent Platform Workbench 自訂容器文件中的[執行診斷工具](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-custom-container#run-diagnostic-tool)。

如要在未使用自訂容器的執行個體中執行診斷工具，請完成下列步驟：

1. [使用 SSH 連線至 Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/ssh-access)。

2. 在 SSH 終端機中，執行下列指令：

   ```bash
   sudo -i
   cd /opt/deeplearning/bin/
   ./diagnostic_tool.sh
   ```

   診斷工具會收集記錄，將其壓縮為 `.tar.gz` 檔案，並將檔案放置在 `/tmp/` 資料夾中。
3. 解壓縮檔案，然後評估內容。內容包括：

   - **`log` 資料夾**：`var/log/` 資料夾的記錄
   - **`report.log`**：所有已收集指令的輸出內容
   - **`proxy-agent-config.json`**：Proxy 設定資訊
   - **Docker 記錄**：包含 Docker 容器記錄的 `-json.log` 檔案

您可以在診斷工具中使用下列選項。

| 選項 | 說明 |
|---|---|
| -r | 嘗試還原失敗的 Agent Platform Workbench 核心服務狀態的修復選項 |
| -s | 不經確認即執行 |
| -b | 將 `.tar.gz` 檔案上傳至 Cloud Storage 值區。 |
| -v | 用於在工具發生失敗時進行疑難排解的偵錯選項 |
| -c | 擷取 30 秒的封包流量至您的 Agent Platform Workbench 執行個體，並過濾 SSH |
| -d | 儲存記錄的目標資料夾 |
| -h | 說明 |

## 後續步驟

- [進一步瞭解 VM 中繼資料](https://docs.cloud.google.com/compute/docs/metadata/overview.md.txt)。

- [進一步瞭解 Monitoring](https://docs.cloud.google.com/monitoring/docs/monitoring-overview)。
