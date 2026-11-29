---
title: "管理共用 Slurm 叢集"
original_title: "Manage Shared Slurm Cluster"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/manage-shared-slurm-cluster"
lastmod: "2026-11-20T00:24:58+00:00"
---

如果您對 Gemini Enterprise Agent Platform 訓練叢集感興趣，請聯絡您的業務代表以取得存取權。

本指南示範如何運用 Slurm 的計費功能與[服務品質（Quality of Service，QOS）](https://slurm.schedmd.com/qos.html)功能，有效管理由多個優先順序與資源需求不同的團隊共用的一座訓練叢集。

## 目標

完成本教學課程後，您將建立一套管理叢集資源的架構，能夠：

- 依團隊強制執行資源限制。
- 根據急迫性排定工作的優先順序並搶占工作。
- 提供清楚的資源用量計費。
- 在維持公平性的同時，最大化叢集利用率。

## 前置條件

- 一座正在執行中的訓練叢集，且已設定計費（Accounting）、搶占（Preemption）與優先順序（Priority），以管理帳戶、排程工作及排定工作優先順序。

- [協調編排](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/orchestration.md.txt)

- [進階 Slurm 設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster.md.txt#advanced-slurm-settings)

- 具備叢集登入節點的 `sudo` 存取權，可執行管理員指令。

## 核心概念：Slurm 計費的組成要素

Slurm 使用清楚且彈性的階層架構來管理資源。瞭解以下四個組成要素是關鍵。

| 元件 | 範例 | 用途 |
|---|---|---|
| **帳戶** | 團隊或專案 | 用於將使用者分組並設定整體資源限制的主要單位（例如 `team_ace` 最多可使用 10 個節點）。 |
| **使用者** | 個別研究人員 | 提交工作的人員。每位使用者都必須屬於一個預設帳戶。 |
| **分區** | 硬體佇列 | 節點的邏輯分組。為求最大的彈性，我們建議使用包含所有節點的單一分區。 |
| **QOS** | 規則手冊 | 一組具名規則，用於定義工作限制（例如「這個 QOS 中的工作最多只能使用 2 個節點」）與排程優先順序。 |

透過這個模型，您可以為整個帳戶設定高層級配額，並使用 QOS 套用更精細的*個別工作*限制。

## 角色：管理員與研究人員

有兩種不同的角色會與這個系統互動：叢集管理員和研究人員。

### 叢集管理員

- 主要工具：`sacctmgr`（Slurm 帳戶管理員）
- 您的工作：建立帳戶、使用者與 QOS 規則的「骨架」。這通常是「設定一次、視需要更新」的工作。
- 主要任務：建立帳戶、將使用者指派給帳戶、定義 QOS 規則手冊，並將這些項目連結在一起。

### 研究人員

- 主要工具：`sbatch`、`squeue`、`sinfo`
- 他們的工作：提交並監控自己的研究工作。
- 關鍵所在：研究人員提交工作時，Slurm 會自動檢查與其帳戶和 QOS 相關的規則。如果工作違反任何限制，Slurm 會以清楚的錯誤訊息拒絕該工作。

## 教學課程：循序漸進的演練

以下教學課程透過一系列循序漸進的情境，將這些概念付諸實作。在這次演練中，請假設您是叢集管理員。您的任務是設定一個帳戶 `team_ace` 和一位使用者 `user_alice`。這些情境一開始沒有限制，之後會逐步加入各層控制。

### 第 1 部分：初始設定（沒有限制）

建立帳戶並關聯使用者。

- 目標：為 `team_ace` 和 `user_alice` 建立基本階層架構。
- 方法：使用 `sacctmgr` 新增帳戶，再新增與該帳戶關聯的使用者。

    # --- (Run as Admin) ---

    # 1. Create the 'team_ace' account
    sudo sacctmgr add account team_ace Description="The Ace Team"

    # 2. Create the 'user_alice' user and map them to their default account
    # (Note: 'user_alice' must already exist as a Linux user on the node)
    sudo sacctmgr add user user_alice Account=team_ace

    # 3. Show the hierarchy we just built to confirm
    sacctmgr show associations where account=team_ace

結果：以使用者 `user_alice` 的身分，您現在可以提交大型工作。由於沒有限制，提交 7 個節點的工作會被接受並立即執行（假設有 7 個節點處於閒置狀態）。

### 第 2 部分：為帳戶加上群組層級限制

接著，對 `team_ace` 帳戶套用資源上限，將整個團隊限制為最多 6 個節點和總共 4 個工作。

- 目標：為整個團隊設定總資源上限。

- 方法：我們使用 [`GrpJobs`](https://slurm.schedmd.com/resource_limits.html#assoc_grpjobs)（群組工作數）與 [`GrpTRES`](https://slurm.schedmd.com/resource_limits.html#assoc_grptres)（群組可追蹤資源，在此例中為 `node=6`），將這項限制套用至 `team_ace` 帳戶。

    # --- (Run as Admin) ---

    # 1. Add group-level job and node limits to the 'team_ace' account
    sudo sacctmgr modify account where name=team_ace set GrpJobs=4 GrpTRES=node=6

    # 2. View the limits to confirm the change
    sacctmgr show association where account=team_ace

結果：如要驗證新的限制是否生效，請以 `user_alice` 的身分執行下列測試：

1. 節點限制：提交 7 個節點的工作現在會失敗。工作會進入待處理（`PD`）狀態，原因為（`AssocGrpNodeLimit`）。
2. 工作限制：提交 5 個單節點工作後，會有 4 個工作執行中（`R`），第 5 個工作則處於待處理（`PD`）狀態，原因為（`AssocGrpJobsLimit`）。

帳戶層級限制運作正常。

### 第 3 部分：使用 QOS 加上個別工作限制

帳戶層級的群組限制雖然能有效限制團隊的總資源用量，但無法防止使用者提交消耗整個團隊配額的單一工作。如要控制*個別*工作的大小，下一步是使用[服務品質](https://slurm.schedmd.com/qos.html)（QOS）。

- 目標：限制團隊提交的任何個別工作的最大規模。
- 方法：我們將建立一個名為 `qos1` 的服務品質（QOS），其規則為 `MaxTRESPerJob=node=2`。接著將它設為整個 `team_ace` 帳戶的預設 QOS。

    # --- (Run as Admin) ---

    # 1. Create a QOS with a per-job limit of 2 nodes
    sudo sacctmgr add qos qos1 MaxTRESPerJob=node=2

    # 2. Allow the 'team_ace' account to use this QOS
    sudo sacctmgr modify account where account=team_ace set QOS=qos1

    # 3. Set 'qos1' as the DEFAULT QOS for all users in this account
    sudo sacctmgr modify account where account=team_ace set DefaultQOS=qos1

結果：現在，如果 `user_alice` 提交 3 個節點的工作，工作會進入待處理狀態，原因為（`QOSMaxNodePerJobLimit`）。使用者仍在總*帳戶配額*（6 個節點）範圍內，但已違反個別工作的 *QOS* 規則。

### 第 4 部分：加上使用者專屬的覆寫設定

如果 `user_alice` 是實習生，需要限制為更小的工作，但又不影響團隊的其他成員，該怎麼辦？

- 目標：對單一使用者套用更嚴格的限制。
- 方法：我們將建立一個新的、更嚴格的 QOS（`qos_intern`），並將它專門設為 `user_alice` 的預設值。這會覆寫帳戶的預設 QOS。


    # --- (Run as Admin) ---

    # 1. Create a more restrictive QOS with a 1-node limit
    sudo sacctmgr add qos qos_intern MaxTRESPerJob=node=1

    # 2. Allow the account to use this new QOS
    sudo sacctmgr modify account where account=team_ace set QOS+=qos_intern

    # 3. Apply 'qos_intern' as the default QOS for the specific user association
    sudo sacctmgr modify user where name=user_alice account=team_ace set DefaultQOS=qos_intern

結果：如果 `user_alice` 嘗試提交先前在 `qos1` 下獲准的 2 個節點工作，工作會失敗，原因為（`QOSMaxNodePerJobLimit`）。更具體的使用者層級規則已成功覆寫一般帳戶層級規則。

### 第 5 部分：設定優先順序與搶占

最後，請設定工作[優先順序與搶占](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/orchestration.md.txt#preemption-priority)，確保重要工作即使在叢集已滿時也能立即執行。

- 目標：建立一個高優先順序的「urgent」QOS，能夠暫停或取消較低優先順序的工作以釋出資源。
- 方法：

  1. 建立一個新的 `qos_urgent`，並設定較高的 `Priority` 值。
  2. 告知 `qos_urgent` 它可以`搶占`在 `qos1` 中執行的工作。
  3. 設定 `qos1`，使其工作遭到搶占時會`重新排入佇列`。


    # --- (Run as Admin) ---

    # 1. Create a new 'qos_urgent' with a high priority that can preempt 'qos1'
    sudo sacctmgr add qos qos_urgent Priority=1000 Preempt=qos1

    # 2. Configure 'qos1' to requeue preempted jobs after a 10-second grace period
    sudo sacctmgr modify qos where name=qos1 set PreemptMode=REQUEUE GraceTime=10

    # 3. Allow the 'team_ace' account and 'user_alice' to use this new QOS
    sudo sacctmgr modify account where account=team_ace set QOS+=qos_urgent
    sudo sacctmgr modify user where name=user_alice account=team_ace set QOS+=qos_urgent

    # 4. For this scenario, remove the group limits so preemption is easier to trigger
    sudo sacctmgr modify account where name=team_ace set GrpJobs=-1 GrpTRES=node=-1

結果：

1. 在一個終端機中，`user_alice` 使用預設的 `qos1` 提交長時間執行的工作。工作開始執行（`R`）。
2. 在第二個終端機中，`user_alice` 使用 urgent QOS 提交大型工作（`sbatch --qos=qos_urgent ...`）。
3. 幾秒鐘內，第一個工作的狀態從執行中（R）變為待處理（`PD`），原因為（`Preempted`）。接著 urgent 工作開始執行。

成功！您已設定一套系統，讓高優先順序的工作自動取代低優先順序的工作。

## 摘要與後續步驟

完成本教學課程後，您已學會使用 Slurm 的階層式計費功能，對共用叢集進行精細控制。您現在可以：

- 設定全域限制：使用帳戶為整個團隊設定總資源配額。
- 強制執行個別工作規則：使用 QOS 控制個別工作的規模與優先順序。
- 建立專屬覆寫設定：對使用者套用不同的 QOS，以進行精細控制。
- 保證優先順序：設定搶占功能，確保重要工作負載一律能夠執行。

這個分層模型提供了一種靈活且強大的方式，可以公平且有效率地管理叢集資源。如需更進階的設定，請參閱[官方 Slurm 文件](https://slurm.schedmd.com/documentation.html)。
