---
title: "開發應用程式"
original_title: "Develop an application"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/develop-application"
lastmod: "2026-11-20T00:24:58+00:00"
---

使用下列方法連線至 Gemini Enterprise Agent Platform 上的 Ray 叢集，並開發應用程式：

<br />

- 透過 Ray Client 連線至 Gemini Enterprise Agent Platform 上的 Ray 叢集，使用包含 [Ray Client](https://docs.ray.io/en/latest/cluster/running-applications/job-submission/ray-client.html) 功能的 Agent Platform Python SDK 版本。如果您偏好互動式 Python 開發環境，請使用這個選項。

  - 在 Google Cloud 控制台中的 Colab Enterprise 筆記本內使用 Agent Platform Python SDK。

  - 在 Python 工作階段、殼層或 Jupyter 筆記本內使用 Agent Platform Python SDK。

- 撰寫 Python 指令碼，並使用 [Ray Jobs API](https://docs.ray.io/en/latest/cluster/running-applications/job-submission/index.html) 將指令碼提交至 Gemini Enterprise Agent Platform 上的 Ray 叢集。如果您偏好以程式化方式提交工作，請使用這個選項。

開始之前，請務必閱讀 [Ray on Agent Platform 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray.md.txt)，並[設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/set-up.md.txt)所有需要的必要工具。

## 透過 Ray Client 連線至 Ray 叢集

如要使用互動式 Ray 用戶端，請連線至 Gemini Enterprise Agent Platform 上的 Ray 叢集。連線環境的網路取決於叢集的網路設定。只要叢集可公開存取網際網路，連線環境就沒有任何限制。也就是說，您在建立叢集時沒有指定 VPC 網路。但如果叢集位於與 Gemini Enterprise Agent Platform 對等互連的私人 VPC 網路中，連線環境必須與叢集位於同一個 VPC 網路中。

用戶端的 Ray 版本必須與叢集的 Ray 版本相符。`pip install "google-cloud-aiplatform[ray]"` 預設會在用戶端安裝 Ray 2.47 版。如果叢集的 Ray 版本較舊，例如 2.42 版，請使用 `pip install ray==2.42.0`，讓用戶端的 Ray 版本與叢集的 Ray 版本相符。

### 控制台

根據 [OSS Ray 最佳做法](https://docs.ray.io/en/latest/cluster/vms/user-guides/large-cluster-best-practices.html#configuring-the-head-node)建議，系統會強制將 Ray 頭節點的邏輯 CPU 數量設為 0，以避免在頭節點上執行任何工作負載。

1. 在 Google Cloud 控制台中，前往 Ray on Agent Platform 頁面。

   [前往 Ray on Agent Platform 頁面](https://console.cloud.google.com/agent-platform/ray)
2. 在您建立的叢集所在列中，按一下 **Open in Colab Enterprise**。

3. Colab Enterprise 筆記本隨即開啟。請依照操作說明，使用 Agent Platform Python SDK 連線至 Gemini Enterprise Agent Platform 上的 Ray 叢集。

   - 如果對話框要求您啟用 API，請按一下 **Enable**。

   - 如果您是第一次連線至叢集，請按一下 **Connect**。如果您要重新連線至叢集，請按一下 **Reconnect**。筆記本需要幾分鐘才能連線至 Runtime。

   - 按一下 **+CREATE** 建立新筆記本。

   - 按一下 ![Ray on Agent Platform 面板](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/images/RoV-panel-icon.png)，開啟 Ray on Agent Platform 面板。

     系統會顯示現有的叢集。

   - 選取一個叢集，然後按一下 **CONNECT**。

     連線至所選叢集的程式碼會出現在您開啟的筆記本中。

   - 其他動作（選用）：如要開啟 Ray on Agent Platform 叢集清單頁面，請在 Ray on Agent Platform 面板中按一下 **Manage clusters**。

     - 選取一個叢集，然後按一下 **more actions** 選單。
       系統會顯示更多選項：
       ![更多選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/images/ray-more-options.png)
   - 執行 **Getting started** 程式碼儲存格，匯入 Agent Platform Python SDK 並連線至 Gemini Enterprise Agent Platform 上的 Ray 叢集。

### Python

根據 [OSS Ray 最佳做法](https://docs.ray.io/en/latest/cluster/vms/user-guides/large-cluster-best-practices.html#configuring-the-head-node)建議，系統會強制將 Ray 頭節點的邏輯 CPU 數量設為 0，以避免在頭節點上執行任何工作負載。

在互動式 Python 環境中執行：

```python
import ray

# Necessary even if aiplatform.* symbol is not directly used in your program.
from google.cloud import aiplatform
import vertex_ray

import vertexai
vertexai.init()
# The CLUSTER_RESOURCE_NAME is the one returned from vertex_ray.create_ray_cluster.
CLUSTER_RESOURCE_NAME='projects/{}/locations/{}/persistentResources/{}'.format(PROJECT_ID, LOCATION, CLUSTER_NAME)

ray.init('vertex_ray://{}'.format(CLUSTER_RESOURCE_NAME))
```

其中：

- **<var translate="no">LOCATION</var>**：您為 Gemini Enterprise Agent Platform 上的 Ray 叢集指定的位置。

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。請在 Google Cloud 控制台的[歡迎](https://console.cloud.google.com/welcome)頁面中查看專案 ID。

- <var translate="no">CLUSTER_NAME</var>：您的 Gemini Enterprise Agent Platform 上的 Ray 叢集名稱，在建立叢集時指定。請前往 [Google Cloud 控制台](https://console.cloud.google.com/agent-platform/ray)，查看專案的叢集名稱清單。

您會看到類似下列的輸出：

```
Python version:  3.10.12
Ray version: 2.47
Vertex SDK version: 1.46.0
Dashboard: yyyy-dot-us-central1.aiplatform-training.googleusercontent.com
```

使用 `Dashboard` URL 從瀏覽器存取 Ray 儀表板。URI 的格式為 `https://yyyy-dot-us-central1.aiplatform-training.googleusercontent.com/`。儀表板會顯示已提交的工作、叢集中每部機器的 GPU 或 CPU 數量，以及磁碟空間。

連線至 Gemini Enterprise Agent Platform 上的 Ray 叢集後，請以與一般 OSS Ray 後端相同的方式開發 Ray 程式。

```python
@ray.remote
def square(x):
  print(x)
  return x * x

# Launch four parallel square tasks.
futures = [square.remote(i) for i in range(4)]

print(ray.get(futures))
# Returns [0, 1, 4, 9]
```

## 使用 Ray Jobs API 開發應用程式

本節說明如何使用 [Ray Jobs API](https://docs.ray.io/en/latest/cluster/running-applications/job-submission/api.html)，將 Python 程式提交至 Gemini Enterprise Agent Platform 上的 Ray 叢集。

### 撰寫 Python 指令碼

在任何文字編輯器中，將應用程式開發為 Python 指令碼。例如，將下列指令碼放在 `my_script.py` 檔案中：

> [!NOTE]
> **注意：** 程式進入點中的程式碼會在頭節點上執行。請使用 `@ray.remote` 包裝函式，以實現適當的平行處理。

```python
import ray
import time

@ray.remote
def hello_world():
    return "hello world"

@ray.remote
def square(x):
    print(x)
    time.sleep(100)
    return x * x

ray.init()  # No need to specify address="vertex_ray://...."
print(ray.get(hello_world.remote()))
print(ray.get([square.remote(i) for i in range(4)]))
```

### 使用 Ray Jobs API 提交 Ray 工作

使用 Python、Ray Jobs CLI 或公開的 [Ray 儀表板](https://docs.ray.io/en/latest/ray-observability/getting-started.html)位址提交 Ray 工作。

> [!NOTE]
> **注意：** `working_dir` 目錄中的所有內容都會傳送至 Ray 叢集；如果目錄太大，可能會導致逾時。建議您指定只包含要傳送檔案的 `working_dir` 目錄。

### Python - 叢集資源名稱

使用 Python 環境提交 Ray 工作：

```python
import ray
import vertex_ray
from ray.job_submission import JobSubmissionClient
from google.cloud import aiplatform  # Necessary even if aiplatform.* symbol is not directly used in your program.

CLUSTER_RESOURCE_NAME='projects/{}/locations/REGION/persistentResources/{}'.format(PROJECT_ID, CLUSTER_NAME)

client = JobSubmissionClient("vertex_ray://{}".format(CLUSTER_RESOURCE_NAME))

job_id = client.submit_job(
  # Entrypoint shell command to execute
  entrypoint="python my_script.py",
  # Path to the local directory that contains the my_script.py file.
  runtime_env={
    "working_dir": "./directory-containing-my-script",
    "pip": ["numpy",
            "setuptools<70.0.0",
            "xgboost",
            "ray==CLUSTER_RAY_VERSION", # pin the Ray version to the same version as the cluster
           ]
  }
)

# Ensure that the Ray job has been created.
print(job_id)
```

其中：

- <var translate="no">REGION</var>：您為 Gemini Enterprise Agent Platform 上的 Ray 叢集指定的區域。

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案編號。請在 Google Cloud 控制台的[歡迎](https://console.cloud.google.com/welcome)頁面中查看專案 ID。

- <var translate="no">CLUSTER_NAME</var>：您的 Gemini Enterprise Agent Platform 上的 Ray 叢集名稱，在建立叢集時指定。請前往 [Google Cloud 控制台](https://console.cloud.google.com/agent-platform/ray)，查看專案的叢集名稱清單。

- <var translate="no">CLUSTER_RAY_VERSION</var>：將 Ray 版本固定為與叢集相同的版本。例如 2.47.1。

### Python - Ray 儀表板

Ray 儀表板位址可從 VPC 外部存取，包括公開網際網路。請注意，`vertex_ray` 是自動取得驗證的必要條件。

```python
from ray.job_submission import JobSubmissionClient
import vertex_ray

DASHBOARD_ADDRESS=DASHBOARD_ADDRESS

client = JobSubmissionClient(
  "vertex_ray://{}".format(DASHBOARD_ADDRESS),
)

job_id = client.submit_job(
  # Entrypoint shell command to execute
  entrypoint="python my_script.py",
  # Path to the local directory that contains the my_script.py file
  runtime_env={
    "working_dir": "./directory-containing-my-script",
    "pip": ["numpy",
            "setuptools<70.0.0",
            "xgboost",
            "ray==CLUSTER_RAY_VERSION", # pin the Ray version to the same version as the cluster
           ]
  }
)
print(job_id)
```

其中：

<var translate="no">DASHBOARD_ADDRESS</var>：您的叢集的 Ray 儀表板位址。請[使用 Agent Platform Python SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/develop-application.md.txt#sdk)查看儀表板位址。

### Ray Jobs CLI

Ray Jobs CLI 指令僅可在對等互連的 VPC 網路內使用。

```python
$ ray job submit --working-dir ./ --address vertex_ray://{CLUSTER_RESOURCE_NAME} -- python my_script.py
```

提交長時間執行的 Ray 工作後，如果您想使用 `client.get_job_status(job_id)` 監控工作狀態，請重新建立 `JobSubmissionClient(client = JobSubmissionClient("vertex_ray://{}".format(CLUSTER_RESOURCE_NAME)) )` 以重新整理驗證 token。

## 支援 VPC 對等互連與自訂服務帳戶

Ray on Agent Platform 支援在公開網路中使用 Ray Client 與 Ray Jobs API (JobSubmissionClient)，適用於預設服務代理程式與自訂服務帳戶。

下表顯示建立 Ray 叢集時使用 VPC 網路的情況下，Ray on Agent Platform 對 VPC 對等互連的支援情形：

| VPC 對等互連 | 預設服務代理程式 | 自訂服務帳戶 |
|---|---|---|
| Ray Client（互動模式） | 是 | 否 |
| Ray JobSubmissionClient | 是 | 是 |

VPC Service Controls (VPC-SC) 需要額外設定。詳情請參閱[私人與公開連線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#private_and_public_connectivity)。

## 在 Ray 程式碼中使用網路檔案系統 (NFS)

如果您在建立 Ray 叢集時設定了 [NFS 掛接](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#use_the_network_file_system_nfs)，請在應用程式程式碼中讀取與寫入這些 NFS 磁碟區。

#### RayClient

本節說明如何在 Ray 程式碼中使用網路檔案系統 (NFS)。

1. 在 Python 環境中初始化 RayClient

   ```python
   import ray
   from google.cloud import aiplatform
   import vertex_ray
   aiplatform.init(project=PROJECT_ID, location=REGION)
   ray.init(address='vertex_ray://projects/{}/locations/us-central1/persistentResources/{}'.format(PROJECT_NUMBER, PERSISTENT_RESOURCE_ID))
   ```
2. 執行工作指令碼

   ```python
   import ray
   import logging
   import os
   import sys

   @ray.remote
   def main():
   logging.info("list all files in mounted folder")
   return os.listdir("/mnt/nfs/test")

   print(''.join(ray.get(main.remote())))
   ```

使用 Python、Ray Jobs CLI 或公開 Ray 儀表板位址提交 Ray 工作。詳情請參閱[在 Gemini Enterprise Agent Platform 上的 Ray 叢集上開發應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/develop-application.md.txt#submit-ray-job-with-API))。

## 後續步驟

- [在 Ray on Agent Platform 上使用 BigQuery](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/bigquery-integration)

- [在 Gemini Enterprise Agent Platform 上部署模型並取得推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/deploy-predict.md.txt)

- [查看 Gemini Enterprise Agent Platform 上 Ray 叢集的日誌](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/view-logs.md.txt)

- [刪除 Ray 叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/delete-cluster.md.txt)
