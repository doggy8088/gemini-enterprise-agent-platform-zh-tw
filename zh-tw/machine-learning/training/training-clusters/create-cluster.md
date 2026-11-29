---
title: "建立叢集"
original_title: "Create Cluster"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster"
lastmod: "2026-11-26T12:19:44+00:00"
---

如果您對 Gemini Enterprise Agent Platform 訓練叢集感興趣，請聯絡您的業務代表以取得存取權。

本頁提供以 API 直接驅動的方式建立及管理訓練叢集。您將瞭解如何在 JSON 檔案中定義叢集的完整設定，包括登入節點、A4 等高效能 GPU 分割區，以及 Slurm 協調器設定；此外也說明如何使用 curl 與 REST API 呼叫來部署這項設定，建立叢集並透過 `GET`、`LIST`、`UPDATE` 與 `DELETE` 操作管理其生命週期。

## 定義叢集設定

建立 JSON 檔案，定義訓練叢集的完整設定。

如果您的組織政策禁止在運算執行個體上使用公開 IP 位址，請使用 `enable_public_ips: false` 參數部署訓練叢集，並利用 Cloud NAT 進行網際網路輸出。

佈建訓練叢集的第一步，是在 JSON 檔案中定義其完整設定。此檔案是叢集的藍圖，指定從名稱與網路設定到登入節點與工作節點硬體等所有內容。

以下章節提供數個完整的 JSON 設定檔，做為各種常見用途的實用範本。請參閱這份清單，找出最符合您需求的範例，並以此為起點。

- [僅使用 Filestore 的 GPU](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster.md.txt#gpu-filestore-only)：
  適用於一般用途 GPU 訓練的標準設定。

- [使用 Filestore 與 Managed Lustre 的 GPU](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster.md.txt#gpu-filestore-lustre)：
  適用於 I/O 密集型工作的進階設定。

- [使用啟動指令碼的 GPU](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster.md.txt#gpu-startup)：
  示範如何在節點啟動時執行自訂指令。

- [僅使用 CPU 的叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster.md.txt#cpu-only-cluster)：
  僅使用 CPU 資源的基本設定。

- [進階 Slurm 設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster.md.txt#slurm-config-maps-example)：
  示範在叢集、分割區或節點集區範圍內設定 `slurm.conf` 參數，以及執行 prolog 與 epilog 指令碼。

每個範例後面都附有該特定設定中所用關鍵參數的詳細說明。

### 僅使用 Filestore 的 GPU

這是標準設定。它提供一個做為叢集 `/home` 目錄的 Filestore 執行個體，適合一般用途與儲存使用者資料。


以下範例顯示 `gpu-filestore.json` 的內容。此規格會建立一個含有 GPU 分割區的叢集。您可以將它用做範本，並修改 `machineType` 或 `nodeCount` 等值以符合需求。


如需參數清單，請參閱[參數參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster.md.txt#param-reference)。


```json
 {
  "display_name": "DISPLAY_NAME",
  "network": {
    "network": "projects/PROJECT_ID/global/networks/NETWORK",
    "subnetwork": "projects/PROJECT_ID/regions/REGION/subnetworks/SUBNETWORK"
  },
  "node_pools": [
    {
      "id": "login",
      "machine_spec": {
        "machine_type": "n2-standard-8"
      },
      "scaling_spec": {
        "min_node_count": MIN_NODE_COUNT,
        "max_node_count": MAX_NODE_COUNT
      },
      "enable_public_ips": true,
      "zone": "ZONE",
      "boot_disk": {
        "boot_disk_type": "pd-standard",
        "boot_disk_size_gb": 200
      },
      "labels": { "example-key": "example-value" }
    },
    {
      "id": "a4",
      "machine_spec": {
        "machine_type": "a4-highgpu-8g",
        "accelerator_type": "NVIDIA_B200",
        "accelerator_count": 8,
        "reservation_affinity": {
          "reservationAffinityType": "RESERVATION_AFFINITY_TYPE",
          "key": "compute.googleapis.com/reservation-name",
          "values": [
            "projects/PROJECT_ID/zones/ZONE/reservations/RESERVATION_NAME"
          ]
        }
      },
      "provisioning_model": "RESERVATION",
      "scaling_spec": {
        "min_node_count": MIN_NODE_COUNT,
        "max_node_count": MAX_NODE_COUNT
      },
      "enable_public_ips": true,
      "zone": "ZONE",
      "boot_disk": {
        "boot_disk_type": "hyperdisk-balanced",
        "boot_disk_size_gb": 200
      },
      "labels": { "example-key": "example-value" }
    }
  ],
  "orchestrator_spec": {
    "slurm_spec": {
      "home_directory_storage": "projects/PROJECT_ID/locations/ZONE/instances/FILESTORE",
      "partitions": [
        {
          "id": "a4",
          "node_pool_ids": [
            "a4"
          ]
        }
      ],
      "login_node_pool_id": "login"
    }
  }
}
```

<br />

### 使用 Filestore 與 Managed Lustre 的 GPU


這項進階設定除了標準 Filestore 執行個體之外，還包含高效能 Lustre 檔案系統。如果您的訓練工作需要高速存取大型資料集，請選擇這個選項。


如需參數清單，請參閱[參數參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster.md.txt#param-reference)。


```json
{
  "display_name": "DISPLAY_NAME",
  "network": {
    "network": "projects/PROJECT_ID/global/networks/NETWORK",
    "subnetwork": "projects/PROJECT_ID/regions/REGION/subnetworks/SUBNETWORK"
  },
  "node_pools": [
    {
      "id": "login",
      "machine_spec": {
        "machine_type": "n2-standard-8"
      },
      "scaling_spec": {
        "min_node_count": MIN_NODE_COUNT,
        "max_node_count": MAX_NODE_COUNT
      },
      "enable_public_ips": true,
      "zone": "ZONE",
      "boot_disk": {
        "boot_disk_type": "pd-standard",
        "boot_disk_size_gb": 200
      },
      "lustres": [
        "projects/PROJECT_ID/locations/ZONE/instances/LUSTRE"
      ]
    },
    {
      "id": "a4",
      "machine_spec": {
        "machine_type": "a4-highgpu-8g",
        "accelerator_type": "NVIDIA_B200",
        "accelerator_count": 8,
        "reservation_affinity": {
          "reservationAffinityType": "RESERVATION_AFFINITY_TYPE",
          "key": "compute.googleapis.com/reservation-name",
          "values": [
            "projects/PROJECT_ID/zones/ZONE/reservations/RESERVATION_NAME"
          ]
        }
      },
      "provisioning_model": "RESERVATION",
      "scaling_spec": {
        "min_node_count": MIN_NODE_COUNT,
        "max_node_count": MAX_NODE_COUNT
      },
      "enable_public_ips": true,
      "zone": "ZONE",
      "boot_disk": {
        "boot_disk_type": "hyperdisk-balanced",
        "boot_disk_size_gb": 200
      },
      "lustres": [
        "projects/PROJECT_ID/locations/ZONE/instances/LUSTRE"
      ]
    }
  ],
  "orchestrator_spec": {
    "slurm_spec": {
      "home_directory_storage": "projects/PROJECT_ID/locations/ZONE/instances/FILESTORE",
      "partitions": [
        {
          "id": "a4",
          "node_pool_ids": [
            "a4"
          ]
        }
      ],
      "login_node_pool_id": "login"
    }
  }
}
  
```

<br />

### 使用啟動指令碼的 GPU

這個範例示範如何將自訂指令碼新增至節點集區。此指令碼會在該集區中所有節點啟動時執行。若要進行這項設定，請在節點集區的定義中加入相關欄位，以及一般設定。如需參數與其說明的清單，請參閱[參數參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster.md.txt#param-reference)。

```json
{
  "display_name": "DISPLAY_NAME",
  "network": {
    "network": "projects/PROJECT_ID/global/networks/NETWORK",
    "subnetwork": "projects/PROJECT_ID/regions/REGION/subnetworks/SUBNETWORK"
  },
  "node_pools": [
    {
      "id": "login",
      "machine_spec": {
        "machine_type": "n2-standard-8"
      },
      "scaling_spec": {
        "min_node_count": MIN_NODE_COUNT,
        "max_node_count": MAX_NODE_COUNT
      },
      "enable_public_ips": true,
      "zone": "ZONE",
      "boot_disk": {
        "boot_disk_type": "pd-standard",
        "boot_disk_size_gb": 200
      },
      "startup_script" : "#Example script\nsudo mkdir -p /data\necho 'Script Finished'\n"
    },
    {
      "id": "a4",
      "machine_spec": {
        "machine_type": "a4-highgpu-8g",
        "accelerator_type": "NVIDIA_B200",
        "accelerator_count": 8,
        "reservation_affinity": {
          "reservationAffinityType": "RESERVATION_AFFINITY_TYPE",
          "key": "compute.googleapis.com/reservation-name",
          "values": [
            "projects/PROJECT_ID/zones/ZONE/reservations/RESERVATION_NAME"
          ]
        }
      },
      "provisioning_model": "PROVISIONING_MODEL",
      "scaling_spec": {
        "min_node_count": MIN_NODE_COUNT,
        "max_node_count": MAX_NODE_COUNT
      },
      "enable_public_ips": true,
      "zone": "ZONE",
      "boot_disk": {
        "boot_disk_type": "hyperdisk-balanced",
        "boot_disk_size_gb": 200
      },
      "startup_script" : "#Example script\nsudo mkdir -p /data\necho 'Script Finished'\n"
    }
  ],
  "orchestrator_spec": {
    "slurm_spec": {
      "home_directory_storage": "projects/PROJECT_ID/locations/ZONE/instances/FILESTORE",
      "partitions": [
        {
          "id": "a4",
          "node_pool_ids": [
            "a4"
          ]
        }
      ],
      "login_node_pool_id": "login"
    }
  }
}
```

### 僅使用 CPU 的叢集


若要佈建訓練叢集環境，您必須先在 JSON 檔案中定義其完整設定。此檔案是叢集的藍圖，指定從名稱與網路設定到登入節點與工作節點硬體等所有內容。


如需參數清單，請參閱[參數參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster.md.txt#param-reference)。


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
        "min_node_count": MIN_NODE_COUNT,
        "max_node_count": MAX_NODE_COUNT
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
        "min_node_count": MIN_NODE_COUNT,
        "max_node_count": MAX_NODE_COUNT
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

<br />

### 進階 Slurm 設定


這個範例透過按名稱設定 `slurm.conf` 參數，以及執行 prolog 與 epilog 指令碼以進行自動化工作設定與清理，讓您精細控制 Slurm。參數可以在叢集範圍內、單一分割區或單一節點集區設定。


有三個設定對應表，分別對應每個 `slurm.conf` 記錄：

- Slurm 規格上的 `config`，適用於叢集範圍的設定
- 分割區上的 `config`
- 節點集區的 `node_sets` 項目


如需參數名稱、值與哪些參數遭到拒絕的規則，請參閱
[Slurm 設定對應表](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster.md.txt#slurm-config-maps)。


您不必在建立時就決定這些設定。所有三個對應表都可以在執行中的叢集上變更，無須重新啟動節點或中斷已排入佇列的工作。請參閱
[更新 Slurm 設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/manage-cluster.md.txt#update-slurm-config-maps)。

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
        "min_node_count": MIN_NODE_COUNT,
        "max_node_count": MAX_NODE_COUNT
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
        "min_node_count": MIN_NODE_COUNT,
        "max_node_count": MAX_NODE_COUNT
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
      "config": {
        "PriorityType": "priority/multifactor",
        "PriorityWeightAge": "1000",
        "PriorityWeightFairshare": "10000",
        "PreemptType": "preempt/partition_prio",
        "PreemptMode": "SUSPEND,GANG",
        "SchedulerParameters": "bf_continue,bf_window=1440,bf_resolution=600",
        "AccountingStorageEnforce": "limits,qos"
      },
      "prolog_bash_scripts": [
        "#!/bin/bash\necho 'Prolog script running'"
      ],
      "epilog_bash_scripts": [
        "#!/bin/bash\necho 'Epilog script running'"
      ],
      "partitions": [
        {
          "id": "cpu",
          "node_pool_ids": [
            "cpu"
          ],
          "config": {
            "MaxTime": "4-00:00:00",
            "DefMemPerCPU": "4096",
            "PriorityTier": "20"
          }
        }
      ],
      "node_sets": [
        {
          "node_pool_id": "cpu",
          "config": {
            "Weight": "10",
            "Features": "cpu,spot"
          }
        }
      ],
      "login_node_pool_id": "login"
    }
  }
}
```


叢集範圍的對應表設定了多因素優先順序、分割區優先順序搶占與 `SchedulerParameters`，其中 `bf_continue` 項目展示了複合形式：不帶值的項目會開啟一個旗標，項目之間以半形逗號分隔。分割區對應表僅限制 `cpu` 分割區的工作執行時間上限與預設記憶體，而 `node_sets` 項目則為該集區的節點加上標籤，讓工作可以透過 `--constraint` 選取這些節點。

#### 在分割區中使用自己的 QoS


分割區的 `AllowQos`、`DenyQos` 與 `QOS` 參數必須指定叢集 Slurm 計費資料庫中已存在的 QoS。新叢集只有 `normal` QoS。如果分割區指定的 QoS 不存在，Slurm 控制器便無法啟動，且 `sinfo` 等 Slurm 指令會失敗。


若要在分割區中使用自己的 QoS，請依下列步驟操作：

1. 建立叢集時，不要在分割區 `config` 中加入 `AllowQos`、`DenyQos` 或 `QOS`，或僅將其設為 `normal`。
2. 叢集開始執行後，連線至登入節點，並使用 `sacctmgr` 建立 QoS。例如，下列指令會建立一個高優先順序 QoS，以及一個限制每位使用者可使用的工作數量與 GPU 數量的 QoS：

   ```bash
   sudo sacctmgr add qos high Priority=100
   sudo sacctmgr add qos gpulimits MaxJobsPerUser=4 MaxTRESPerUser=gres/gpu=8
   ```
   如需更多關於帳戶與 QoS 的資訊，請參閱[管理共用 Slurm 叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/manage-shared-slurm-cluster.md.txt)。
3. 透過叢集更新，將 QoS 新增至分割區 `config`，例如 `"AllowQos": "high,normal"` 與 `"QOS": "gpulimits"`。請參閱[更新 Slurm 設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/manage-cluster.md.txt#update-slurm-config-maps)。

叢集在 JSON 檔案中定義完成後，請使用下列 REST API 指令部署及管理叢集。這些範例使用 `gcurl` 別名，這是與 API 端點互動時方便且經驗證的捷徑。這些指令涵蓋完整生命週期，從最初部署叢集，到更新叢集、取得叢集狀態、列出所有叢集，最終刪除叢集。

## 驗證

    alias gcurl='curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json"'

## 建立 JSON 檔案

建立 JSON 檔案（例如 `@cpu-cluster.json`），指定模型訓練叢集的設定。

## 部署叢集

建立 JSON 設定檔後，您可以使用 REST API 部署叢集。

### 設定環境變數

在執行指令之前，請設定下列環境變數。這樣可以讓 API 指令更簡潔、更容易管理。

- <var translate="no">PROJECT_ID</var>：將建立叢集的 Google Cloud 專案 ID。
- <var translate="no">REGION</var>：叢集及其資源所在的 Google Cloud 區域。
- <var translate="no">ZONE</var>：將佈建叢集資源的 Google Cloud 可用區。
- <var translate="no">CLUSTER_ID</var>：訓練叢集的專屬識別碼，同時也會用做相關資源命名前置詞。

### 執行建立指令


現在，執行下列 gcurl 指令。它會使用 JSON 檔案（在此範例中為 `cpu-cluster.json`）做為請求主體，並使用您剛才設定的環境變數來建構 API 端點與查詢參數。

```
  gcurl -X POST -d @cpu-cluster.json https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters?model_development_cluster_id=CLUSTER_ID
    
```

部署開始後，系統會產生一個操作 ID。請務必複製此 ID。您在下一步驗證叢集時會需要它。

```
  gcurl -X POST -d @cpu-cluster.json https://us-central1-aiplatform.googleapis.com/v1beta1/projects/managedtraining-project/locations/us-central1/modelDevelopmentClusters?model_development_cluster_id=training
  {
      "name": "projects/1059558423163/locations/us-central1/operations/2995239222190800896",
      "metadata": {
      "@type": "type.googleapis.com/google.cloud.aiplatform.v1beta1.CreateModelDevelopmentClusterOperationMetadata",
      "genericMetadata": {
        "createTime": "2025-10-24T14:16:59.233332Z",
        "updateTime": "2025-10-24T14:16:59.233332Z"
      },
      "progressMessage": "Create Model Development Cluster request received, provisioning..."
  }
    
```

## 驗證叢集部署

使用部署叢集時提供的操作 ID，追蹤部署進度。例如，`2995239222190800896` 是前面引用的範例中的操作 ID。


```
    gcurl https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/operations/OPERATION_ID
    
```

<br />

## 總結

使用 `gcurl` POST 指令提交叢集設定，會啟動叢集的佈建程序，這是一項非同步的長時間執行操作。API 會立即傳回包含 `Operation ID` 的回應。請務必儲存此 ID，因為在後續步驟中，您會使用它來監控部署進度、確認叢集已成功建立，以及管理其生命週期。

## 參數參考資料

以下清單說明設定範例中使用的所有參數。這些參數會依其所設定的資源，分成邏輯群組。

### 一般與網路設定

- <var translate="no">DISPLAY_NAME</var>：訓練叢集的專屬名稱。此字串只能包含小寫英數字元，必須以字母開頭，且長度上限為 10 個字元。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">REGION</var>：叢集及其資源所在的 Google Cloud 區域。
- <var translate="no">NETWORK</var>：叢集資源要使用的虛擬私有雲網路。
- <var translate="no">ZONE</var>：叢集及其資源所在的 Google Cloud 可用區。
- <var translate="no">SUBNETWORK</var>：叢集資源要使用的子網路。

### 節點集區設定

下列參數用於定義登入節點與工作節點的節點集區。

#### 通用節點集區設定

- <var translate="no">ID</var>：叢集中節點集區的專屬識別碼（例如「`login`」、「`a4`」、「`cpu`」）。
- <var translate="no">PROVISIONING_MODEL</var>：工作節點的佈建模式（例如 `ON_DEMAND`、`SPOT`、`RESERVATION`、`FLEX_START`）。
- <var translate="no">MACHINE_TYPE</var>：工作節點的機器類型（例如 `a3-highgpu-8g`、`a3-megagpu-8g`、`a3-ultragpu-8g`、`a4-highgpu-8g`）。如需支援的機器類型完整清單，請參閱[運算資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/compute-resources.md.txt)。
- <var translate="no">MIN_NODE_COUNT</var>：`MIN_NODE_COUNT` 必須與 `MAX_NODE_COUNT` 相同。
- <var translate="no">MAX_NODE_COUNT</var>：對於登入節點集區，`MAX_NODE_COUNT` 必須與 `MIN_NODE_COUNT` 相同。
- <var translate="no">ENABLE_PUBLIC_IPS</var>：布林值（`true` 或 `false`），用於決定登入節點是否具有公開 IP 位址。
- <var translate="no">BOOT_DISK_TYPE</var>：登入節點的開機磁碟類型（例如 `pd-standard`、`pd-ssd`）。
- <var translate="no">BOOT_DISK_SIZE_GB</var>：登入節點的開機磁碟大小（以 GB 為單位）。
- <var translate="no">LABELS</var>：一組用於標記節點集區的鍵/值組合。
- <var translate="no">NODE_IMAGE</var>（對應於 `node_pools` 物件內的 `node_image`）：節點集區節點開機時使用的 VM 映像檔，以完整映像檔或映像檔系列資源路徑表示（例如 `projects/IMAGE_PROJECT/global/images/IMAGE` 或 `projects/IMAGE_PROJECT/global/images/family/IMAGE_FAMILY
  `）。如果省略，節點集區會使用其機器類型的目前預設映像檔，該預設值會隨時間推進。請設定此參數，讓節點集區維持使用特定映像檔。變更節點集區的映像檔會重新建立其節點。

#### 額外儲存空間設定

- <var translate="no">FILESTORES</var>（對應於 `node_pools` 物件內的 `filestores`）：要在節點集區上掛接的既有 Filestore 執行個體清單，供共用檔案存取使用。
- <var translate="no">LUSTRES</var>（對應於 `node_pools` 物件內的 `lustres`）：要在節點集區上掛接的既有 Lustre 執行個體清單，供高效能檔案存取使用。

### 工作節點專屬設定

- <var translate="no">ACCELERATOR_TYPE</var>：要附加至工作節點的對應 GPU 加速器。支援的值如下：
  - `NVIDIA_H100_80GB`
  - `NVIDIA_H100_MEGA_80GB`
  - `NVIDIA_H200_141GB`
  - `NVIDIA_B200`
- <var translate="no">ACCELERATOR_COUNT</var>：要附加至每個工作節點的加速器數量。
- <var translate="no">RESERVATION_AFFINITY_TYPE</var>（對應於 `machine_spec.reservation_affinity.reservationAffinityType`）：節點集區的預留親和性。此參數必須為 `SPECIFIC_RESERVATION`，這是唯一支援的值。使用 `SPECIFIC_RESERVATION` 時，您必須在 `machine_spec.reservation_affinity.values` 中指定預留。
- <var translate="no">RESERVATION_NAME</var>：節點集區要使用的預留名稱。此名稱用於 `machine_spec.reservation_affinity.values` 中提供的完整預留資源名稱，例如 `projects/PROJECT_ID/zones/ZONE/reservations/RESERVATION_NAME`。當 <var translate="no">RESERVATION_AFFINITY_TYPE</var> 為 `SPECIFIC_RESERVATION` 時，必須提供預留。

### 協調器與儲存空間設定

這些欄位定義於 JSON 檔案的 `orchestrator_spec.slurm_spec` 區塊內。

#### 核心 Slurm 與儲存空間設定

- <var translate="no">HOME_DIRECTORY_STORAGE</var>（對應於 `home_directory_storage`）：要掛接為 `/home` 目錄的既有 Filestore 執行個體的完整資源名稱。
- <var translate="no">LOGIN_NODE_POOL_ID</var>（對應於 `login_node_pool_id`）：應做為登入節點使用的節點集區 ID。
- `partitions`：分割區物件的清單，其中每個物件都需要一個 `id` 與一份 `node_pool_ids` 清單。
- `default_partition_id`（選用）：未明確指定分割區時（例如執行 `sbatch` 時未使用 `--partition` 旗標），用於執行 Slurm 工作的分割區 `id`。若未設定，分割區清單中的第一個分割區會成為預設分割區，因此重新排列清單會變更預設分割區。
- `controller_version`（選用）：控制器節點使用的 Slurm 版本。支援的值為 `"26.05"` 與 `"25.05"`。若未設定，叢集預設會使用 `"26.05"` 版本。建立叢集後，您無法變更 Slurm 控制器版本。

#### 進階 Slurm 設定

- `prolog_bash_scripts`：字串清單，其中每個字串包含要在工作開始前執行的 Bash 指令碼完整內容。
- `epilog_bash_scripts`：字串清單，其中每個字串包含要在工作完成後執行的 Bash 指令碼完整內容。
- `config`、`partitions[].config` 與 `node_sets`：按名稱設定的 Slurm 參數。請參閱[Slurm 設定對應表](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster.md.txt#slurm-config-maps)。
- `scheduling` 與 `accounting`：已取代。這兩個物件提供一組固定的優先順序、搶占與計費參數，每個參數都可以在叢集範圍的 `config` 對應表中改以名稱設定（例如 `priority_type` 對應 `"PriorityType"`、`preempt_mode` 對應 `"PreemptMode"` 等）。使用這些參數的叢集仍可繼續使用，但新叢集應使用 `config`，它支援比這個子集多得多的 `slurm.conf` 參數。

#### Slurm 設定對應表

Slurm 參數是按名稱設定，位於三個對應表中，每個對應表對應一個 `slurm.conf` 記錄：

- `config`：叢集範圍的設定，以全域 `Key=Value` 行寫入。
- `partitions[].config`：單一分割區的設定，以額外鍵值組寫入該分割區的 `PartitionName=` 行。
- `node_sets`：物件清單，每個物件包含一個 `node_pool_id` 與一個 `config` 對應表。這些設定以額外鍵值組寫入該節點集區節點的 `NodeName=` 行。每個節點集區最多一個項目，且該集區必須是叢集的運算集區，而非登入集區。

在以上三者中，索引鍵是 Slurm 參數名稱，依
[SchedMD 文件](https://slurm.schedmd.com/slurm.conf.html)所載，不區分大小寫且忽略底線，因此 `DefMemPerCPU`、`defmempercpu` 與 `def_mem_per_cpu` 都代表相同的參數。值的寫法與 `slurm.conf` 相同，包括以半形逗號分隔的清單，例如 `"PreemptMode": "SUSPEND,GANG"`，以及複合值，例如 `"SchedulerParameters": "bf_window=1440,bf_resolution=600"`。

每個對應表僅支援適用於其記錄的部分 `slurm.conf` 參數，而非全部參數。如果您需要的參數不受支援，請聯絡您的 Gemini Enterprise Agent Platform 訓練叢集聯絡窗口。

若在您設定的範圍內不支援某個參數，或某個參數的值不合法，系統會在您發出請求時拒絕，並在錯誤中指明該參數。不會有任何內容遭到無訊息捨棄。基於特定原因，有些參數遭到拒絕：

- 服務會管理節點健康狀態檢查與工作重新排入佇列，因此無法設定 `HealthCheckProgram`、`HealthCheckInterval`、`HealthCheckNodeState` 與 `RequeueExit`。
- `Prolog` 與 `Epilog` 改為透過 `prolog_bash_scripts` 與 `epilog_bash_scripts` 設定。
- `slurmdbd.conf` 參數（例如 `StorageHost` 與 `PurgeJobAfter`）無法設定：計費資料庫由服務管理。
- 在分割區範圍內，`Default` 遭到拒絕。預設分割區是叢集範圍的選擇，請使用 `default_partition_id` 設定。

> [!WARNING]
> **警告：**服務只會逐一驗證每個參數，而不會驗證產生的 `slurm.conf` 整體是否有效。有些被接受的設定會導致 Slurm 控制器無法啟動，例如 `"PreemptType": "preempt/none"` 搭配 `"PreemptMode": "SUSPEND,GANG"`，或分割區 `AllowQos` 指定了叢集未定義的 QoS。建立或更新操作仍可能回報成功，但 `sinfo` 與 `scontrol` 等 Slurm 指令接著會失敗。請對照您叢集 Slurm 版本的 [slurm.conf 參考資料](https://slurm.schedmd.com/slurm.conf.html)檢查設定。如果 Slurm 指令在建立或更新後失敗，請聯絡您的 Gemini Enterprise Agent Platform 訓練叢集聯絡窗口，對方可以找出導致失敗的設定。

> [!NOTE]
> **注意：**叢集範圍的 `config` 對應表會取代 `scheduling` 與 `accounting` 欄位，因此叢集只能使用其中一者，同時設定兩者的請求會遭到拒絕。請注意，每個值都是 `slurm.conf` 的字面文字，因此數字會寫成字串：`"priority_weight_age": 1000` 會變成 `"PriorityWeightAge": "1000"`。分割區範圍與節點範圍的對應表不受影響：它們描述不同的 `slurm.conf` 記錄，可以與這些欄位搭配使用。

### Resource Manager 標籤

選用的叢集層級 `resource_manager_tags` 對應表會將
[標籤](https://docs.cloud.google.com/resource-manager/docs/tags/tags-overview.md.txt)繫結至叢集建立的每台 VM，包括登入節點與工作節點。節點遭到更換、重新建立映像檔或調整規模時，標籤仍會保留在 VM 上。請使用這些標籤，將 IAM 條件與防火牆政策限定於叢集的 VM。

對應表中的標籤使用下列格式與限制：

- 索引鍵使用數字格式 `tagKeys/TAG_KEY_ID` 或具命名空間的格式 `ORG_OR_PROJECT_ID/TAG_KEY_SHORT_NAME`。
- 值使用數字索引鍵對應的 `tagValues/TAG_VALUE_ID` 格式，或具命名空間索引鍵對應的 `TAG_VALUE_SHORT_NAME` 格式。
- 一個叢集最多可以有 48 個標籤。
- 標籤僅適用於叢集建立的 VM，不適用於您附加的網路或儲存空間。

以下範例使用數字索引鍵設定一個標籤，並使用具命名空間的索引鍵設定一個標籤：

```json
"resource_manager_tags": {
  "tagKeys/TAG_KEY_ID": "tagValues/TAG_VALUE_ID",
  "PROJECT_ID/env": "prod"
}
```

若要設定或變更標籤，您需要下列項目：

- 每個標籤值的 `resourcemanager.tagValueBindings.create` 權限，例如透過 Tag User 角色（`roles/resourcemanager.tagUser`）取得。
- 叢集專案的 `compute.instances.createTagBinding` 權限。
- 以 Google APIs 服務代理 `PROJECT_NUMBER@cloudservices.gserviceaccount.com` 身分執行的受管執行個體群組會建立登入節點。請將此服務代理在每個標籤值上授予 Tag User 角色，並在專案上授予包含 `compute.instances.createTagBinding` 的角色，例如 Compute Instance Admin (v1)（`roles/compute.instanceAdmin.v1`）。

變更現有叢集的 `resource_manager_tags` 會更換其運算節點，並重新建立其登入節點。

### 執行階段設定

這些欄位定義於 JSON 檔案的 `runtime_spec` 區塊內。

- `service_account`：附加至叢集節點的服務帳戶。若未指定，系統會使用 [Compute Engine 預設服務帳戶](https://docs.cloud.google.com/compute/docs/access/service-accounts.md.txt#default_service_account)。建立叢集後，無法更新此欄位。

> [!CAUTION]
> **注意：**將 `service_account` 留空，會附加 Compute Engine 預設服務帳戶，該帳戶可能會授予叢集節點上執行的任何使用者或工作過於寬泛的專案範圍權限，例如 `roles/editor`。請在與叢集相同的專案中建立並指定專用的使用者自管服務帳戶，且僅授予[最低必要角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/get-started.md.txt#service-account-roles)。如果叢集節點在先前已加入的專案上使用自訂服務帳戶時無法初始化，請聯絡您的帳戶團隊，更新專案的服務帳戶允許清單。

## 後續步驟

使用您的作用中持續性訓練叢集來執行機器學習工作負載。

- 在叢集上執行工作：提交 `CustomJob`，在持續性叢集上執行訓練工作。
  - [瞭解如何執行分散式訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training.md.txt)
- 使用 Gemini Enterprise Agent Platform Pipelines 協調您的訓練：對於可重複的生產級工作流程，請使用 Agent Platform Pipelines 自動化工作提交程序。
  - [瞭解如何在訓練叢集上協調工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/orchestration.md.txt)
- 查看您的叢集：使用 Google Cloud 控制台或 Agent Platform API，列出專案中的現有叢集、檢查其狀態並查看設定詳細資料。
  - [瞭解如何查看您的訓練叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/view-clusters.md.txt)
- 變更您的叢集：更新現有叢集的設定，例如節點數量或 Slurm 分割區。
  - [瞭解如何管理您的訓練叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/manage-cluster.md.txt)
- 刪除您的叢集以停止產生費用：訓練叢集是持續性的，啟用期間會產生費用。
  - [瞭解如何刪除您的訓練叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/manage-cluster.md.txt#delete-a-cluster)
