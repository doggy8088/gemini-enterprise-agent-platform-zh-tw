---
title: "瞭解訓練服務"
original_title: "Understanding training service"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/understanding-training-service"
lastmod: "2026-11-20T00:25:30+00:00"
---

本頁透過訓練工作的生命週期來說明訓練叢集的狀態，以及 Agent Platform 如何處理訓練錯誤。您可以利用這些資訊來相應地調整訓練程式碼。

## 訓練工作的生命週期

本節說明 Agent Platform 如何在訓練工作的生命週期中處理工作站 VM。

### 將新工作排入佇列

當您建立 `CustomJob` 或 `HyperparameterTuningJob` 時，工作在 Agent Platform 執行之前，可能會在 [`JOB_STATE_QUEUED` 狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/JobState.md.txt)停留一段時間。這段期間通常很短，但如果您的 Google Cloud 專案沒有足夠的剩餘[自訂訓練配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/quotas#training)可供工作使用，Agent Platform 會讓工作保持排入佇列的狀態，直到您有足夠的配額為止。

### 平行啟動工作站

訓練工作開始時，Agent Platform 會在短時間內盡可能排程最多的工作站。因此，工作站可能會平行啟動，而不是循序啟動。為了降低啟動延遲，Agent Platform 會在每個工作站可用時立即開始在該工作站上執行您的程式碼。當所有工作站都可用時，Agent Platform 會將工作狀態設為 `JOB_STATE_RUNNING`。

在大多數情況下，您的機器學習架構會自動處理平行啟動的工作站。如果您的訓練程式碼中使用了分佈策略，您可能需要手動調整，以處理平行啟動的工作站。請參閱 [TensorFlow](https://www.tensorflow.org/guide/distributed_training) 和 [PyTorch](https://pytorch.org/tutorials/intermediate/dist_tuto.html)，進一步瞭解分佈策略。

### 在訓練工作期間重新啟動工作站

在訓練工作期間，Agent Platform 可以使用相同的主機名稱重新啟動任何工作站集區中的工作站。發生下列情況時可能會重新啟動：

- *VM 維護*：當執行工作站的 VM 進行 VM 維護時，Agent Platform 會在另一個 VM 上重新啟動工作站。進一步瞭解 VM 維護的[即時遷移](https://docs.cloud.google.com/compute/docs/instances/live-migration)。
- *非零結束*：如果任何工作站以非零結束代碼結束，Agent Platform 會立即在同一個 VM 中重新啟動該工作站。

  - 如果工作站因[常見錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/understanding-training-service.md.txt#common-errors)而失敗，會被視為*永久性錯誤*，Agent Platform 會關閉整個工作。如果在 Agent Platform 關閉整個工作之前有任何容器重新啟動，這些容器可能會在 Cloud Logging 中產生記錄。
  - 如果工作站因*非永久性錯誤*（[常見錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/understanding-training-service.md.txt#common-errors)中未列出的任何錯誤）而失敗，Agent Platform 會允許重新啟動的工作站繼續執行，每個工作站最多可重新啟動五次。重新啟動五次後，如果工作站再次失敗，Agent Platform 會重試整個工作最多三次，之後才讓整個工作失敗。

如要在訓練程式碼中處理工作站重新啟動，請在訓練期間定期儲存檢查點，以便在工作站重新啟動時從檢查點還原。如果您預期訓練時間會超過四小時，建議您至少每四小時儲存一次檢查點。請參閱 [TensorFlow](https://www.tensorflow.org/guide/checkpoint) 和 [PyTorch](https://pytorch.org/tutorials/recipes/recipes/saving_and_loading_a_general_checkpoint.html)，瞭解如何使用訓練檢查點。

### 成功完成工作

當主要副本以結束代碼 0 結束時，訓練工作即成功完成。此時，Agent Platform 會關閉所有其他執行中的工作站。

## Agent Platform 如何處理訓練工作錯誤

本節說明 Agent Platform 如何處理常見的訓練工作錯誤和內部錯誤。

工作結束約一分鐘後，Agent Platform 會根據結束代碼，在訓練工作物件上設定錯誤代碼。

### 處理常見錯誤

如果 Agent Platform 遇到下列任何問題，會關閉所有工作站：

|---|---|---|
| **錯誤類型** | **錯誤訊息／記錄** | **備註** |
| 使用者程式碼例外狀況 | 副本 <var translate="no">REPLICA_NAME</var> 以非零狀態 <var translate="no">EXIT_CODE</var> 結束。終止原因：<var translate="no">REASON</var>。 | 如果工作遇到可能是暫時性的結束代碼，Agent Platform 會嘗試重試工作最多三次。可能促使 Agent Platform 重試工作的暫時性錯誤代碼包括下列項目： - `SIGABRT` - `ExitCode 6` - `ExitCode 134`（自訂容器） - `SIGSEGV` - `ExitCode 11` - `ExitCode 139`（自訂容器） |
| 記憶體不足 | 副本 <var translate="no">REPLICA_NAME</var> 記憶體不足，並以非零狀態 <var translate="no">EXIT_CODE</var> 結束。 | GKE 會在 Agent Platform 節點上保留記憶體。在最小的機器類型（例如 `n1-standard-4`）上，Agent Platform 系統代理程式最多可佔用 40% 的總記憶體。對於較大的 VM，額外負擔相對較小。請比較 [`n1-standard` 機器類型的可分配記憶體](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/cluster-architecture.md.txt#memory_cpu)。 |
| 您所在區域的容量不足（Compute Engine 缺貨） | 區域中的資源不足：<var translate="no">REGION_NAME</var>。請嘗試其他區域或使用其他加速器。 | 當 Compute Engine 在您所在區域中已達到所選 CPU 或 GPU 的容量上限時，就會發生*缺貨*。這與您的專案配額無關。發生這種情況時，Agent Platform 會嘗試重試工作最多三次。 <br /> <br /> 對於在 A2 和 A3 VM 上執行的工作，動態工作負載排程器可讓您排程在請求的 GPU 資源可用時執行的工作，而不是因缺貨錯誤而失敗。詳情請參閱[根據資源可用性排程訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/schedule-jobs-dws.md.txt)。 |

### 處理內部錯誤

如果 Agent Platform 發生內部錯誤，會嘗試重新啟動工作兩次（總共三次嘗試）。如果重新啟動的嘗試也失敗，Agent Platform 會傳回內部錯誤，並顯示下列訊息：`Internal error occurred for the current attempt`。
