---
title: "協調編排"
original_title: "Orchestration"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/orchestration"
lastmod: "2026-11-20T00:25:38+00:00"
---

如果您對 Gemini Enterprise Agent Platform 訓練叢集感興趣，請聯絡您的業務代表以取得存取權。

Gemini Enterprise Agent Platform 訓練叢集使用 [Simple Linux Utility for Resource Management](https://slurm.schedmd.com/documentation.html)（Slurm）作為協調編排工具，用於管理和排程叢集上的工作。

Slurm 是一種廣泛使用的開放原始碼叢集管理和工作排程系統，以其可擴充性和容錯能力著稱。

## Slurm 的主要功能

- Slurm 會為特定工作分配一組計算節點，供其在特定期間內獨佔使用。這可確保工作能專用執行所需的資源，不受干擾。
- Slurm 提供一個框架，用於管理工作完整的生命週期———從提交、執行到監控與完成。這個系統專為處理跨一組已分配節點執行的平行工作而設計。
- Slurm 維護一個待處理工作佇列，並使用精密的優先順序引擎來仲裁計算資源的存取。這個系統會考量工作規模、使用者優先順序和等待時間等因素，確保整個叢集的資源利用公平且有效率。

## 基本叢集設定

在執行工作之前，您必須先定義 Slurm 叢集的基本結構。本節說明必要的設定，包括如何將計算節點組織成分區、指定專用的登入節點集區，以及為使用者設定共用主目錄。

### 分區

分區會將節點分組成邏輯集合，對於管理不同的機器類型或存取層級很有幫助。分區是以 `slurm_spec` 中 `partitions` 欄位內的清單形式定義。

每個分區物件都有下列必要欄位：

- `id`：分區的唯一識別碼。
- `node_pool_ids`：包含屬於這個分區的一個或多個節點集區 ID 的清單。

例如：

    "partitions": [
      {
        "id": "a4",
        "node_pool_ids": [ "a4" ]
      }
    ]

未指定 `--partition` 而提交的工作會在預設分區上執行。如要指定預設分區，請將 `slurm_spec` 中的 `default_partition_id` 設為其中一個分區的 `id`。如果不設定，則清單中的第一個分區為預設分區。

### 登入節點

登入節點集區提供專用節點，作為使用者與叢集互動的主要進入點。`login_node_pool_id` 欄位指定這個集區的唯一識別碼。

例如：

    "login_node_pool_id": "login"

### 主目錄儲存空間

`home_directory_storage` 欄位指定要掛載為叢集中所有節點上 `/home` 目錄的 Filestore 執行個體。這可為所有使用者提供共用且持久的主目錄。

這個值必須提供 Filestore 執行個體的完整資源名稱。

例如：

```json
"home_directory_storage": "projects/PROJECT_ID/locations/REGION-ZONE/instances/FILESTORE_INSTANCE_NAME"
```

### Slurm 控制器版本

選用的 `controller_version` 欄位指定叢集控制器節點使用的 Slurm 版本。支援的值為 `"26.05"` 和 `"25.05"`。如果不設定，新叢集預設會使用 `"26.05"`。建立叢集後，您無法變更 Slurm 控制器版本。

例如：

    "controller_version": "25.05"

## 進階 Slurm 設定

Gemini Enterprise Agent Platform 訓練叢集可讓您設定 `slurm.conf` 參數，並在叢集執行時加以變更。請參閱[Slurm 設定對應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster.md.txt#slurm-config-maps)。

### 計費、搶占與優先順序

每個叢集都已啟用 Slurm 計費，因此您可以追蹤每個工作的資源用量，例如 CPU 時間和記憶體。您也可以透過 `config` 強制執行計費限制、加權工作優先順序並啟用搶占，如[叢集規格範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/orchestration.md.txt#cluster-spec)所示。如需瞭解這些功能的運作方式，請參閱 Slurm 文件中有關[計費](https://slurm.schedmd.com/accounting.html)、[多因子優先順序外掛程式](https://slurm.schedmd.com/priority_multifactor.html)和[搶占](https://slurm.schedmd.com/preempt.html)的說明。

### Prolog 與 Epilog 指令碼

您可以使用下列欄位，設定自訂 Bash 指令碼在每個工作開始時（prolog）和結束時（epilog）自動執行：

- `prolog_bash_scripts`：字串清單，其中每個字串包含要在工作開始前執行的 Bash 指令碼完整內容。
- `epilog_bash_scripts`：字串清單，其中每個字串包含要在工作完成後執行的 Bash 指令碼完整內容。

這對於設定獨特的工作環境或執行自動清理工作很有幫助。

### 叢集規格範例

以下範例顯示用於建立訓練叢集的 JSON 設定。您可以根據自己的需求調整這個規格。

```bash
{
  // ... other cluster configurations ...
  "orchestratorSpec": {
    "slurmSpec": {
      "partitions": [
        {
          "id": "a4",
          "node_pool_ids": ["a4"]
        }
      ],
      "login_node_pool_id": "login",
      "home_directory_storage": "projects/PROJECT_ID/locations/REGION-ZONE/instances/FILESTORE_INSTANCE_ID",
      "config": {
        "AccountingStorageEnforce": "associations,limits,qos",
        "PriorityType": "priority/multifactor",
        "PriorityWeightAge": "1000",
        "PriorityWeightFairshare": "10000",
        "PreemptType": "preempt/partition_prio",
        "PreemptMode": "REQUEUE",
        "PreemptExemptTime": "00:10:00"
      },
      "prolog_bash_scripts": [
        "#!/bin/bash\necho 'First prolog script running'",
        "#!/bin/bash\necho 'Second prolog script running'"
      ],
      "epilog_bash_scripts": [
        "#!/bin/bash\necho 'Epilog script running'"
      ]
      // ... other Slurm settings ...
    }
  }
}
```

### 叢集管理與操作

**管理執行中的叢集**

使用您選取的計費與搶占設定建立叢集後，您可以使用 Slurm 的命令列工具來管理使用者帳戶並監控工作排程。

**使用 `sacctmgr` 進行帳戶管理**

`sacctmgr` 指令是管理 Slurm 資料庫中使用者與帳戶資訊的主要工具。例如，如要將新使用者新增至帳戶並授予其存取分區的權限，請執行下列指令：

    sudo sacctmgr add User Accounts=<account> Partition=<partition> <user>

如需 `sacctmgr` 選項的完整清單，請參閱官方 [Slurm 計費文件](https://slurm.schedmd.com/sacctmgr.html)。

**查看工作優先順序**

如要查看佇列中每個工作的優先順序組成，請使用 `sprio` 公用程式。這有助於瞭解某些工作排程在其他工作之前的原因。

詳情請參閱 [`sprio` 公用程式](https://slurm.schedmd.com/sprio.html)文件。

**搶占範例**

官方 Slurm 文件提供了幾種不同搶占策略的實際運作範例。您可以在 [Slurm 搶占](https://slurm.schedmd.com/preempt.html#example1)頁面中找到這些範例。

## 後續步驟

以下內容著重於機器學習生命週期的最後步驟：管理、部署及監控您訓練好的模型。

- 部署模型以進行推論：將訓練好的模型部署至 Gemini Enterprise Agent Platform 端點，以大規模提供線上推論請求。
  - [將模型部署至端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)
- 管理模型的生命週期：使用 Gemini Enterprise Agent Platform Model Registry，為模型建立版本、進行比較及管理。您可以設定管線，在訓練成功後自動註冊新模型。
  - [Gemini Enterprise Agent Platform Model Registry 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/introduction.md.txt)
- 監控管線執行與模型效能：
  - 管線監控：追蹤管線執行的執行圖、成品與效能，以除錯並最佳化您的協調編排。
    - [視覺化並分析管線結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/visualize-pipeline.md.txt)
  - Gemini Enterprise Agent Platform Model Monitoring：部署之後，設定監控以偵測模型預測效能的漂移與異常，有助於長期維持模型的準確度。
    - [Gemini Enterprise Agent Platform Model Monitoring 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview.md.txt)
- 最佳化成本並管理叢集生命週期：在使用自動化管線時，請考量執行頻率來管理叢集的生命週期。
  - 對於不常執行的作業，請在管線中加入最後一個步驟來[刪除叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/manage-cluster.md.txt#delete-a-cluster)，以節省成本。這通常涉及建立一個會呼叫刪除函式的[自訂管線元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-own-components.md.txt)。
  - 對於經常執行的作業，請讓叢集保持運作，以縮短工作啟動時間。
