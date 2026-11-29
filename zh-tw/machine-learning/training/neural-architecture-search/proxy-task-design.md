---
title: "代理任務設計"
original_title: "Proxy Task Design"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design"
lastmod: "2026-11-20T00:25:24+00:00"
---

在執行 Agent Platform Neural Architecture Search 工作以搜尋最佳模型之前，請先定義您的**代理任務**。[第一階段搜尋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/suggested-workflow.md.txt#two_stages)使用完整模型訓練的小得多的一種表示形式，通常會在兩小時內完成。這種表示形式稱為**代理任務**，可大幅降低[**搜尋成本**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/suggested-workflow.md.txt#nas_search_cost)。搜尋期間的每個試驗都會使用代理任務設定來訓練模型。

以下各節說明套用代理任務設計時涉及的內容：

- 建立代理任務的方法。
- 好的代理任務的需求。
- 如何使用三種代理任務設計工具找出最佳代理任務，在維持搜尋品質的同時降低搜尋成本。

## 建立代理任務的方法

建立代理任務有三種常見方法，包括：

- 使用較少的訓練步驟。
- 使用經過子取樣的訓練資料集。
- 使用縮小規模的模型。

### 使用較少的訓練步驟

建立代理任務最簡單的方法，是減少訓練器的訓練步驟數量，並根據此部分訓練將分數回報給控制器。

### 使用經過子取樣的訓練資料集

本節說明在架構搜尋與擴增策略搜尋中，如何使用經過子取樣的訓練資料集。

#### 架構搜尋

在架構搜尋期間，可以使用經過子取樣的訓練資料集來建立代理任務。不過，進行子取樣時請遵循以下指引：

- 在分片之間隨機打亂資料。
- 如果訓練資料不平衡，則進行子取樣以平衡資料。

#### 使用 auto-augment 進行擴增策略搜尋

如果您不是在執行僅限擴增的搜尋，而只是執行常規架構搜尋，請跳過本節。使用 [auto-augment](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/search-spaces.md.txt#autoaugment_search_space) 搜尋擴增策略時，建議對訓練資料進行子取樣並執行完整訓練，而不是減少訓練步驟數量。使用大量擴增執行完整訓練可以讓分數更穩定。此外，請使用減少後的訓練資料來降低搜尋成本。

### 以縮小規模的模型為基礎的代理任務

您也可以相對於基準模型縮小模型規模來建立代理任務。當您想要將[區塊設計搜尋與縮放搜尋分開](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/suggested-workflow.md.txt#search_space_design)時，這也很有用。

不過，當您縮小模型規模並想使用延遲限制時，請對縮小規模的模型使用更嚴格的延遲限制。**提示：**您可以縮小基準模型的規模並測量其延遲，以設定此更嚴格的延遲限制。

對於縮小規模的模型，與原始基準模型相比，您也可以減少擴增與正則化的量。

> [!NOTE]
> **Note:** 如果縮小規模的模型帶來延遲提升，那麼在放大模型規模時，*可能*會轉化為準確度提升。這是因為延遲提升讓您有更多*餘裕*在保持相同最終延遲的情況下放大模型規模。

#### 縮小規模的模型範例

對於在影像上訓練的**電腦視覺工作**，縮小模型規模有三種常見方法：

- 減少模型寬度：通道數量。
- 減少模型深度：層數與區塊重複次數。
- 略微減少訓練影像大小（以免消除特徵），或在工作允許的情況下裁剪訓練影像。

*建議閱讀*：[EfficientNet 論文](https://arxiv.org/abs/1905.11946)對電腦視覺工作的模型縮放提供了很好的見解。它也說明了這三種縮放方式彼此之間的關係。

[Spinenet 搜尋](https://arxiv.org/abs/1912.05027)是另一個將模型縮放與 Agent Platform Neural Architecture Search 搭配使用的範例。在第一階段搜尋中，它縮小了通道數量與影像大小。

> [!NOTE]
> **Note:** 對於您的應用程式，縮小模型規模的規則可能有所不同。

### 以組合為基礎的代理任務

這些方法可以獨立運作，也可以不同程度地組合在一起以建立代理任務。

## 好的代理任務的需求

代理任務必須符合特定需求，才能向控制器回報**穩定的獎勵，並維持搜尋品質**。

### 第一階段搜尋與第二階段完整訓練之間的排序相關性

在 Agent Platform Neural Architecture Search 中使用代理任務時，成功搜尋的**一項關鍵假設**是：如果模型 A 在第一階段代理任務訓練期間的表現優於模型 B，那麼模型 A 在第二階段完整訓練中的表現也會優於模型 B。如要驗證此假設，您必須評估搜尋空間中約 10 至 20 個模型在第一階段搜尋與第二階段完整訓練*獎勵*之間的排序相關性。這些模型稱為**相關性候選模型**。

下圖顯示相關性不佳的範例（相關性分數 = -0.03），這使得此代理任務不適合作為搜尋候選：

![相關性不佳。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/poor_correlation_example.png)

圖中的每個點代表一個相關性候選模型。`x` 軸代表模型的第二階段完整訓練分數，`y` 軸代表相同模型的第一階段代理任務分數。請觀察最高的點。此模型給出最高的代理任務分數（`y` 軸），但在第二階段完整訓練（`x` 軸）中的表現卻比其他模型差。相對地，下圖顯示相關性良好的範例（相關性分數 = 0.67），這使得此代理任務適合做為搜尋候選：

![相關性良好。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/good_correlation_example.png)

如果您的搜尋涉及延遲限制，也請驗證延遲值的相關性良好。

請注意，相關性候選模型的獎勵具有良好的範圍，且對獎勵範圍的取樣相當充分。如果不是這樣，您就無法評估排序相關性。例如，如果所有相關性候選模型的第一階段獎勵都集中在兩個值附近：0.9 與 0.1，那麼取樣的變異數就不夠充分。

### 變異數檢查

代理任務的另一項需求是，同一模型在沒有任何變更的情況下重複多次時，其準確度或延遲分數不應有大幅變異。如果發生這種情況，系統會向控制器回報帶有雜訊的訊號。我們提供了[測量此變異數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design.md.txt#variance_measurement)的工具。

我們提供了緩解訓練期間大幅變異數的範例。其中一種方法是使用 `cosine decay` 做為學習率排程。下圖比較了三種學習率策略：

![使用不同學習率的分數。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/scores_with_different_learning_rates.png)

最下方的圖對應固定學習率。當分數在訓練結束時上下跳動，那麼減少後的訓練步驟數量稍有變化，就可能導致最終代理任務獎勵大幅改變。如要讓代理任務獎勵更穩定，最好使用餘弦學習率衰減，如最上方圖中對應的驗證分數所示。請注意，最上方的圖在訓練結束時變得更平滑。中間的圖顯示對應逐步學習率衰減的分數。它比固定學習率好，但仍不如餘弦衰減平滑，而且需要手動微調。

學習率排程如下所示：

![學習率。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/learning_rates.png)

> [!NOTE]
> **Note:** 如果您的訓練大約為三到四個 epoch，請根據步驟而非 epoch 使用學習率衰減率。

#### 額外平滑處理

如果您使用大量擴增，驗證曲線可能無法僅靠餘弦衰減就變得足夠平滑。使用大量擴增表示訓練資料不足。在這種情況下，不建議使用 Agent Platform Neural Architecture Search，我們建議改用[擴增搜尋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design.md.txt#augmentation_search)。

如果大量擴增不是原因，而您已經嘗試過餘弦衰減，但仍想獲得更多平滑效果，請對 TensorFlow 2 使用 [*exponential-moving-average*](https://github.com/tensorflow/models/blob/master/official/modeling/optimization/ema_optimizer.py#L24)，或對 PyTorch 使用 [*stochastic-weighted-averaging*](https://pytorch.org/docs/stable/optim.html#stochastic-weight-averaging)。請參閱此 [code pointer](https://github.com/tensorflow/models/blob/master/official/modeling/optimization/ema_optimizer.py#L33-L46)，瞭解使用 TensorFlow 2 指數移動平均最佳化工具的範例；並參閱此 [stochastic weighted averaging 範例](https://github.com/google/vertex-ai-nas/blob/main/third_party/medical_3d/monai_trainer.py#L134-L142)，瞭解 PyTorch 的用法。

如果您的試驗準確度／epoch 圖表如下所示：

![Accuray/epoch graph without smoothing applied](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/suggested_workflow_no_smooth_graph.png)

那麼您可以套用上述平滑技術（例如隨機加權平均，或使用指數移動平均），以獲得更一致的圖表，如下所示：

![Accuray/epoch graph with smoothing applied](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/suggested_workflow_smooth_graph.png)

### 記憶體不足（OOM）與學習率相關錯誤

架構搜尋空間可能產生比基準模型大得多的模型。您可能已針對基準模型微調批次大小，但當搜尋期間取樣到較大的模型時，此設定可能會失敗，導致 OOM 錯誤。在這種情況下，您需要減小批次大小。

另一種會出現的錯誤是 NaN（非數字）錯誤。您應降低初始學習率或加入梯度裁剪。

如 [tutorial-2](https://github.com/google/vertex-ai-nas/blob/main/third_party/tutorial/vertex_tutorial2.md) 中所述，如果超過 20% 的搜尋空間模型回報無效分數，請勿執行完整搜尋。我們的代理任務設計工具提供了[評估失敗率的方法。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design.md.txt#model_selection)

## 代理任務設計工具

前面的章節說明了代理任務設計的原則。本節提供三種代理任務設計工具，可根據[不同的設計方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design#proxy_task_examples)自動找出最佳代理任務，並符合[所有需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design.md.txt#proxy_task_requirements)。

### 必要的程式碼變更

您需要先稍微修改訓練器程式碼，讓它能在反覆程序期間與代理任務設計工具互動。[`tf_vision/train_lib.py`](https://github.com/google/vertex-ai-nas/blob/main/tf_vision/train_lib.py) 展示了一個範例。您需要先匯入我們的程式庫：

```python
from google.cloud.visionsolutions.nas.proxy_task import proxy_task_utils
```

在訓練迴圈中開始訓練週期之前，請使用我們的程式庫檢查是否需要提早停止訓練，因為代理任務設計工具希望您這麼做：

```python
if proxy_task_utils.get_stop_training(
    model_dir,
    end_training_cycle_step=<last-training-step-idx done so far>,
    total_training_steps=<total-training-steps>):
  break
```

在訓練迴圈中的每個訓練週期完成後，請更新新的準確度分數、訓練週期開始與結束步驟、訓練週期時間（以秒為單位）以及總訓練步驟數。

```python
proxy_task_utils.update_trial_training_accuracy_metric(
      model_dir=model_dir,
      accuracy=<latest accuracy value>,
      begin_training_cycle_step=<beginning training step for this cycle>,
      end_training_cycle_step=<end training step for this cycle>,
      training_cycle_time_in_secs=<training cycle time (excluding validation)>,
      total_training_steps=<total-training-steps>)
```

請注意，訓練週期時間不應包含驗證分數評估的時間。請確認您的訓練器會頻繁計算驗證分數（評估頻率），以便您有足夠的驗證曲線取樣。如果您使用延遲限制，請在計算延遲後更新延遲指標：

```python
proxy_task_utils.update_trial_training_latency_metric(
          model_dir=model_dir,
          latency=<measured_latency>)
```

模型選擇工具需要為連續反覆載入先前的檢查點。如要啟用重複使用先前檢查點，請在訓練器中加入一個旗標，如 [`tf_vision/cloud_search_main.py`](https://github.com/google/vertex-ai-nas/blob/main/tf_vision/cloud_search_main.py) 所示：

```python
parser.add_argument(
      "--retrain_use_search_job_checkpoint",
      type=cloud_nas_utils.str_2_bool,
      default=False,
      help="True to use previous NAS search job checkpoint."
  )
```

在訓練模型之前載入此檢查點：

```python
if FLAGS.retrain_use_search_job_checkpoint:
    prev_checkpoint_dir = cloud_nas_utils.get_retrain_search_job_model_dir(
        retrain_search_job_trials=FLAGS.retrain_search_job_trials,
        retrain_search_job_dir=FLAGS.retrain_search_job_dir)
    logging.info("Setting checkpoint to %s.", prev_checkpoint_dir)
    # Now set your checkpoint using 'prev_checkpoint_dir'.
```

您還需要與訓練器回報的準確度與延遲值對應的 `metric-id`。如果您的訓練器獎勵（有時是準確度與延遲的組合）與準確度不同，請確認您**也**使用訓練器的 `other_metrics` 回報僅含準確度的指標。例如，以下範例顯示我們預先建置的訓練器回報的僅含準確度指標與延遲指標：

![模型選擇指標](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/model_selection_metrics.png)

### 變異數測量

在[修改訓練器程式碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design.md.txt#code_changes)之後，第一步是[測量訓練器的變異數。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design.md.txt#variance_check)進行變異數測量時，請針對以下項目修改基準訓練設定：

- 將訓練步驟降低到只執行約一小時，且僅使用一或兩張 GPU。我們需要少量完整訓練的樣本。
- 使用餘弦衰減學習率，並將其步驟設為與這些減少後的步驟相同，以便學習率在結束時幾乎降至零。

變異數測量工具會從搜尋空間取樣一個模型，確認此模型可以開始訓練而不產生 OOM 或 NaN 錯誤，使用您的設定執行此模型的五個副本約一小時，然後回報訓練分數的變異數與平滑度。執行此工具的總成本大約與使用您的設定執行五個模型約一小時相同。

執行以下指令來啟動變異數測量工作（您需要一個[服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/environment-setup.md.txt#service-account-setup)）：

```bash
DATE="$(date '+%Y%m%d_%H%M%S')"
project_id=<your project-id>
# You can choose any unique docker id below.
trainer_docker_id=${USER}_trainer_${DATE}
trainer_docker_file=<path to your trainer dockerfile>
region=<your job region such as 'us-central1'>
search_space_module=<path to your search space module>
accelerator_type="NVIDIA_TESLA_V100"
num_gpus=2
# Your bucket should be for your project and in the same region as the job.
root_output_dir=<gs://your-bucket>

####### Variance measurement related parameters ######
proxy_task_variance_measurement_docker_id=${USER}_variance_measurement_${DATE}
# Use the service account that you set-up for your project.
service_account=<your service account>
job_name=<your job name>
############################################################

python3 vertex_nas_cli.py build \
--project_id=${project_id} \
--region=${region} \
--trainer_docker_id=${trainer_docker_id} \
--trainer_docker_file=${trainer_docker_file} \
--proxy_task_variance_measurement_docker_id=${proxy_task_variance_measurement_docker_id}

# The command below passes 'dummy' arguments for the training docker.
# You need to modify them for your own docker.
python3 vertex_nas_cli.py measure_proxy_task_variance \
--proxy_task_variance_measurement_docker_id=${proxy_task_variance_measurement_docker_id} \
--project_id=${project_id} \
--service_account=${service_account} \
--region=${region} \
--trainer_docker_id=${trainer_docker_id} \
--job_name=${job_name} \
--search_space_module=${search_space_module} \
--accelerator_type=${accelerator_type} \
--num_gpus=${num_gpus} \
--root_output_dir=${root_output_dir} \
--search_docker_flags \
dummy_trainer_flag1="dummy_trainer_val"
```

啟動此變異數測量工作後，您會收到一個工作連結。工作名稱應以 `Variance_Measurement` 前置字元開頭。工作 UI 範例如下所示：

![變異數測量工作](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/variance_measurement_job.png)

`variance_measurement_dir` 會包含所有輸出內容，您可以點按 **View logs** 連結查看記錄。此工作預設會在雲端使用一個 CPU 以 *custom job* 的形式在背景執行，然後啟動並管理子 *NAS* 工作。

![自訂工作與 NAS 工作](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/custom_vs_nas_jobs.png)

在 *NAS* 工作底下，您會看到一個名為 `Find_workable_model_<your job name>` 的工作。此工作會對您的搜尋空間取樣以找出一個不會產生任何錯誤的模型。找到這樣的模型後，變異數測量工作會啟動另一個 *NAS* 工作 `<your job name>`，該工作會以您稍早設定的訓練步驟數量執行此模型的五個副本。這些模型訓練完成後，變異數測量工作會測量其分數變異數與平滑度，並在記錄中回報：

![變異數測量記錄](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/variance_measurement_logs.png)

如果變異數很高，您可以[探索此處列出的技術。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design.md.txt#more_smoothness)

### 模型選擇

確認訓練器[沒有高變異數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design.md.txt#variance_measurement)後，接下來的步驟是：

- 找出約 10 個[**相關性候選模型**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design.md.txt#correlation)
- 計算其完整訓練分數，這些分數將在日後計算不同代理任務選項的代理任務相關性分數時做為參考。

我們的工具會**自動且有效率地**找出這些相關性候選模型，並確保它們在準確度與延遲方面都有良好的分數分布，以便未來的相關性計算有良好的基礎。為此，工具會執行以下操作：

- 從您的搜尋空間隨機取樣 `N_begin` 個模型。在此範例中，假設 `N_begin = 30`。工具會以 1/30 的完整訓練時間來訓練它們。
- 拒絕 30 個模型中的五個，這些模型對準確度與延遲的分布沒有更多貢獻。下圖以此為範例。被拒絕的模型以紅點顯示：

![模型選擇範例](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/model_selection_example.png)

- 以 1/25 的完整訓練時間訓練選定的 25 個模型，然後根據目前為止的分數再拒絕五個模型。請注意，這 25 個模型的訓練會從先前的檢查點繼續進行。
- 重複此程序，直到只剩下 `N` 個分布良好的模型。
- 將最後這 `N` 個模型訓練到完成。

`N_begin` 的預設設定為 30，可在 `proxy_task/proxy_task_model_selection_lib_constants.py` 檔案中找到，名稱為 `START_NUM_MODELS`。`N` 的預設設定為 10，可在 `proxy_task/proxy_task_model_selection_lib_constants.py` 檔案中找到，名稱為 `FINAL_NUM_MODELS`。

此模型選擇程序的額外成本計算如下：

    = (30*1/30 + 25*1/25 + 20*1/20 + 15*1/15 + 10*(remaining-training-time-fraction)) * full-training-time
    = (4 + 10*(0.81)) * full-training-time
    ~= 12 * full-training-time

不過，請維持在 `N=10` 設定之上。代理任務搜尋工具稍後會平行執行這 `N` 個模型。因此，請確認您有足夠的 GPU 配額。例如，如果您的代理任務為一個模型使用兩張 GPU，那麼您應至少擁有 `2*N` 張 GPU 的配額。

對於模型選擇工作，請使用與[第二階段完整訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/suggested-workflow.md.txt#nas_data_split)相同的資料集分割，並使用與基準完整訓練相同的訓練器設定。

現在，您可以執行以下指令來啟動模型選擇工作（您需要一個[服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/environment-setup.md.txt#service-account-setup)）：

```bash
DATE="$(date '+%Y%m%d_%H%M%S')"
project_id=<your project-id>
# You can choose any unique docker id below.
trainer_docker_id=${USER}_trainer_${DATE}
trainer_docker_file=<path to your trainer dockerfile>
latency_calculator_docker_id=${USER}_model_selection_${DATE}
latency_calculator_docker_file=${USER}_latency_${DATE}
region=<your job region such as 'us-central1'>
search_space_module=<path to your search space module>
accelerator_type="NVIDIA_TESLA_V100"
num_gpus=2
# Your bucket should be for your project and in the same region as the job.
root_output_dir=<gs://your-bucket>
# Your latency computation device.
target_device_type="CPU"

####### Proxy task model-selection related parameters ######
proxy_task_model_selection_docker_id=${USER}_model_selection_${DATE}
# Use the service account that you set-up for your project.
service_account=<your service account>
job_name=<your job name>
# The value below depends on your accelerator quota. By default
# the model-selection job runs 30 trials. However, depending on
# your quota, you can choose to only run 10 trials in parallel at a time.
# However, lowering this number can increase the overall runtime for the job.
max_parallel_nas_trial=<num parallel trials>
# The value below is the 'metric-id' corresponding to the accuracy ONLY
# metric reported by your trainer. Note that this metric may
# be different from the 'reward'.
accuracy_metric_id=<set accuracy metric id used by your trainer>
latency_metric_id=<set latency metric id used by your trainer>
############################################################

python3 vertex_nas_cli.py build \
--project_id=${project_id} \
--region=${region} \
--trainer_docker_id=${trainer_docker_id} \
--trainer_docker_file=${trainer_docker_file} \
--latency_calculator_docker_id=${latency_calculator_docker_id} \
--latency_calculator_docker_file=${latency_calculator_docker_file} \
--proxy_task_model_selection_docker_id=${proxy_task_model_selection_docker_id}

# The command below passes 'dummy' arguments for trainer-docker
# and latency-docker. You need to modify them for your own docker.
python3 vertex_nas_cli.py select_proxy_task_models \
--service_account=${service_account} \
--proxy_task_model_selection_docker_id=${proxy_task_model_selection_docker_id} \
--project_id=${project_id} \
--region=${region} \
--trainer_docker_id=${trainer_docker_id} \
--job_name=${job_name} \
--max_parallel_nas_trial=${max_parallel_nas_trial} \
--accuracy_metric_id=${accuracy_metric_id} \
--latency_metric_id=${latency_metric_id} \
--search_space_module=${search_space_module} \
--accelerator_type=${accelerator_type} \
--num_gpus=${num_gpus} \
--root_output_dir=${root_output_dir} \
--latency_calculator_docker_id=${latency_calculator_docker_id} \
--latency_docker_flags \
dummy_latency_flag1="dummy_latency_val" \
--target_device_type=${target_device_type} \
--search_docker_flags \
dummy_trainer_flag1="dummy_trainer_val"
```

啟動此模型選擇控制器工作後，您會收到一個工作連結。工作名稱以 `Model_Selection_` 前置字元開頭。工作 UI 範例如下所示：

![模型選擇工作](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/model_selection_job.png)

`model_selection_dir` 包含所有輸出內容。點按 `View logs` 連結查看記錄。此模型選擇控制器工作預設會在 Google Cloud 上使用一個 CPU 以 *custom job* 的形式在背景執行，然後為模型選擇的每次反覆啟動並管理子 *NAS* 工作。

![自訂工作與 NAS 工作](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/custom_vs_nas_jobs.png)

每個子 *NAS* 工作的名稱類似 `<your_job_name>_iter_3`（第 `0` 次反覆除外）。一次只執行一個反覆。在每次反覆中，模型（試驗）數量會減少，訓練時間會增加。在每次反覆結束時，每個 *NAS* 工作會儲存出 `gs://<job-output-dir>/search/filtered_trial_scores.png` 檔案，以視覺方式顯示此次反覆拒絕了哪些模型。您也可以執行以下指令：

```bash
gcloud storage cat gs://<path to 'model_selection_dir'>/MODEL_SELECTION_STATE.json
```

此指令會顯示反覆與模型選擇控制器工作目前狀態的摘要、工作名稱，以及每次反覆的連結：

```bash
{
  "start_num_models": 30,
  "final_num_models": 10,
  "num_models_to_remove_per_iter": 5,
  "accuracy_metric_id": "top_1_accuracy_without_latency",
  "latency_metric_id": "latency_milli_seconds",
  "iterations": [
    {
      "num_trials": 30,
      "trials_to_retrain": [
        "27",
        "16",
        ...,
        "14"
      ],
      "search_job_name": "projects/123456/locations/europe-west4/nasJobs/2111217356469436416",
      "search_job_link": "https://console.cloud.google.com/agent-platform/locations/europe-west4/training/2111217356469436416/cpu?project=my-project",
      "latency_calculator_job_name": "projects/123456/locations/europe-west4/customJobs/6909239809479278592",
      "latency_calculator_job_link": "https://console.cloud.google.com/agent-platform/locations/europe-west4/training/6909239809479278592/cpu?project=my-project",
      "desired_training_step_pct": 2.0
    },
    ...,
    {
      "num_trials": 15,
      "trials_to_retrain": [
        "14",
        ...,
        "5"
      ],
      "search_job_name": "projects/123456/locations/europe-west4/nasJobs/7045544066951413760",
      "search_job_link": "https://console.cloud.google.com/agent-platform/locations/europe-west4/training/7045544066951413760/cpu?project=my-project",
      "latency_calculator_job_name": "projects/123456/locations/europe-west4/customJobs/2790768318993137664",
      "latency_calculator_job_link": "https://console.cloud.google.com/agent-platform/locations/europe-west4/training/2790768318993137664/cpu?project=my-project",
      "desired_training_step_pct": 28.57936507936508
    },
    {
      "num_trials": 10,
      "trials_to_retrain": [],
      "search_job_name": "projects/123456/locations/europe-west4/nasJobs/2742864796394192896",
      "search_job_link": "https://console.cloud.google.com/agent-platform/locations/europe-west4/training/2742864796394192896/cpu?project=my-project",
      "latency_calculator_job_name": "projects/123456/locations/europe-west4/customJobs/1490864099985195008",
      "latency_calculator_job_link": "https://console.cloud.google.com/agent-platform/locations/europe-west4/training/1490864099985195008/cpu?project=my-project",
      "desired_training_step_pct": 101.0
    }
  ]
}
```

最後一次反覆會有最終數量的參考模型，且分數分布良好。這些模型及其分數會用於下一步的代理任務搜尋。如果參考模型的最終準確度與延遲分數範圍看起來優於或接近您現有的基準模型，這對您的搜尋空間來說是一個良好的早期跡象。如果最終準確度與延遲分數範圍明顯比基準模型差，請重新檢視您的搜尋空間。

請注意，如果第一次反覆中有超過 20% 的試驗失敗，請取消模型選擇工作並找出失敗的根本原因。這可能是[搜尋空間或批次大小與學習率設定的問題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design#oom_error)。

> [!NOTE]
> **Note:** 如果您取消父模型選擇控制器（Custom 分頁）工作，則也必須手動取消子 NAS 工作（NAS 分頁）。

#### 使用內部部署延遲裝置進行模型選擇

如要使用內部部署延遲裝置進行模型選擇，請執行 `select_proxy_task_models` 指令，但不要使用延遲 docker 與延遲 docker 旗標，因為您不希望在 Google Cloud 上啟動延遲 docker。接著，使用 [Tutorial 4](https://github.com/google/vertex-ai-nas/blob/main//third_party/tutorial/vertex_tutorial4.md) 中說明的 `run_latency_calculator_local` 指令來啟動內部部署延遲計算器工作。請傳遞 `--controller_job_id` 旗標而非 `--search_job_id` 旗標，並搭配執行 `select_proxy_task_models` 指令後取得的數字模型選擇工作 ID。

#### 繼續模型選擇控制器工作

以下情況需要您*繼續*模型選擇控制器工作：

- 父模型選擇控制器工作已終止（罕見情況）。
- 您*不小心*取消了模型選擇控制器工作。

首先，如果子 *NAS* 反覆工作（NAS 分頁）已在執行，請勿取消它。接著，如要繼續父模型選擇控制器工作，請像先前一樣執行 `select_proxy_task_models` 指令，但這次請傳遞 `--previous_model_selection_dir` 旗標，並將其設為先前模型選擇控制器工作的輸出目錄。繼續執行的模型選擇控制器工作會從該目錄載入先前的狀態，並如先前一樣繼續工作。

### 代理任務搜尋

在找到相關性候選模型及其完整訓練分數後，下一步是使用這些模型來評估不同代理任務選擇的[相關性分數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design.md.txt#correlation)，並選擇最佳代理任務。我們的代理任務搜尋工具可以自動找出代理任務，並提供以下優點：

- 最低的 NAS 搜尋成本。
- 在提供*代理任務搜尋空間*定義後，符合最低相關性需求門檻。

請回想，[搜尋最佳代理任務有三個常見維度](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design.md.txt#proxy_task_examples)，包括：

- 減少訓練步驟數量。
- 減少訓練資料量。
- 縮小模型規模。

您可以建立*離散*代理任務搜尋空間，取樣這些維度，如下所示：

![代理任務搜尋空間網格](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/proxy_task_search_space_grid.png)

上述百分比數字僅做為近似建議與範例。在實務上，您可以選擇任何離散選項。請注意，我們**未將訓練步驟維度納入**上述搜尋空間。這是因為代理任務搜尋工具會根據代理任務選擇找出最佳訓練步驟。以 `[50% 訓練資料，25% 模型規模]` 的代理任務選擇為例。請將訓練步驟數量設為與完整基準訓練相同的數量。在評估此代理任務時，代理任務搜尋工具會啟動相關性候選模型的訓練，監控其目前的準確度分數，並持續計算排序相關性分數（使用參考模型的過去完整訓練分數）：

![相關性與訓練步驟](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/correlation_vs_training_steps.png)

因此，代理任務搜尋工具可以在達到所需的相關性（例如 0.65）後停止代理任務訓練，如果超出搜尋成本配額（例如每個代理任務 3 小時限制），也可以提早停止。因此，您不需要明確搜尋訓練步驟。代理任務搜尋工具會以網格搜尋的方式，逐一評估離散搜尋空間中的每個代理任務，並為您提供最佳選項。

以下是一個 `MnasNet` 代理任務搜尋空間定義範例 `mnasnet_proxy_task_config_generator`，定義於 `proxy_task/proxy_task_search_spaces.py` 檔案中，用來說明如何定義自己的搜尋空間：

```python
# MNasnet training-data size choices.
MNASNET_TRAINING_DATA_PCT_LIST = [25, 50, 75, 95]

# Training data path regex pattern.
_TRAINING_DATA_PATH_REGEX = r"gs://.*/.*"


def update_mnasnet_proxy_training_data(
    baseline_docker_args_map: Dict[str, Any],
    training_data_pct: int) -> Optional[Dict[str, Any]]:
  """Updates MNasnet baseline docker to use a certain training_data_pct."""
  proxy_task_docker_args_map = copy.deepcopy(baseline_docker_args_map)
  # Imagenet training data path looks like:
  # gs://<path to imagenet data>/train-00[0-7]??-of-01024.
  if not re.match(_TRAINING_DATA_PATH_REGEX,
                  baseline_docker_args_map["training_data_path"]):
    raise ValueError(
        "Training data path %s does not match the desired pattern." %
        baseline_docker_args_map["training_data_path"])

  root_path, _ = baseline_docker_args_map["training_data_path"].rsplit("/", 1)
  if training_data_% == 25:
    proxy_task_docker_args_map["training_data_path"] = os.path.join(
        root_path, "train-00[0-1][0-4]?-of-01024*")
  elif training_data_% == 50:
    proxy_task_docker_args_map["training_data_path"] = os.path.join(
        root_path, "train-00[0-4]??-of-01024*")
  elif training_data_% == 75:
    proxy_task_docker_args_map["training_data_path"] = os.path.join(
        root_path, "train-00[0-6][0-4]?-of-01024*")
  elif training_data_% == 95:
    proxy_task_docker_args_map["training_data_path"] = os.path.join(
        root_path, "train-00[0-8][0-4]?-of-01024*")
  else:
    logging.warning("Mnasnet training_data_% %d is not supported.",
                    training_data_pct)
    return None
  proxy_task_docker_args_map["validation_data_path"] = os.path.join(
      root_path, "train-009[0-4]?-of-01024")
  return proxy_task_docker_args_map


def mnasnet_proxy_task_config_generator(
    baseline_docker_args_map: Dict[str, Any]
) -> List[proxy_task_utils.ProxyTaskConfig]:
  """Returns a list of proxy-task configs to be evaluated for MNasnet.

  Args:
    baseline_docker_args_map: A set of baseline training-docker arguments in
      the form of a dictionary of {'key', val}. The different proxy-task
      configs to try can be built by modifying this baseline.

  Returns:
    A list of proxy-task configs to be evaluated for this
    proxy-task search space.
  """
  proxy_task_config_list = []
  # NOTE: Will not search over model-scale for MNasnet.
  for training_data_% in MNASNET_TRAINING_DATA_PCT_LIST:
    proxy_task_docker_args_map = update_mnasnet_proxy_training_data(
        baseline_docker_args_map=baseline_docker_args_map,
        training_data_pct=training_data_pct)
    if not proxy_task_docker_args_map:
      continue
    proxy_task_name = "mnasnet_proxy_training_data_pct_{}".format(
        training_data_pct)
    proxy_task_config_list.append(
        proxy_task_utils.ProxyTaskConfig(
            name=proxy_task_name, docker_args_map=proxy_task_docker_args_map))
  return proxy_task_config_list
```

在此範例中，我們建立了一個簡單的搜尋空間，涵蓋訓練資料百分比 25、50、75 與 95（請注意，100% 訓練資料[不用於第一階段搜尋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/suggested-workflow.md.txt#two_stages)）。`mnasnet_proxy_task_config_generator` 函式會接收訓練 docker 引數的通用基準範本，然後針對每個所需的代理任務訓練資料大小修改這些引數。接著，它會回傳一份 *proxy-task-config* 清單，稍後由代理任務搜尋工具逐一按相同順序處理。每個代理任務設定都有 `name` 與 `docker_args_map`，後者是代理任務 docker 引數的鍵值對應。

您可以自由按照自己的需求實作自己的搜尋空間定義，並設計自己的代理任務搜尋空間，即使超過減少訓練資料或縮小模型規模這兩個維度也沒問題。不過，不建議明確搜尋訓練步驟，因為這會涉及浪費重複運算。請讓代理任務搜尋工具為您處理此維度。

在第一次代理任務搜尋中，您可以嘗試只減少訓練資料（如同 `MnasNet` 範例），並跳過縮小模型規模，因為模型縮放可能涉及 `image-size`、`num-filters` 或 `num-blocks` 等多個參數。在大多數情況下，減少訓練資料（以及對減少訓練步驟的*隱含*搜尋）就足以找到好的代理任務。

請將訓練步驟數量設為完整基準訓練中使用的數量。第一階段代理任務訓練與第二階段完整訓練的設定有所不同。對於代理任務，您應將 `batch-size` 縮減到與完整基準訓練設定相比僅使用 2 張或 4 張 GPU。通常，完整訓練使用 4 張、8 張或更多 GPU，但代理任務僅使用 2 張或 4 張 GPU。另一個差異是[訓練與驗證分割。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/suggested-workflow.md.txt#two_stages)以下是 MnasNet 設定從第二階段完整訓練的 4 張 GPU 改為代理任務搜尋的 2 張 GPU 與不同驗證分割的變更範例：

![代理任務設定](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/proxy_task_config.png)

執行以下指令來啟動代理任務搜尋控制器工作（您需要一個[服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/environment-setup.md.txt#service-account-setup)）：

```bash
DATE="$(date '+%Y%m%d_%H%M%S')"
project_id=<your project-id>
# You can choose any unique docker id below.
trainer_docker_id=${USER}_trainer_${DATE}
trainer_docker_file=<path to your trainer dockerfile>
latency_calculator_docker_id=${USER}_model_selection_${DATE}
latency_calculator_docker_file=${USER}_latency_${DATE}
region=<your job region such as 'us-central1'>
search_space_module=<path to your NAS job search space module>
accelerator_type="NVIDIA_TESLA_V100"
num_gpus=2
# Your bucket should be for your project and in the same region as the job.
root_output_dir=<gs://your-bucket>
# Your latency computation device.
target_device_type="CPU"

####### Proxy task search related parameters ######
proxy_task_search_controller_docker_id=${USER}_proxy_task_search_${DATE}
job_name=<your job name>
# Path to your proxy task search space definition. For ex:
# 'proxy_task.proxy_task_search_spaces.mnasnet_proxy_task_config_generator'
proxy_task_config_generator_module=<path to your proxy task config generator module>
# The previous model-slection job provides the candidate-correlation-models
# and their scores.
proxy_task_model_selection_job_id=<Numeric job id of your previous model-selection>
# During proxy-task search, the proxy-task training is stopped
# when the following correlation score is achieved.
desired_accuracy_correlation=0.65
# During proxy-task search, the proxy-task training is stopped
# if the runtime exceeds this limit: 4 hrs.
training_time_hrs_limit=4
# The proxy-task is marked a good candidate only if the latency
# correlation is also above the required threshold.
# Note: This won't be used if you do not have a latency job.
desired_latency_correlation=0.65
# Early stop a proxy-task evaluation if you already have a better candidate.
# If False, evaluate all proxy-taask candidates.
early_stop_proxy_task_if_not_best=False
# Use the service account that you set-up for your project.
service_account=<your service account>
###################################################


python3 vertex_nas_cli.py build \
--project_id=${project_id} \
--region=${region} \
--trainer_docker_id=${trainer_docker_id} \
--trainer_docker_file=${trainer_docker_file} \
--latency_calculator_docker_id=${latency_calculator_docker_id} \
--latency_calculator_docker_file=${latency_calculator_docker_file} \
--proxy_task_search_controller_docker_id=${proxy_task_search_controller_docker_id}

# The command below passes 'dummy' arguments for trainer-docker
# and latency-docker. You need to modify them for your own docker.
python3 vertex_nas_cli.py search_proxy_task \
--service_account=${service_account} \
--proxy_task_search_controller_docker_id=${proxy_task_search_controller_docker_id} \
--proxy_task_config_generator_module=${proxy_task_config_generator_module} \
--proxy_task_model_selection_job_id=${proxy_task_model_selection_job_id} \
--proxy_task_model_selection_job_region=${region} \
--desired_accuracy_correlation={$desired_accuracy_correlation}\
--training_time_hrs_limit=${training_time_hrs_limit} \
--desired_latency_correlation=${desired_latency_correlation} \
--early_stop_proxy_task_if_not_best=${early_stop_proxy_task_if_not_best} \
--project_id=${project_id} \
--region=${region} \
--trainer_docker_id=${trainer_docker_id} \
--job_name=${job_name} \
--search_space_module=${search_space_module} \
--accelerator_type=${accelerator_type} \
--num_gpus=${num_gpus} \
--root_output_dir=${root_output_dir} \
--latency_calculator_docker_id=${latency_calculator_docker_id} \
--latency_docker_flags \
dummy_latency_flag1="dummy_latency_val" \
--target_device_type=${target_device_type} \
--search_docker_flags \
dummy_trainer_flag1="dummy_trainer_val"
```

啟動此代理任務搜尋控制器工作後，您會收到一個工作連結。工作名稱以 `Search_controller_` 前置字元開頭。工作 UI 範例如下所示：

![代理任務搜尋工作](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/proxy_task_search_job.png)

`search_controller_dir` 會包含所有輸出內容，您可以點按 `View logs` 連結查看記錄。此工作預設會在雲端使用一個 CPU 以 *custom job* 的形式在背景執行，然後為每次代理任務評估啟動並管理子 *NAS* 工作。

![自訂工作與 NAS 工作](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/custom_vs_nas_jobs.png)

每個代理任務 *NAS* 工作的名稱類似 `ProxyTask_<your-job-name>_<proxy-task-name>`，其中 `<proxy-task-name>` 是代理任務設定產生器模組為每個代理任務提供的名稱。一次只執行一個代理任務評估。您也可以執行以下指令：

```bash
gcloud storage cat gs://<path to 'search_controller_dir'>/SEARCH_CONTROLLER_STATE.json
```

此指令會顯示所有代理任務評估的摘要，以及搜尋控制器工作目前狀態、工作名稱與每次評估的連結：

```bash
{
  "proxy_tasks_map": {
    "mnasnet_proxy_training_data_pct_25": {
      "proxy_task_stats": {
        "training_steps": [
          1249,
          2499,
          ...,
          18749
        ],
        "accuracy_correlation_over_step": [
          -0.06666666666666667,
          -0.6,
          ...,
          0.7857142857142856
        ],
        "accuracy_correlation_p_value_over_step": [
          0.8618005952380953,
          0.016666115520282188,
          ...,
          0.005505952380952381
        ],
        "median_accuracy_over_step": [
          0.011478611268103123,
          0.04956454783678055,
          ...,
          0.32932570576667786
        ],
        "median_training_time_hrs_over_step": [
          0.11611097933475001,
          0.22913257125276987,
          ...,
          1.6682701704073444
        ],
        "latency_correlation": 0.9555555555555554,
        "latency_correlation_p_value": 5.5114638447971785e-06,
        "stopping_state": "Met desired correlation",
        "posted_stop_trials_message": true,
        "final_training_time_in_hours": 1.6675102778428197,
        "final_training_steps": 18512
      },
      "proxy_task_name": "mnasnet_proxy_training_data_pct_25",
      "search_job_name": "projects/123456/locations/europe-west4/nasJobs/4173661476642357248",
      "search_job_link": "https://console.cloud.google.com/agent-platform/locations/europe-west4/training/4173661476642357248/cpu?project=my-project",
      "latency_calculator_job_name": "projects/123456/locations/europe-west4/customJobs/8785347495069745152",
      "latency_calculator_job_link": "https://console.cloud.google.com/agent-platform/locations/europe-west4/training/8785347495069745152/cpu?project=my-project"
    },
    ...,
    "mnasnet_proxy_training_data_pct_95": {
      "proxy_task_stats": {
        "training_steps": [
          1249,
          ...,
          18749
        ],
        "accuracy_correlation_over_step": [
          -0.3333333333333333,
          ...,
          0.7857142857142856,
          -5.0
        ],
        "accuracy_correlation_p_value_over_step": [
          0.21637345679012346,
          ...,
          0.005505952380952381,
          -5.0
        ],
        "median_accuracy_over_step": [
          0.01120645459741354,
          ...,
          0.38238024711608887,
          -1.0
        ],
        "median_training_time_hrs_over_step": [
          0.11385884770307843,
          ...,
          1.5466042930547819,
          -1.0
        ],
        "latency_correlation": 0.9555555555555554,
        "latency_correlation_p_value": 5.5114638447971785e-06,
        "stopping_state": "Met desired correlation",
        "posted_stop_trials_message": true,
        "final_training_time_in_hours": 1.533235285929564,
        "final_training_steps": 17108
      },
      "proxy_task_name": "mnasnet_proxy_training_data_pct_95",
      "search_job_name": "projects/123456/locations/europe-west4/nasJobs/2341822328209408000",
      "search_job_link": "https://console.cloud.google.com/agent-platform/locations/europe-west4/training/2341822328209408000/cpu?project=my-project",
      "latency_calculator_job_name": "projects/123456/locations/europe-west4/customJobs/7575005095213924352",
      "latency_calculator_job_link": "https://console.cloud.google.com/agent-platform/locations/europe-west4/training/7575005095213924352/cpu?project=my-project"
    }
  },
  "best_proxy_task_name": "mnasnet_proxy_training_data_pct_75"
}
```

`proxy_tasks_map` 會儲存每次代理任務評估的輸出內容，`best_proxy_task_name` 會記錄搜尋的最佳代理任務。每個代理任務項目都有額外資料，例如 `proxy_task_stats`，會記錄準確度相關性、其 p 值、中位數準確度與中位數訓練時間隨訓練步驟的進度。它也會記錄適用的延遲相關相關性，並記錄停止此工作的原因（例如超出訓練時間限制）以及停止時的訓練步驟。您也可以將 `search_controller_dir` 的內容複製到本機資料夾來以圖表查看這些統計資料，方法是執行以下指令：

```bash
gcloud storage cp gs://<path to 'search_controller_dir'>/* /your/local/dir
```

並檢查圖表影像。例如，下圖顯示最佳代理任務的準確度相關性與訓練時間的關係：

![準確度相關性與訓練時間](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/accuracy_correlation_vs_training_time.png)

搜尋完成且找到最佳代理任務設定後，您必須執行以下操作：

- 將訓練步驟數量設為獲勝代理任務的 `final_training_steps`。
- 將餘弦衰減步驟設為與 `final_training_steps` 相同，以便學習率在結束時幾乎降至零。
- \[選用\] 在訓練結束時執行一次驗證分數評估，這可以節省多次評估成本。

> [!NOTE]
> **Note:** 如果您取消父代理任務搜尋控制器（Custom 分頁）工作，則也應手動取消子代理任務 NAS 工作（NAS 分頁）。

#### 使用內部部署延遲裝置進行代理任務搜尋

如要使用內部部署延遲裝置進行代理任務搜尋，請執行 `search_proxy_task` 指令，但不要使用延遲 docker 與延遲 docker 旗標，因為您不希望在 Google Cloud 上啟動延遲 docker。接著，使用 [Tutorial 4](https://github.com/google/vertex-ai-nas/blob/main/third_party/tutorial/vertex_tutorial4.md) 中說明的 `run_latency_calculator_local` 指令來啟動內部部署延遲計算器工作。請傳遞 `--controller_job_id` 旗標而非 `--search_job_id` 旗標，並搭配執行 `search_proxy_task` 指令後取得的數字代理任務搜尋工作 ID。

#### 繼續代理任務搜尋控制器工作

以下情況需要您*繼續*代理任務搜尋控制器工作：

- 父代理任務搜尋控制器工作已終止（罕見情況）。
- 您*不小心*取消了代理任務搜尋控制器工作。
- 您想在日後（即使已過多日）擴展代理任務搜尋空間。

首先，如果子 *NAS* 反覆工作（NAS 分頁）已在執行，請勿取消它。接著，如要繼續父代理任務搜尋控制器工作，請像先前一樣執行 `search_proxy_task` 指令，但這次請傳遞 `--previous_proxy_task_search_dir` 旗標，並將其設為先前代理任務搜尋控制器工作的輸出目錄。繼續執行的代理任務搜尋控制器工作會從該目錄載入先前的狀態，並如先前一樣繼續工作。

## 最終檢查

代理任務的兩項最終檢查包括獎勵範圍，以及儲存搜尋後分析的資料。

### 獎勵範圍

回報給控制器的獎勵應在 \[1e-3, 10\] 範圍內。如果不是這樣，您可以人為調整獎勵比例以達到此目標。

### 儲存搜尋後分析的資料

您的代理任務程式碼應將任何額外指標與資料儲存到 Cloud Storage 位置，這可能有助於日後分析您的搜尋空間。**我們的 Agent Platform Neural Architecture Search 最多僅支援記錄五個浮點數 `other_metrics`。**任何額外指標都應儲存到 Cloud Storage 位置以供日後分析。
