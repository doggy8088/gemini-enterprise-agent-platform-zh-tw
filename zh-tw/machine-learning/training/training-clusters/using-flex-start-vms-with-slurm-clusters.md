---
title: "在 Slurm 叢集使用 Flex Start VM"
original_title: "Using Flex Start VMs with Slurm clusters"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/using-flex-start-vms-with-slurm-clusters"
lastmod: "2026-11-20T00:24:58+00:00"
---

本指南提供在 Gemini Enterprise Agent Platform 上設定及使用 Flex Start VM 搭配 Slurm 的操作說明。這項整合可讓您為訓練工作負載使用彈性的 VM 佈建模式。

## 設定與叢集建立

建立使用 Flex Start VM 的叢集之前，請確認專案具備足夠的[可搶佔配額](https://docs.cloud.google.com/compute/docs/gpus/create-vm-with-gpus.md.txt#preemptible-quotas)，以涵蓋 Flex Start 節點集區請求的 vCPU、記憶體與加速器。詳情請參閱 [Flex-start VM 配額](https://docs.cloud.google.com/compute/docs/instances/about-flex-start-vms.md.txt#quota)。

### 驗證 Google APIs Service Agent 的權限

您無需向佈建 Flex Start VM 的代管執行個體群組授予額外的 IAM 角色。這些群組使用 Google 代管的服務代理程式，該代理程式會在您啟用必要 API 時自動設定。如需啟用必要 API，請參閱[開始使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/get-started.md.txt)。

Slurm 登入節點的代管執行個體群組使用 Google APIs Service Agent (`PROJECT_NUMBER`@cloudservices.gserviceaccount.com)。此服務代理程式預設具備 Editor 角色 (`roles/editor`)。如果您的機構已移除此角色，請向 Google APIs Service Agent 授予下列角色，以便其建立登入節點：

- Compute Instance Admin (v1) (`roles/compute.instanceAdmin.v1`)：可讓服務代理程式建立、列出及刪除 VM 執行個體。
- Service Account User (`roles/iam.serviceAccountUser`)：可讓服務代理程式將服務帳戶附加至 VM。

### 建立使用 Flex Start 佈建模式的 Slurm 叢集

若要建立使用 Flex Start 佈建模式的 Slurm 叢集，您必須在使用 API 提交叢集建立請求時，於叢集規格的節點集區設定中指定 `provisioning_model`。

**設定範例片段：**請將下列 JSON 設定儲存至名為 `cluster_config.json` 的檔案。這個範例明確使用 `slurm_spec`。請將預留位置（例如 `<project-id>`、`<region>`、`<zone>`）替換為您的實際值。

```json
{
  "display_name": "flexvm",
  "name": "projects/<project-id>/locations/<region>/modelDevelopmentClusters/",
  "network": {
    "network": "projects/<project-id>/global/networks/default",
    "subnetwork": "projects/<project-id>/regions/<region>/subnetworks/default"
  },
  "node_pools": [
    {
      "id": "login",
      "machine_spec": { "machine_type": "n2-standard-8" },
      "scaling_spec": { "min_node_count": 1, "max_node_count": 1 },
      "enable_public_ips": "true",
      "zone": "<zone>",
      "boot_disk": { "boot_disk_type": "pd-standard", "boot_disk_size_gb": 120 }
    },
    {
      "id": "a3u",
      "machine_spec": {
        "machine_type": "a3-ultragpu-8g",
        "accelerator_type": "NVIDIA_H200_141GB",
        "accelerator_count": 8
      },
      "provisioning_model": "FLEX_START",
      "flex_start_max_duration": "604800s",
      "scaling_spec": { "min_node_count": 0, "max_node_count": 2 },
      "zone": "<zone>",
      "enable_public_ips": "true",
      "boot_disk": { "boot_disk_type": "hyperdisk-balanced", "boot_disk_size_gb": 400 }
    }
  ],
  "orchestrator_spec": {
    "slurm_spec": {
      "home_directory_storage": "projects/<project-id>/locations/<zone>/instances/<filestore-id>",
      "partitions": [ { "id": "a3u", "node_pool_ids": [ "a3u" ] } ],
      "login_node_pool_id": "login"
    }
  }
}
```

請按照[建立 Slurm 叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster.md.txt)中的步驟進行驗證並提交請求。

**Flex Start 最長執行時間上限：**您可以選擇設定 Flex Start 執行個體的最長執行時間。請在節點集區設定中使用 `flex_start_max_duration` 欄位，並以附加 "s" 的秒數字串指定值（例如 "172800s" 表示 2 天）。如果省略，系統預設為 7 天。

## 運作生命週期與彈性

瞭解 Slurm on Gemini Enterprise Agent Platform 環境中 Flex Start 節點的生命週期，對於規劃工作至關重要。

### Flex Start 限制

所有 Flex Start VM 都有固定的最長執行時間，該時間由 `flex_start_max_duration` 設定定義。

- 執行時間上限：根據預設，`flex_start_max_duration` 設為 7 天。您可以在節點集區設定中指定自訂的 `flex_start_max_duration`，介於 10 分鐘（600 秒）與 7 天（604,800 秒）之間，以更符合預期的執行時間，藉此覆寫此上限。
- 終止：達到此上限時，Compute Engine 會嚴格終止執行個體。

### 節點擴縮行為

以下各節說明兩種可用的擴縮策略：靜態與動態。

#### 靜態節點

靜態節點可讓您維持固定且隨時可用的資源集區（例如 `min_node_count > 0`）。

- 佈建：建立叢集或調整大小時，系統會立即請求節點，以符合最小節點數量。
- 到期與復原：當靜態 Flex Start 節點達到其 `flex_start_max_duration` 並由 Compute Engine 終止時，系統會自動嘗試重新建立節點，以恢復已定義的叢集容量。這個循環可確保靜態集區維持填滿狀態，無論是否有 Slurm 工作正在等待使用這些節點。

#### 動態節點

動態節點可讓叢集僅在需要時才擴充。

- 佈建：當工作排入佇列（進入 `PENDING` 狀態）時，Slurm 排程器會建立代管執行個體群組並發出調整大小請求，藉此請求資源。
- 到期與復原：到期後，系統只有在 Slurm 工作正在等待使用這些節點時，才會佈建新的 Flex Start 節點。

> [!NOTE]
> **注意：**系統不會自動儲存應用程式狀態。若要從上次中斷處繼續執行，訓練工作必須實作檢查點與還原邏輯。

### 叢集彈性與自動修復

Gemini Enterprise Agent Platform 上的 Slurm 會在工作生命週期的關鍵階段監控節點健康狀態。健康狀態檢查會在工作開始前（prolog）與完成後（epilog）執行，以協助維持工作穩定性。

- 硬體錯誤處理：如果服務偵測到重大硬體問題（例如 GPU 錯誤），其設計會自動修復狀況不良的 VM。
- 自動更換：如果工作仍處於 PENDING 狀態（或因節點故障而重新排入 PENDING 狀態），系統會自動佈建新的 Flex Start 執行個體來取代狀況不良的 VM。這可讓您的工作負載在健康的硬體上繼續執行，無需手動介入。
