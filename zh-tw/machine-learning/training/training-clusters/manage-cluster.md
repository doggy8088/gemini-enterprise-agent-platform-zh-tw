---
title: "管理叢集"
original_title: "Manage Cluster"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/manage-cluster"
lastmod: "2026-12-04T00:47:36+00:00"
---

如果您對 Gemini Enterprise Agent Platform 訓練叢集感興趣，請聯絡您的業務代表以取得存取權。

叢集部署完成後，您可以使用下列 Agent Platform API 端點變更或移除叢集：

- `Update`：修改現有叢集設定。
- `Delete`：永久移除叢集及其資源。

更新叢集僅能透過 Agent Platform API 進行。您可以透過 Agent Platform API 或 Google Cloud 控制台刪除叢集。

如需列出所有叢集或查看個別叢集的操作說明，請參閱
[查看叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/view-clusters.md.txt)。

## 驗證

    alias gcurl='curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json"'

## 更新叢集


`UPDATE_PAYLOAD` 會指定本機 JSON 檔案的路徑，該檔案定義您要更新成的完整 `ModelDevelopmentCluster`。


例如，若要更新
[僅使用 CPU 的叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster.md.txt#cpu-only-cluster)中某個集區的節點數量，請使用下列 JSON 酬載：

```json
{
  "display_name": "DISPLAY_NAME",
  "network": {
    "network": "projects/PROJECT_ID/global/networks/NETWORK",
    "subnetwork": "projects/PROJECT_ID/regions/REGION/subnetworks/SUBNETWORK"
  },
  "node_pools": [
    {
      "id": "cpu",
      "machine_spec": {
        "machine_type": "n2-standard-8"
      },
      "scaling_spec": {
        "min_node_count": UPDATED_MIN_NODE_COUNT,
        "max_node_count": UPDATED_MAX_NODE_COUNT
      },
      "zone": "ZONE",
      "enable_public_ips": true,
      "boot_disk": {
        "boot_disk_type": "pd-standard",
        "boot_disk_size_gb": 120
      }
    },
    {
      "id": "login",
      "machine_spec": {
        "machine_type": "n2-standard-8"
      },
      "scaling_spec": {
        "min_node_count": 1,
        "max_node_count": 1
      },
      "zone": "ZONE",
      "enable_public_ips": true,
      "boot_disk": {
        "boot_disk_type": "pd-standard",
        "boot_disk_size_gb": 120
      }
    }
  ],
  "orchestrator_spec": {
    "slurm_spec": {
      "home_directory_storage": "projects/PROJECT_ID/locations/ZONE/instances/FILESTORE",
      "partitions": [
        {
          "id": "cpu",
          "node_pool_ids": [
            "cpu"
          ]
        }
      ],
      "login_node_pool_id": "login"
    }
  }
}
```


```
gcurl -X PATCH -d @UPDATE_PAYLOAD https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters/CLUSTER_ID
```
**查詢參數**

- `updateMask`（字串，選用）：一個
  [FieldMask](https://protobuf.dev/reference/protobuf/google.protobuf/#field-mask)
  ，指定要更新的 Model Development 叢集資源欄位。只有 `updateMask` 中列出的欄位會變更。

  下列 `ModelDevelopmentCluster` 資源中的欄位可以在 `updateMask` 中指定：
  - `labels`
  - `resource_manager_tags`：變更標籤會取代叢集的運算節點，並重新建立其登入節點。請參閱[Resource Manager 標籤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster.md.txt#resource-manager-tags)。
  - `node_pools`
  - `orchestrator_spec.slurm_spec.partitions`
  - `orchestrator_spec.slurm_spec.default_partition_id`
  - `orchestrator_spec.slurm_spec.login_node_pool_id`
  - `orchestrator_spec.slurm_spec.prolog_bash_scripts`
  - `orchestrator_spec.slurm_spec.epilog_bash_scripts`
  - `orchestrator_spec.slurm_spec.config`
  - `orchestrator_spec.slurm_spec.scheduling` 與 `orchestrator_spec.slurm_spec.accounting`：`config` 會取代的舊版欄位。叢集只能使用其中一者。請參閱[更新 Slurm 設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/manage-cluster.md.txt#update-slurm-config-maps)。
  - `orchestrator_spec.slurm_spec.node_sets`
- `updateMode`（列舉，選用）：指定更新模式。可能的值如下：

  - `UPDATE_MODE_UNSPECIFIED`：預設值，視為 `USER_AND_SERVICE`。
  - `USER_ONLY`：僅套用請求中使用者指定的欄位變更。服務不會重新整理服務代管的欄位，例如啟動、prolog 或 epilog 指令碼。除非您自行設定 `node_image`，否則每個節點集區也會維持目前執行的映像檔，因此省略 `node_image` 的 `USER_ONLY` 更新不會重新建立您的節點。
  - `USER_AND_SERVICE`：套用使用者指定的欄位變更，並讓服務重新整理服務代管的欄位。

  我們建議使用 `USER_AND_SERVICE`，確保您的叢集保持最新狀態。

  <br />


下列指令會同時更新節點集區設定與 Slurm 分割區。

```
gcurl -X PATCH -d @update-payload.json \
'https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters/CLUSTER_ID?updateMask=orchestrator_spec.slurm_spec.partitions,node_pools&updateMode=USER_AND_SERVICE'
```
**重複欄位的重要注意事項**

對於重複欄位，例如 `node_pools`、`prolog_bash_scripts` 與 `epilog_bash_scripts`，API 僅支援完整取代操作。使用者必須在請求酬載中提供完整且符合預期的項目清單，才能完整取代現有清單。
**變更預設分割區**

若要在不重新傳送 `partitions` 的情況下變更預設分割區，請設定 `default_partition_id`，並在 `updateMask` 中僅指定 `orchestrator_spec.slurm_spec.default_partition_id`。移除或重新命名 `default_partition_id` 所指定分割區的更新會遭到拒絕。
**更新 Slurm 設定**

您可以在執行中的叢集上變更 Slurm 設定。套用這些設定不會重新啟動或排空任何節點：服務會重新產生 `slurm.conf` 並重新載入 Slurm 控制器，因此已排入佇列與執行中的工作不受影響。
由於底層相依性變更，節點在執行中的工作完成後重新啟動的風險始終存在。不過，使用 `USER_ONLY` 更新模式可將該風險降至最低。

新設定可能需要一點時間，才會在操作完成後顯示於 `scontrol show config` 中。

> [!CAUTION]
> **注意：**使用無效 Slurm 設定的更新可能成功，但會導致 Slurm 控制器無法啟動，使叢集上的 Slurm 指令失敗。請參閱[Slurm 設定對應表](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster.md.txt#slurm-config-maps)。

叢集範圍的設定以 `orchestrator_spec.slurm_spec.config` 命名，節點集區設定以 `orchestrator_spec.slurm_spec.node_sets` 命名，分割區設定則以 `orchestrator_spec.slurm_spec.partitions` 命名，該設定會連同每個分割區的成員資格一併攜帶其 `config`。每個對應表都會完整取代，如同前面所述的重複欄位。請傳送您想要的完整參數組合；遺漏的參數會遭到移除。若要清除對應表，請在 `updateMask` 中指明其路徑，並傳送空的對應表。

下列指令會為現有叢集開啟分割區優先順序搶占功能。

```
gcurl -X PATCH -d @update-payload.json \
'https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters/CLUSTER_ID?updateMask=orchestrator_spec.slurm_spec.config&updateMode=USER_ONLY'
```

其中 `update-payload.json` 的部分內容如下：

```json
{
  ...,
  "orchestrator_spec": {
    "slurm_spec": {
      ...,
      "config": {
        "PriorityType": "priority/multifactor",
        "PriorityWeightAge": "1000",
        "PreemptType": "preempt/partition_prio",
        "PreemptMode": "REQUEUE",
        "PreemptExemptTime": "1:01",
        "SchedulerParameters": "bf_continue,bf_window=1440"
      }
    }
  }
}
```

請在 `config` 中設定叢集範圍的參數，而非在 `scheduling` 與 `accounting` 中設定，因為 `config` 會取代後者。叢集只能使用其中一者；同時設定兩者的請求會遭到拒絕。

如果您呼叫 `PATCH` 時未提供 `updateMask`，服務會將您的整個酬載與目前叢集進行比對，因此省略這些設定的酬載會清除叢集已有的設定。請傳遞 `updateMask`，將更新範圍限定於您打算變更的欄位。您指明但未納入酬載的欄位會遭到清除。

若要將現有叢集從 `scheduling` 與 `accounting` 遷移至 `config`，請使用 `slurm.conf` 名稱在 `config` 中傳送每個設定，例如 `AccountingStorageEnforce` 或 `PriorityWeightQOS`，不要在酬載中納入 `scheduling` 與 `accounting`，並在 `updateMask` 中指明三者，以便清除較舊的欄位。此後，僅使用 `orchestrator_spec.slurm_spec.config` 的 `updateMask` 就已足夠。
**節點映像檔選擇**

由於 `node_pools` 會完整取代，更新酬載中省略 `node_image` 的節點集區，會解析為其機器類型的目前預設映像檔。該預設值會隨時間推進，因此省略 `node_image` 會將節點集區移至最新的可用映像檔，而這通常是您想要的結果：它會取得驅動程式、安全性與錯誤修正。

> [!CAUTION]
> **注意：**將節點集區移至不同的映像檔會重新建立其節點。集區中的運算節點會遭到排空並更換，登入節點則會重新建立，這會終止作用中的 SSH 工作階段，並捨棄儲存在登入節點開機磁碟上的資料。由於映像檔會在每次 `USER_AND_SERVICE` 更新時解析，因此一旦有較新的預設映像檔可用，即使只是編輯標籤這類無關的變更，也足以觸發此行為。若要在套用變更時，不讓任何節點集區離開其目前的映像檔，請使用 `updateMode=USER_ONLY`。

若要在多次更新中讓節點集區維持使用特定映像檔，請將 `node_image` 設為該映像檔（例如
`projects/IMAGE_PROJECT/global/images/IMAGE`）。如果您是從 `Get` 讀取目前值再傳回，請注意，從未更新過的叢集會回報空的 `node_image`，除非在建立叢集時已設定 `node_image`。
**更新後行為與叢集狀態**

成功的請求會傳回長時間執行操作（LRO）。接著，您可以使用下列指令監控此操作的狀態：

```
gcurl https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/operations/OPERATION_ID
```
更新操作成功完成後，大多數修改會立即生效（或在 15 秒 Slurm 同步時間內生效），無須進一步操作。只有對底層叢集運算基礎架構的變更（包括修改儲存空間來源與啟動指令碼）才需要重新建立資源。

<br />

## 刪除叢集


```
  gcurl -X DELETE https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters/CLUSTER_ID
  
```

<br />

此指令成功時會傳回長時間執行操作，接著您可以使用 `operations describe` 指令監控該操作。

```
gcurl https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/operations/OPERATION_ID
```

## 後續步驟

管理 Gemini Enterprise Agent Platform 訓練叢集可讓您最佳化其使用方式、將其整合至自動化工作流程，並為已訓練模型的部署做好準備。

- 使用 Gemini Enterprise Agent Platform Pipelines 協調您的訓練：使用以受管叢集為目標的管線，自動化從資料準備到模型註冊的整個訓練工作生命週期。
  - [瞭解如何在訓練叢集上協調工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/orchestration.md.txt)
- 監控並偵錯您的訓練工作：追蹤進度與資源用量，並找出在叢集上執行的分散式訓練工作問題。
  - [在 Gemini Enterprise Agent Platform 上監控訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/monitoring-metrics.md.txt)
- 部署模型以進行推論：模型經過訓練與註冊後，請將其部署至 Gemini Enterprise Agent Platform 端點，以大規模提供線上推論請求。
  - [將模型部署至端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)
- 最佳化成本：定期檢查叢集使用率，並在叢集未積極使用時刪除叢集，以盡量減少預留硬體的計費。
