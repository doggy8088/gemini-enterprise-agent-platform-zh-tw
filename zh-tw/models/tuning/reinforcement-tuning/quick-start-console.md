---
title: "主控台快速入門"
original_title: "Quick start console"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/quick-start-console"
lastmod: "2026-11-20T00:24:58+00:00"
---

> [!WARNING]
>
> This product is a Pre-GA offering, subject to the "Pre-GA Offerings Terms"
> in the General Service Terms section of the
> [Service Specific Terms](https://cloud.google.com/terms/service-terms#1),
> the "Agentic AI Services" terms in the
> [Service Specific Terms](https://cloud.google.com/terms/service-terms#1),
> and the [Additional Terms for Generative AI Preview Products](https://cloud.google.com/trustedtester/aitos).
> Pre-GA products and features may have limited support, and changes to pre-GA
> products and features may not be compatible with other pre-GA versions.
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).
>
>
> These Pre-GA products are in various stages of internal testing and review.
> As such, **do not use proprietary, sensitive, or other confidential data
> with these products**. These products are made available to Customers
> solely for limited testing and evaluation, and may not be used for commercial
> or production purposes.

本頁將逐步引導你在 Google Cloud 主控台中，完成 Gemini 模型強化學習微調的端到端工作流程：建立微調工作、檢查其狀態、擷取已微調模型的端點，以及對該端點執行推論。
如要使用 Agent Platform API 完成這些工作，請參閱
[API 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/quick-start.md.txt)。

開始之前，請先參閱
[關於強化學習微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning.md.txt)，
了解這項功能、支援的模型與支援的區域總覽。

## 建立強化學習微調工作

如要使用 Google Cloud 主控台建立強化學習微調工作，請執行下列步驟：

1. 在 Google Cloud 主控台中，前往 **Models \> Tuning** 頁面。

   [前往 **Tuning**](https://console.cloud.google.com/agent-platform/tuning)
2. 按一下 **Create tuned model**。

3. 在 **Model details** 區段中，設定下列項目：

   1. 在 **Tuning method** 下，選取 **Reinforcement learning fine tuning**。
   2. 在 **Tuned model name** 欄位中，輸入已微調模型的名稱（例如 `my-rl-tuned-model`）。
   3. 在 **Base model** 下，選取 **Tune a foundation model**。
   4. 在 **Base model** 下拉式清單中，選取要微調的模型（例如 `gemini-3.5-flash`）。
   5. 在 **Region** 下拉式清單中，選取微調工作執行的區域（例如 `us-central1 (Iowa)`）。產生的已微調模型會由 `us` 多區域端點提供服務。如需支援的微調與服務區域完整清單，請參閱[支援的模型與區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning.md.txt#supported-models-and-regions)一節。
   6. 選填：展開 **Advanced options** 以自訂超參數：
      - **Number of epochs**：訓練週期數（例如 `15`）。
      - **Learning rate multiplier**：用於調整學習率的乘數（例如 `1.0`）。
      - **Adapter size**：參數高效微調的轉接器大小（例如 `16`）。
      - **Samples per prompt**：模型在訓練期間為每個提示詞生成的候選回應數量（例如 `16`）。
      - **Thinking level**：推理模型的思考等級（例如 `HIGH`）。
      - **Batch size**：每個批次的訓練範例數量（例如 `32`）。
      - **Checkpoint interval**：儲存中繼檢查點的頻率（以步數計）（例如 `5`）。
      - **Max output token**：每個樣本生成的輸出 token 數量上限（例如 `32768`）。
      - **Evaluate interval**：對驗證資料集執行評估的頻率（以步數計）（例如 `5`）。
   7. 按一下 **Continue**。
4. 在 **Reward configuration** 區段中，設定一或多個獎勵函式，在訓練期間為模型回應評分：

   1. 在 **Reward name** 欄位中，輸入獎勵函式的專屬名稱（例如 `my_reward_function_name`）。監控檢視畫面中發出的指標會以此名稱作為前置詞。
   2. 在 **Reward type** 下拉式清單中，選取評分器類型：
      - **String match reward**：使用完全比對或規則運算式，將生成的文字與參考內容進行評估。
      - **LLM based reward**：使用 Gemini 模型作為自動評分器，根據評估提示詞為回應評分。
      - **Python function based reward**：在安全的沙箱中執行自訂 Python 程式碼來評估回應。
      - **Fully customizable reward via Cloud Run**：呼叫託管於 Cloud Run 的外部 HTTP 端點來評估回應。
   3. 設定所選獎勵類型的相關設定。例如，針對 Cloud Run 獎勵：

      - 在 **Cloud Run URI** 欄位中，輸入已部署服務的 HTTPS URI（例如 `https://my.cloud.run.uri`）。
      - 在 **Parse type** 欄位中，選取 `IDENTITY`。

      或者，針對字串比對獎勵：
      - 在 **Parse type** 欄位中，選取 `REGEX_EXTRACT` 或 `IDENTITY`。如果選取 `REGEX_EXTRACT`，請在 **Regex extract expression** 中輸入規則運算式（例如 `\text{(.*)}`）。
      - 在 **Wrong answer reward** 欄位中，輸入回應不正確時的懲罰值（例如 `-1`）。
      - 在 **Correct answer reward** 欄位中，輸入回應正確時的分數（例如 `1`）。
      - 在 **String match expression type** 下，選取 **String match** 或 **JSON match**。
      - 在 **Match operation** 下拉式清單中，選取比對邏輯（例如 **Exact match**）。
      - 在 **Expression** 欄位中，輸入參考運算式（例如 `references.reference`）。
   4. 在 **Reward weight** 欄位中，輸入此獎勵函式的相對權重（例如 `1`）。

   5. 按一下 **Done**。

   6. 選填：如要定義複合獎勵，請按一下 **+ Add another reward**，並設定其他獎勵函式。你最多可以新增 16 個獎勵函式，並為每個函式指派相對權重。

   7. 按一下 **Continue**。

5. 在 **Test reward (Optional)** 區段中，在啟動微調工作之前，先驗證你的獎勵設定：

   1. 在 **Training Example** 欄位中，輸入包含 `contents` 與 `references` 的範例 JSON 物件。
   2. 在 **Sample model response** 欄位中，輸入候選回應，或按一下 **Generate from Training Example**，使用基礎模型生成範例回應。
   3. 按一下 **Test**。
   4. 驗證測試狀態（**Success**；複合獎勵中的個別子任務失敗時為 **Partial success**；或 **Error: Subtask**），並檢查計算出的分數。按一下 **See individual reward
      information**（子任務回報錯誤時按一下 **See debug info**），開啟側邊抽屜，查看每個獎勵的分數、錯誤訊息與偵錯記錄。
   5. 按一下 **Continue**。
6. 在 **Tuning dataset** 下，指定存放在
   Cloud Storage 中的資料集檔案：

   1. 在 **Training dataset** 欄位中，輸入訓練資料集 JSONL 檔案的 Cloud Storage URI（例如 `gs://path/to/my/training_dataset.jsonl`）。
   2. 在 **Validation dataset** 欄位中，輸入驗證資料集 JSONL 檔案的 Cloud Storage URI（例如 `gs://path/to/my/eval_dataset.jsonl`）。
   3. 按一下 **Start tuning**。

## 檢查強化學習微調工作狀態

按一下 **Start tuning** 後，主控台會重新導向至
[**Models \> Tuning**](https://console.cloud.google.com/agent-platform/tuning) 頁面。微調工作表格會在清單頂端附近顯示你剛建立的工作，並包含下列詳細資訊：

- **Model name**：你為已微調模型指定的顯示名稱。
- **Status**：微調工作目前的狀態（例如 **Pending**、**Running** 或 **Succeeded**）。
- **Method**：`Reinforcement Learning`。
- **Base model**：基礎模型或預先微調的模型。
- **Region**：微調工作執行所在的位置。

按一下模型名稱，即可開啟微調工作詳細資訊頁面。該頁面提供下列分頁：

- **Monitor**：呈現微調進度與互動式指標圖表：
  - **Tuning progress**：顯示工作正在執行或已完成。
  - **Combined charts**：提供驗證資料集時，訓練與驗證曲線（例如 `/train_mean_reward` 與 `/eval_mean_reward`）會繪製在同一張圖表上。
  - **Collapsible chart groups**：指標圖表會整理成群組，包括一般微調指標（平均獎勵、生成 token 長度、思考 token 長度、取樣延遲與獎勵延遲），以及以 `${reward_name}` 為前置詞的個別獎勵指標。
  - **Checkpoint annotations**：微調期間儲存的中繼檢查點會沿著訓練時間軸直接標註在圖表上。
  - **Filter bar**：使用篩選列依名稱搜尋指標，或依類別篩選（`Show Category`）。篩選時，篩選列會固定在檢視畫面頂端。
  - **Checkpoints table**：列出已儲存的中繼檢查點及其步數與指標值。使用欄選取器選擇要顯示的欄。
- **Dataset**：顯示資料集詳細資訊、範例對話與參考值。
- **Details**：摘要列出工作設定，包括基礎模型、微調方法、超參數與獎勵設定。在獎勵設定卡片上按一下 **View
  details**，即可查看非預設的參數值。

如需發出指標的完整清單與解讀方式，請參閱
[指標與監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/job-status-metrics-monitoring.md.txt)
頁面。

### 訓練時間

訓練時間會受下列因素影響：

- **訓練與驗證資料集大小**：詳情請參閱[強化學習微調的微調資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/tuning-dataset)。
- **超參數**：包括 `samplesPerPrompt`、批次大小、訓練週期數與學習率乘數。詳情請參閱[強化學習微調的超參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/hyperparameters)。

視你的設定而定，Gemini 強化學習微調工作可能需要數小時到數天才能完成。

## 取得已微調模型的端點

微調工作達到 **Succeeded** 後，模型檢查點會部署到端點。你可以直接在 Google Cloud 主控台中查看與管理已部署的已微調模型：

1. 在微調工作詳細資訊頁面的標頭中，按一下 **View model details**。**Model Registry** 頁面會開啟，並顯示已微調模型的詳細資訊。
2. 在模型詳細資訊頁面上，找到 **Deploy \& test** 分頁，查看已部署端點的資源路徑（格式為 `projects/{PROJECT_ID}/locations/{LOCATION}/endpoints/{ENDPOINT_ID}`）。
3. 或者，在微調工作詳細資訊頁面的 **Monitor** 分頁上，找到 **Checkpoints** 表格來查看中繼檢查點。你可以獨立部署與評估個別檢查點。

如果微調工作在 `us-central1` 執行，已微調模型會由 `us` 多區域端點提供服務。

## 在已微調模型上執行推論

如要直接在 Google Cloud 主控台中測試已微調模型並對其執行推論，請執行下列操作：

1. 在微調工作詳細資訊頁面的標頭中，按一下 **Test**。

   Agent Studio 會開啟，並預先選取你的已微調模型。
2. 在提示詞欄位中，輸入輸入提示詞（例如 `"Why is the sky
   blue?"`，或你目標領域中的問題）。

3. 按一下 **Run**（或 **Send**）以生成回應。

4. 檢視生成的輸出，評估模型遵循目標推理風格、格式與獎勵目標的程度。

## 後續步驟

- 進一步了解[強化學習微調工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job.md.txt)。
- 探索支援的[獎勵函式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/reward-functions.md.txt)。
- 設定強化學習的[超參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/hyperparameters.md.txt)。
- 了解如何追蹤[指標與監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/job-status-metrics-monitoring.md.txt)。
- 試用 [API 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/quick-start.md.txt)，以程式化方式建立微調工作。
