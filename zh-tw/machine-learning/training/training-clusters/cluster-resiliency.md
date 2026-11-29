---
title: "叢集韌性"
original_title: "Cluster Resiliency"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/cluster-resiliency"
lastmod: "2026-11-20T00:25:09+00:00"
---

如果您對 Gemini Enterprise Agent Platform 訓練叢集感興趣，請聯絡您的業務代表以取得存取權。

Gemini Enterprise Agent Platform 訓練叢集整合了一套完整的健康狀態檢查系統，確保運算節點的可靠性與 Slurm 工作的穩定性。這套系統同時提供自動與手動復原選項。自動化程序會在工作執行期間監控 GPU 健康狀態與磁碟用量等關鍵元件，並自動更換故障的節點。若情況需要使用者介入，您的訓練叢集提供 `reportFaultyNodes` API，讓您可以手動刪除特定的故障節點，或回報其底層主機疑似發生的硬體故障。

## 執行測試工作負載以驗證 GPU 功能

### 步驟 1：使用 SSH 連線至叢集節點

從 Cloud Shell 或 Google Cloud 控制台，使用 IAP 連線至登入節點。以下範例顯示 Cloud Shell 適用的指令：

    gcloud compute ssh --zone $ZONE "Login Node Name" --tunnel-through-iap --project $PROJECT_ID

### 步驟 2：執行標準 Slurm 指令

連線至登入節點後，執行幾個標準 Slurm 指令，確認叢集運作正常。

    ~$ sinfo
    PARTITION   AVAIL  TIMELIMIT  NODES  STATE NODELIST
    partition1*    up   infinite      2   idle hcsa3m1236-a3mnodeset-[0-1]

接著，提交批次工作。

    ~$ sbatch --qos normal --wrap "echo start! && sleep 10s && echo done!"

您應該會看到主目錄中建立了一個 slurm-<var translate="no">job-id</var>.out 檔案。

### 步驟 3：執行 GPU 工作負載

將以下內容儲存為主目錄中名為 `test.sh` 的指令碼檔案。

    #!/bin/bash
    #SBATCH --nodes=2
    #SBATCH --ntasks-per-node=1
    #SBATCH --cpus-per-task=4
    #SBATCH --gres=gpu:8
    #SBATCH --job-name=nvidia_smi

    srun nvidia-smi -L

將指令碼的權限設為 755 使其可執行，然後提交 Slurm 工作：

    ~$ sbatch ./test.sh

Slurm 會將指令碼的輸出儲存至名為 slurm-<var translate="no">job-id</var>.out 的檔案。

預期的輸出：

    GPU 0: NVIDIA H100 80GB HBM3 (UUID: GPU-f75045e8-4d87-49d1-2eb9-39ec2baddf9b)
    GPU 1: NVIDIA H100 80GB HBM3 (UUID: GPU-b91556d8-5215-d0ed-50b8-a88720e5b29c)
    GPU 2: NVIDIA H100 80GB HBM3 (UUID: GPU-7600155a-0036-35f5-9489-a7b4ed0ce887)
    GPU 3: NVIDIA H100 80GB HBM3 (UUID: GPU-a402e125-7841-033f-f08b-7921526c121f)
    GPU 4: NVIDIA H100 80GB HBM3 (UUID: GPU-20eef8f8-b2c7-1716-5ce7-7f64475bd2c0)
    GPU 5: NVIDIA H100 80GB HBM3 (UUID: GPU-65463286-e587-b52f-4d5b-8880eecbf0e7)
    GPU 6: NVIDIA H100 80GB HBM3 (UUID: GPU-d5ff75e7-dd54-edf6-a684-33c26fc365e1)
    GPU 7: NVIDIA H100 80GB HBM3 (UUID: GPU-26e81ae2-11fd-9d7e-95b6-c186e5173007)
    GPU 0: NVIDIA H100 80GB HBM3 (UUID: GPU-e66a185a-b40c-81d9-d35d-19cab811df34)
    GPU 1: NVIDIA H100 80GB HBM3 (UUID: GPU-d23e5cf7-afd8-bec2-1487-9e27eeb6aae0)
    GPU 2: NVIDIA H100 80GB HBM3 (UUID: GPU-4dde1b05-ea5e-01e9-5c1e-e1c0d3b4b113)
    GPU 3: NVIDIA H100 80GB HBM3 (UUID: GPU-3a0d734a-6fb8-d841-a97f-d6846553ea7f)
    GPU 4: NVIDIA H100 80GB HBM3 (UUID: GPU-76fe0d37-08b2-a3a6-8ddf-55501426bc7c)
    GPU 5: NVIDIA H100 80GB HBM3 (UUID: GPU-9e0a41e1-b399-8934-01af-6198b749c02a)
    GPU 6: NVIDIA H100 80GB HBM3 (UUID: GPU-dddd09ee-c944-1098-9c4e-d96f8762ecb1)
    GPU 7: NVIDIA H100 80GB HBM3 (UUID: GPU-df52c109-0ac1-30cc-226b-85b1a8a6bc16)

## 自動化健康狀態檢查與復原

為確保節點的可靠性，訓練叢集會使用以下自動化檢查套件持續監控節點健康狀態。訓練叢集會在 Slurm prolog（工作開始前）與 epilog（工作完成後）期間執行健康狀態檢查。

### 健康狀態檢查套件

- GPU 健康狀態：執行詳細的個別 GPU 診斷，包括 `nvidia-smi`、`dcgmi` 與 `xid` 代碼監控。
- 磁碟用量：檢查關鍵分割區（`/`、`/mnt/localssd`、`/mnt/localdisk`）的磁碟用量是否過高，避免工作因空間不足而失敗。
- 網路健康狀態：驗證主要網路介面是否具有 IPv4 位址。若發現問題，會嘗試重設介面以自我修復。
- CPU 負載：監控系統的負載平均值，若超過預先定義的閾值會記錄警告。

### 故障復原程序

若檢查偵測到嚴重且無法復原的錯誤，Gemini Enterprise Agent Platform 訓練叢集會自動啟動故障復原程序。標準程序包括排空故障節點、將受影響的 Slurm 工作重新排入佇列，然後刪除並重新建立已排空的節點，使其恢復健康狀態。

這項自動化復原受以下條件約束：

- **重新啟動次數上限**：若受影響的 Slurm 工作已重新啟動達設定的次數，系統會略過復原程序。

- **GPU 使用率**：若節點上執行的工作未使用所有可用的 GPU，系統也會略過節點刪除與重新建立。在這種情況下，節點只會被排空，以防止新工作排程至該節點。

每項復原動作都會以韌性事件的形式記錄在您專案的日誌中。若要將這些事件對照節點的 Slurm 狀態繪製成圖表，請參閱[使用資訊主頁監控韌性事件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/monitor-resilience-dashboard.md.txt)。

## 手動管理故障運算節點

訓練叢集提供可用於手動回報與管理故障運算節點的 API，若自動化健康狀態檢查無法解決問題，這會特別有用。這些操作一次只能在一個節點上執行。

| 動作 | 說明 | 適用情況 |
|---|---|---|
| **刪除節點** | 從叢集中移除指定的故障節點。這是預設動作。 | 一般錯誤，或節點無回應且需要回收時。 |
| **將主機回報為故障** | 將底層實體主機回報為故障，觸發修復或遷移程序。 | 懷疑裝載 GPU 節點的實體機器發生硬體故障時。 |

### 動作 1：刪除故障節點

這項動作會刪除指定的節點。此操作的結果取決於 Slurm 將該節點歸類為「靜態」或「動態」：

- 靜態節點：若已刪除節點的索引小於節點集區的節點數量下限，系統會以相同名稱與規格重新建立一個新的運算節點。

- 動態節點：若已刪除節點的索引大於節點數量下限，只有在有待處理的工作負載已排程至該節點時，才會重新建立該節點。否則，系統會將其移除。


這些範例使用 `gcurl` 別名，這是與 API 端點互動時方便且經驗證的捷徑。下列指令會為 `curl` 建立別名，其中包含必要的授權標頭。  


```
alias gcurl='curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json"'
```

<br />

##### 刪除節點的 API 請求


若要刪除故障節點，請執行下列 POST 請求。`NODE_ID` 的格式應為 `CLUSTER_ID-NODEPOOL_ID-INDEX`。


```
  gcurl -X POST https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters/CLUSTER_ID:reportFaultyNodes -d '{"nodeActions": [{"nodeId": "NODE_ID"}]}'
  
```

<br />

##### 檢查操作狀態

您可以檢查操作狀態，監控 `reportFaultyNodes` 動作的結果。


```
  gcurl https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/operations/OPERATION_ID
  
```

<br />

### 動作 2：將主機回報為故障

> [!CAUTION]
> **Caution:** This is a pre-GA feature. Before reporting a host, thoroughly investigate the issue to identify the root cause. Only use this action if you have no other alternatives. Consult the report [faulty host documentation report](https://docs.cloud.google.com/ai-hypercomputer/docs/manage/report-faulty-host.md.txt) and the Google Cloud support team before proceeding.

若您懷疑發生硬體故障，可以將 GPU 節點的實體主機回報為故障。

- 支援的 VM：A3 Ultra 與 A4 High-GPU

- 節點狀態：呼叫 API 之前，目標節點必須處於 `RUNNING` 狀態。呼叫成功後，節點會轉換為 `REPAIRING` 狀態，並在主機修復完成或節點於新主機上重新建立後，返回 `RUNNING` 狀態。這是一項盡力而為的操作。

##### 必要條件：授予 IAM 角色


若要使用這項功能，您必須將 Compute Instance Admin (v1)（`roles/compute.instanceAdmin.v1`）角色授予 Agent Platform Service Agent。


```
  PROJECT_NUMBER=$(gcloud projects describe PROJECT_ID --format="value(projectNumber)")

  gcloud projects add-iam-policy-binding PROJECT_ID\
  --member="serviceAccount:service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.iam.gserviceaccount.com" \
  --role="roles/compute.instanceAdmin.v1"
  
```

<br />

##### 回報主機的 API 請求


執行下列 POST 請求，將底層主機回報為故障。執行此操作時，您必須為 `faultReasons` 提供一或多個觀察到的行為與說明。  


對於 `behavior` 欄位，您應使用下列其中一個值：

| 行為 | 說明 |
|---|---|
| `PERFORMANCE` | 與叢集中的其他 GPU 相比，附加至 VM 的 GPU 有效能問題，且您在日誌中未看到 XID 錯誤，Compute Engine 也未偵測到其他常見的故障模式，例如無訊息資料損毀。 |
| `SILENT_DATA_CORRUPTION` | 您在 VM 中看到資料損毀，但 VM 仍持續執行。這可能是 vCPU 缺陷、軟體錯誤或核心問題等因素所致。 |
| `UNRECOVERABLE_GPU_ERROR` | 您已確認發生帶有 XID 的無法復原 GPU 錯誤。 |
| `BEHAVIOR_UNSPECIFIED` | 您不確定 VM 的問題為何。 |


以下是 API 請求的範例。


```
gcurl -X POST \
  https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters/CLUSTER_ID:reportFaultyNodes \
  -d '{"nodeActions": [{"nodeId": "NODE_ID", "reportFaultyHost": {"faultReasons": [{"behavior": "BEHAVIOR_1", "description": "DESCRIPTION_1"}, {"behavior": "BEHAVIOR_2", "description": "DESCRIPTION_2"}]}}]}'
  
```

<br />

## 綜合運用

運用本頁詳述的自動化健康狀態檢查與手動控制項，您便能維持高度韌性的訓練環境。主動管理叢集的健康狀態，例如刪除故障節點或回報硬體問題，可確保最長的正常運作時間，並讓訓練工作順利完成。若遇到持續性或複雜的問題，請務必考慮諮詢 Google Cloud 支援團隊，以進行深入的診斷與協助。

## 後續步驟

為訓練叢集設定容錯能力，是建構完整、可投入生產的 MLOps 工作流程中的關鍵步驟。

- 監控並偵錯您的訓練工作：追蹤訓練工作的進度、資源使用率與健康狀態，包括如何判斷節點何時已復原，或工作何時因故障而重新啟動。
  - [使用資訊主頁監控韌性事件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/monitor-resilience-dashboard.md.txt)
  - [在 Gemini Enterprise Agent Platform 上監控訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/monitoring-metrics.md.txt)
- 使用 Gemini Enterprise Agent Platform Pipelines 協調您的韌性工作：在生產環境中，使用 Gemini Enterprise Agent Platform Pipelines 建立自動化、可重複的工作流程，將您的韌性訓練工作提交至叢集。
  - [瞭解如何在訓練叢集上協調工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/orchestration.md.txt)
- 管理並部署您的模型：韌性訓練工作完成後，使用 Gemini Enterprise Agent Platform Model Registry 為模型構件建立版本，再將模型部署至端點，以提供線上推論請求。
  - [Gemini Enterprise Agent Platform Model Registry 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/introduction.md.txt)
  - [將模型部署至端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)
