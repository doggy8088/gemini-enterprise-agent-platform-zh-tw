---
title: "建議的工作流程"
original_title: "Suggested workflow"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/suggested-workflow"
lastmod: "2026-11-20T00:25:16+00:00"
---

假設您已經完成教學課程，本頁將概述 Agent Platform Neural Architecture Search 的最佳做法。第一節摘要說明了[完整工作流程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/suggested-workflow.md.txt#suggested_workflow)，您可以依照該流程執行 Agent Platform Neural Architecture Search 工作。其他各節則詳細說明每個步驟。我們強烈建議您在執行第一個 Agent Platform Neural Architecture Search 工作之前，先完整閱讀本頁內容。

## 建議的工作流程

以下摘要說明 Agent Platform Neural Architecture Search 的建議工作流程，並提供連結至對應小節以取得更多詳細資訊：

1. [為第一階段搜尋分割訓練資料集。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/suggested-workflow.md.txt#nas_data_split)
2. 確認您的[搜尋空間符合我們的指南。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/suggested-workflow.md.txt#search_space_design)
3. 使用基準模型執行完整訓練並取得驗證曲線。
   1. [為基準模型最佳化訓練時間。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/suggested-workflow.md.txt#reduce_training_time)
4. 執行[代理任務設計工具](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design.md.txt#proxy_task_design_tools)，找出最佳的代理任務。
5. 對代理任務進行[最終檢查](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design.md.txt#final_checks)。
6. [設定適當的總試驗次數與平行試驗次數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/suggested-workflow.md.txt#num_trials_setting)，然後開始搜尋。
7. 監控搜尋圖表，並在搜尋收斂、出現大量錯誤或沒有收斂跡象時[停止搜尋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/suggested-workflow#stop_search)。
8. 從搜尋結果中挑選排名前 \~10 的試驗執行完整訓練，以取得最終結果。進行完整訓練時，您可以使用更多擴增或預先訓練的權重，以取得最佳效能。
9. 分析搜尋中儲存的輸出指標／資料，並為未來的搜尋空間反覆運算得出結論。

## 典型的 Agent Platform Neural Architecture Search

![NAS 搜尋。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/nas_search.png)

上圖顯示典型的 Agent Platform Neural Architecture Search 曲線。此處的 `Y-axis` 顯示試驗獎勵，`X-axis` 顯示目前為止已啟動的試驗次數。最初的 \~100-200 次試驗大多是控制器對搜尋空間進行的**隨機探索**。在這些初期探索期間，獎勵呈現很大的變異，因為搜尋空間中的許多種模型都被嘗試過。隨著試驗次數增加，控制器開始找到更好的模型。因此，獎勵先開始上升，之後獎勵的變異與成長開始下降，呈現**收斂**。發生收斂時的試驗次數會因搜尋空間大小而異，但通常約為 \~2,000 次試驗。

## Agent Platform Neural Architecture Search 的兩個階段：代理任務與完整訓練

Agent Platform Neural Architecture Search 分兩個階段進行：

- 第一階段搜尋使用完整訓練小得多的*表示法*，通常在 \~1-2 小時內完成。這種表示法稱為**代理任務**，有助於降低[搜尋成本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/suggested-workflow.md.txt#nas_search_cost)。

- 第二階段完整訓練會針對第一階段搜尋中得分最高的 \~10 個模型進行完整訓練。由於搜尋具有隨機性質，第一階段搜尋中排名最高的模型，在第二階段完整訓練期間未必仍排名最高，因此選取一組模型進行完整訓練十分重要。

由於控制器是從較小的代理任務而非完整訓練取得獎勵訊號，因此找出適合您任務的[最佳代理任務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design.md.txt)十分重要。

> [!NOTE]
> **注意：**Agent Platform Neural Architecture Search 是一個實驗平台，而非客製化解決方案。

## Agent Platform Neural Architecture Search 成本

Agent Platform Neural Architecture Search 的成本計算如下：`search-cost = num-trials-to-converge * avg-proxy-task-cost`。假設[代理任務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/suggested-workflow.md.txt#two_stages)的運算時間約為完整訓練時間的 1/30，且收斂所需的試驗次數約為 \~2000 次，則搜尋成本約為 \~ `67 * full-training-cost`。

> [!NOTE]
> **注意：**實際搜尋成本會因搜尋空間與訓練任務而異。

由於 Agent Platform Neural Architecture Search 的成本很高，建議您花時間調整代理任務，並在第一次搜尋時使用較小的搜尋空間。

## Agent Platform Neural Architecture Search 兩個階段之間的資料集分割

假設您已經擁有基準訓練用的**訓練資料**與**驗證資料**，以下為 NAS Agent Platform Neural Architecture Search 兩個階段建議的資料集分割方式：

- 第一階段搜尋訓練：\~90% 的訓練資料
- 第一階段搜尋驗證：\~10% 的訓練資料

- 第二階段完整訓練訓練：100% 的訓練資料

- 第二階段完整訓練驗證：100% 的驗證資料

第二階段完整訓練的資料分割方式與一般訓練相同。但第一階段搜尋會使用訓練資料分割來做驗證。在第一階段與第二階段使用不同的驗證資料，有助於偵測因資料集分割而產生的模型搜尋偏差。請確認訓練資料在進一步分割之前已充分打亂，且最後 10% 的訓練資料分割與原始驗證資料具有相似的分佈。

### 資料量小或不平衡

不建議在訓練資料有限，或資料集高度不平衡（某些類別非常稀少）的情況下進行架構搜尋。如果您因為資料不足，已經在基準訓練中使用大量擴增，則不建議進行模型搜尋。

在這種情況下，您可以只執行
[擴增搜尋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design.md.txt#augmentation_search)，搜尋最佳的擴增政策，而非搜尋最佳架構。

## 搜尋空間設計

- 架構搜尋不應與擴增搜尋或超參數搜尋（例如學習率或最佳化器設定）混合進行。架構搜尋的目標，是在僅有架構差異的情況下比較模型 A 與模型 B 的效能。因此，擴增與超參數設定應保持不變。

- [擴增搜尋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design.md.txt#augmentation_search)可以在架構搜尋完成後，作為不同的階段進行。

- Agent Platform Neural Architecture Search 的搜尋空間大小可達 10\^20。但如果您的搜尋空間更大，您可以將搜尋空間分割為*互斥*的部分。例如，您可以先分別搜尋編碼器與解碼器或偵測頭。如果您仍想對全部項目進行聯合搜尋，則可以在先前找到的最佳個別選項周圍建立較小的搜尋空間。

- （選用）設計搜尋空間時，您可以將*模型縮放*與*區塊設計*分開。區塊設計搜尋應先以縮小版模型進行。這可以大幅降低代理任務執行階段的成本。接著您可以再進行一次單獨的搜尋，將模型*放大*。詳情請參閱
  [`Examples of scaled down models`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design.md.txt#scaled_down_model)。

## 最佳化訓練與搜尋時間

在執行 Agent Platform Neural Architecture Search 之前，最佳化基準模型的訓練時間十分重要。這麼做長期下來可以為您節省成本。以下是一些最佳化訓練的選項：

- 提高資料載入速度：
  - 確認存放資料的值區與您的工作位於同一區域。
  - 如果使用 TensorFlow，請參閱 [`Best practice summary`](https://www.tensorflow.org/guide/data_performance#best_practice_summary)。您也可以嘗試對資料使用 [TFRecord 格式](https://www.tensorflow.org/tutorials/load_data/tfrecord)。
  - 如果使用 PyTorch，請遵循[高效 PyTorch 訓練指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/pytorch-efficient-training.md.txt)。
- 使用[分散式訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training.md.txt)，善用多個加速器或多部機器。
- 使用[混合精度訓練](https://docs.nvidia.com/deeplearning/performance/mixed-precision-training/index.html#mptrain)，可大幅加快訓練速度並減少記憶體用量。如需 TensorFlow 混合精度訓練，請參閱 [`Mixed Precision`](https://www.tensorflow.org/guide/mixed_precision)。
- 某些加速器（例如 A100）通常更具成本效益。
- 調整批次大小，確保 GPU 使用率達到最大。下圖顯示 GPU 使用率不足（50%）的情況。![GPU 使用率](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/gpu_utilization.png) 提高批次大小有助於提升 GPU 使用率。不過，提高批次大小時應謹慎，因為這可能會增加搜尋期間發生[記憶體不足錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design.md.txt#oom_error)的機率。
- 如果某些架構區塊**與搜尋空間無關**，您可以嘗試為這些區塊載入預先訓練的檢查點，以加快訓練速度。預先訓練的檢查點在整個搜尋空間中應保持**相同**，且不應引入偏差。例如，如果您的搜尋空間僅針對解碼器，則編碼器可以使用預先訓練的檢查點。

### 每次搜尋試驗的 GPU 數量

使用較少的 GPU 執行每次試驗，以縮短啟動時間。例如，2 個 GPU 需要 5 分鐘啟動，而 8 個 GPU 需要 20 分鐘。使用每次試驗 2 個 GPU 來執行 Agent Platform Neural Architecture Search 工作的代理任務會更有效率。

## 搜尋的總試驗次數與平行試驗次數

### 總試驗次數設定

一旦您[搜尋並選出最佳代理任務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design.md.txt)，就可以啟動完整搜尋。事先無法知道收斂需要多少次試驗。發生收斂時的試驗次數會因搜尋空間大小而異，但通常約為 2,000 次試驗。

我們建議將 `--max_nas_trial` 設定為非常高的值：約 5,000-10,000，然後在搜尋圖表[顯示收斂](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/suggested-workflow.md.txt#typical_nas_search)時**提早取消搜尋工作**。您也可以選擇使用 [`search_resume` 指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/nas-client.md.txt#nas-cli-search-resume)恢復先前的搜尋工作。不過，您無法從另一個搜尋恢復工作恢復搜尋。因此，您只能恢復原始搜尋工作一次。

### 平行試驗次數設定

第一階段搜尋工作會以批次處理方式，一次平行執行 `--max_parallel_nas_trial` 個試驗。這對於縮短搜尋工作的整體執行階段至關重要。您可以計算預期的搜尋天數：`days-required-for-search = (trials-to-converge / max-parallel-nas-trial) * (avg-trial-duration-in-hours / 24)`。注意：您可以先使用 `3000` 作為 `trials-to-converge` 的粗略估計值，這是一個不錯的上限值。您可以先使用 `2` 小時作為 `avg-trial-duration-in-hours` 的粗略估計值，這是每個代理任務所需時間的不錯上限值。建議使用 \~20-to-50 的 `--max_parallel_nas_trial` 設定，具體取決於[您的專案擁有的加速器配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/environment-setup#device-quota)與 `days-required-for-search`。例如，如果您將 `--max_parallel_nas_trial` 設定為 20，且每個代理任務使用兩個 NVIDIA T4 GPU，則您應預留至少 40 個 NVIDIA T4 GPU 的配額。`--max_parallel_nas_trial` 設定不會影響整體搜尋結果，但會影響 `days-required-for-search`。較小的 `max_parallel_nas_trial` 設定（例如約 10，20 個 GPU）也是可行的，但您應粗略估計 `days-required-for-search`，並確認它在[工作逾時限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/suggested-workflow.md.txt#job_timeout)之內。

第二階段完整訓練工作通常預設會平行訓練所有試驗。通常是排名前 10 的試驗平行執行。不過，如果每個第二階段完整訓練試驗使用的 GPU 過多（例如每個使用八個 GPU），而您的配額不足，則可以手動分批執行第二階段工作，例如先對五個試驗執行第二階段完整訓練，再對接下來的 5 個試驗執行第二階段完整訓練。

### 預設工作逾時

預設 NAS 工作逾時設定為 14 天，之後工作會被取消。如果您預期工作執行時間更長，可以再恢復搜尋工作一次，延長 14 天。總計您可以執行搜尋工作 28 天（含恢復）。

### 失敗試驗次數上限設定

失敗試驗次數上限應設定為 `max_nas_trial` 設定的約 1/3th。當失敗試驗次數達到此上限時，工作將被取消。

## 何時停止搜尋

您應在下列情況下停止搜尋：

- 搜尋曲線開始收斂（變異減小）：
  ![NAS 搜尋。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/nas_search.png)
  **注意：**如果未使用延遲限制，或使用寬鬆延遲上限的硬性延遲限制，曲線可能不會顯示獎勵上升，但仍應顯示收斂。這是因為控制器可能已在搜尋初期看到良好的準確度。

- 超過 20% 的試驗顯示無效獎勵（失敗）：
  ![NAS 搜尋失敗。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/search_failures.png)

- 即使經過 \~500 次試驗，搜尋曲線既不上升也不收斂（如上所示）。如果曲線出現任何獎勵上升或變異減小的跡象，則可以繼續。
