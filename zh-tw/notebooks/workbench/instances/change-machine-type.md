---
title: "變更機器類型"
original_title: "Change machine type"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/change-machine-type"
lastmod: "2026-11-20T00:25:38+00:00"
---

本頁說明如何變更 Gemini Enterprise Agent Platform Workbench 執行個體的機器類型和
GPU 設定。

## 總覽

機器類型決定了
Agent Platform Workbench 執行個體的部分規格，
例如記憶體容量、虛擬核心數和永久磁碟上限。
變更機器類型可以提升效能，或有助於避免因
記憶體使用率過高而導致的錯誤。

GPU 提供硬體加速，可以提升
筆記本程式碼的效能。您可能想新增或增加 GPU 的數量
以獲得更高的效能，或者為了降低執行
Agent Platform Workbench 執行個體的成本，
您也可能想移除 GPU。

## 變更機器類型或 GPU 設定之前

在變更
Agent Platform Workbench 執行個體的機器類型
或 GPU 設定之前，請先考慮下列事項。

### 計費影響

每種機器類型和 GPU 設定都以不同的費率計費。
請務必瞭解變更所涉及的
[定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#notebooks)影響。
舉例來說，`e2-highmem-2` 機器類型的費用高於
`e2-standard-2` 機器類型。

### 不支援在 G2 與非 G2 機器類型之間變更

不支援在
[G2 機器類型](https://docs.cloud.google.com/compute/docs/accelerator-optimized-machines.md.txt#g2-vms)與
非 G2 機器類型之間變更。如果您的執行個體使用 G2 機器類型，
您只能將機器類型變更為另一種 G2 機器類型。
如果您的執行個體使用非 G2 機器類型，您可以將機器類型變更
為另一種非 G2 機器類型，例如 E2 或 N2 機器類型。

### 改用較小的機器類型

如果您從資源較多的機器類型改用資源較少的機器類型，例如從
`e2-standard-8` 機器類型改用
`e2-standard-2`，可能會遇到硬體資源問題或效能
限制，因為較小的機器類型不如較大的機器類型強大。

### 製作備份

定期使用快照備份
執行個體的永久磁碟資料是良好的做法。在變更機器類型之前，請考慮 [製作
快照](https://docs.cloud.google.com/compute/docs/disks/create-snapshots#creating_snapshots)，備份您的
永久磁碟資料。如果您想確認新的機器類型能夠支援現有執行個體上的資料，
可以製作永久磁碟快照，並用它啟動第二個使用新機器類型的執行個體，
確認該執行個體能順利啟動。

## 變更機器類型並設定 GPU

> [!NOTE]
> **注意：** 如要變更 Agent Platform Workbench 執行個體的機器類型或 GPU，您必須先[關閉 Agent Platform Workbench
> 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/shut-down)。

如要變更 Agent Platform Workbench 執行個體的機器類型或設定 GPU，請完成下列步驟。

1. 在 Google Cloud 控制台中，前往「**Instances**」頁面。

   [前往 Instances](https://console.cloud.google.com/agent-platform/workbench/instances?project)
2. 在「**Notebook name**」欄中，按一下您要修改的
   執行個體名稱。

   「**Notebook details**」頁面隨即開啟。
3. 按一下「**Hardware**」分頁。

4. 在「**Modify hardware configuration**」區段中，
   選取您要使用的「**Machine type**」。

5. 如果您的執行個體的區域、環境和機器類型組合有可用的 GPU，您可以設定 GPU。
   在「**GPUs**」區段中，選取您要使用的「**GPU type**」和
   「**Number of GPUs**」。
   [進一步瞭解 GPU 區域和可用區域
   ](https://docs.cloud.google.com/compute/docs/gpus/gpu-regions-zones)。

6. 如果您尚未在執行個體上安裝必要的 GPU 驅動程式，
   請選取「**Install NVIDIA GPU driver automatically for me**」，
   在下次啟動時自動安裝驅動程式。

7. Agent Platform Workbench 完成更新
   機器類型和 GPU 設定後，您就可以啟動
   您的 Agent Platform Workbench 執行個體。

## 後續步驟

- 進一步瞭解可用的 [GPU 平台](https://docs.cloud.google.com/compute/docs/gpus.md.txt)。
