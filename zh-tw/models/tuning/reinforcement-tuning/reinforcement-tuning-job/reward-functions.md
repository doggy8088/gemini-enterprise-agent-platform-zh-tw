---
title: "獎勵函式"
original_title: "Reward Functions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/reward-functions"
lastmod: "2026-11-20T00:25:30+00:00"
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

獎勵函式會在強化學習微調期間，為每個模型回應給出數值分數。獎勵訊號正是強化學習最佳化的目標，因此其品質直接決定微調品質。所有獎勵都會裁剪至 `[-1, 1]` 範圍；超出該範圍的值都會被裁剪。

本頁說明每種支援的獎勵類型、設計獎勵的建議做法，以及如何在啟動微調工作之前驗證獎勵設定。強化學習微調支援下列獎勵類型：

- [String matching reward](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/reward-functions.md.txt#string-matching-reward)
- [Gemini-based autorater reward](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/reward-functions.md.txt#gemini-based-autorater-reward)
- [Code execution reward](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/reward-functions.md.txt#code-execution-reward)
- [Fully customizable reward through Cloud Run](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/reward-functions.md.txt#cloud-run-reward)

你也可以使用**複合獎勵**，將最多 16 個這類獎勵函式結合起來，並為每個評分器設定權重。

## Known restrictions

下列逾時適用於各獎勵類型：

| Reward type | Timeout |
|---|---|
| String matching | No strict timeout |
| Code execution | 100 seconds for every `evaluate` method call |
| Gemini-based autorater | 1-minute timeout when waiting for an LLM rating response |
| Cloud Run | 5-minute timeout for every trigger |

## Configure rewards in the Google Cloud console

當你在 Google Cloud 控制台的 **Models \> Tuning** 底下建立強化學習微調工作時，**Reward configuration** 步驟可讓你設定單一或複合獎勵：

1. 輸入 **Reward name**，並從下拉式選單中選擇 **Reward type**：

   - **String matching reward** ：設定 **Parse type**（例如正規表示式擷取）、**Match operation**（例如 **Exact match** ）與目標 **Expression**，以及答對與答錯的獎勵。
   - **LLM based reward**：提供 autorater 提示詞，並設定 autorater 輸出的解析與評分方式。
   - **Python function based reward**：直接在內嵌編輯器中輸入自訂 Python 評估程式碼，或上傳 Python 檔案。
   - **Fully customizable reward via Cloud Run**：提供你的 Cloud Run 服務的 URI。
2. 為獎勵卡片指定 **Reward weight**。

3. 按一下 **Done**。

4. 如要設定複合獎勵，按一下 **+ Add another reward**（最多 16 個獎勵）。每張摺疊的獎勵卡片會顯示其設定的權重，表單也會顯示總權重摘要。

## String matching reward

API spec: [`ReinforcementTuningStringMatchRewardScorer`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs.md.txt#ReinforcementTuningStringMatchRewardScorer)

字串比對獎勵是一種便利的設定，可將模型生成的回應與已知標準答案進行評估。它特別適合數學問題這類任務，因為每個問題都有已知的標準答案。

由於模型可能會先輸出思維鏈推理或其他文字，才給出你想與標準答案比對的最終答案，因此字串比對評分器支援解析器函式，可使用正規表示式擷取來處理模型生成的輸出。接著你再定義如何將正規表示式擷取出的模型回應與標準答案比對。標準答案是透過 `references` 中的一個欄位提供，你在建立訓練與驗證檔案時，於每個範例中填入該欄位。

如需設定結構描述，請參閱
`ReinforcementTuningStringMatchRewardScorer` API spec。如需 `references` 欄位的詳細資訊，請參閱
[Tuning dataset](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/tuning-dataset.md.txt#the-references-field)
頁面。

## Gemini-based autorater reward

API spec: [`ReinforcementTuningAutoraterScorer`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs.md.txt#ReinforcementTuningAutoraterScorer)

以 Gemini 為基礎的 autorater 獎勵是一種便利的設定，可將模型生成的回應與 LLM-as-a-judge 的回饋進行評估。例如，你可能希望模型以某種語氣輸出回應，而該語氣由 autorater（LLM-as-a-judge）判定。

此獎勵支援兩種模式：

- autorater 可以直接輸出一個數值分數，作為強化學習的回饋。
- autorater 可以輸出一個判定結果，經解析後與預先定義的模式比對。

autorater 也可以輸出其思維鏈推理，因此你可以比照字串比對獎勵的方式，解析回應中的某個區段。例如，autorater 可以輸出
`blahblahblah <answer>Yes</answer>` 或 `blahblahblah <answer>No</answer>`，你可以建立一個解析函式，擷取 autorater 回應中位於
`<answer>` 與 `</answer>` 之間的內容。接著你可以將 autorater 輸出與預先定義的表示式比對，該表示式將 `Yes` 對應為 `+1` 分，並將任何未比對成功的值（例如 `No`）對應為 `-1` 分。

下列 autorater 設定範例會篩選出 `<answer>` 標籤之間的文字，並將 `Yes` 對應為 `+1`、將任何其他值對應為 `-1`：

```json
{
  "autoraterResponseParseConfig": {
    "parseType": "REGEX_EXTRACT",
    "regexExtractExpression": "<answer>(.*?)</answer>"
  },
  "exactMatchScorer": {
    "expression": "Yes",
    "correctAnswerReward": 1.0,
    "wrongAnswerReward": -1.0
  }
}
```

## Code execution reward

API spec: [`ReinforcementTuningCodeExecutionRewardScorer`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs.md.txt#ReinforcementTuningCodeExecutionRewardScorer)

程式碼執行獎勵設定可讓你提供使用者自訂的
Python 程式碼來評估模型回應，無須架設 Cloud Run 服務。請實作一個具有下列簽章的 `evaluate` 函式：

```python
def evaluate(example: dict[str, Any], response: dict[str, Any]) -> float:
  ...
```

該函式會收到下列參數：

- `example`：ProtoJSON 格式的 [`ReinforcementTuningExample`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs.md.txt#ReinforcementTuningExample)（也就是與訓練或驗證資料集中的一行相同的格式，但鍵必須使用 camel case）。只要在訓練或驗證資料集中有設定，系統指示（`example.get("systemInstruction")`）與 references（`example.get("references")`）也會包含在 `example` 中。
- `response`：ProtoJSON 格式的 [`Content`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content.md.txt)（也就是鍵必須使用 camel case），與 Gemini 模型的線上預測回應相同。

該函式必須傳回一個 float，之後會裁剪至
`[-1, 1]` 範圍。

實作範例：

```python
def evaluate(example, response) -> float:
  response_str = response.get("parts", [])[0]["text"]
  references = example.get("references", {})

  if response_str == references.get("concise_answer"):
    return 1.0
  return -1.0
```

### Supported libraries

除了 Python 標準函式庫之外，程式碼執行沙箱中還提供下列 Python 函式庫：

- `cv2`
- `matplotlib`
- `mpmath`
- `numpy`
- `pandas`
- `seaborn`
- `sklearn`
- `statsmodels`
- `sympy`

### Timeouts and resource limits

每次 `evaluate` 呼叫都有 100 秒的逾時。逾時的呼叫會重試數次。如果呼叫在多次重試後仍持續逾時，該樣本會從獎勵計算中捨棄。

請使用
`ValidateReinforcementTuningReward` API 測試你的程式碼（請參閱
[Validate a reward configuration](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/reward-functions.md.txt#validate-a-reward-configuration)），並以讓程式碼執行時間遠低於 100 秒為目標，以獲得最佳效能。

程式碼執行環境為每次叫用提供 1 CPU 與 1 GB 記憶體。

## Fully customizable reward through Cloud Run

API spec: [`ReinforcementTuningCloudRunRewardScorer`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs.md.txt#ReinforcementTuningCloudRunRewardScorer)

Cloud Run 獎勵設定可讓你實作完全自訂的評分邏輯。你的 Cloud Run 服務必須實作下列 HTTP 契約。

**HTTP method:** `POST`

**Request body** (`application/json`)：

```json
{
  "example": { "object(RLFTExample)" },
  "response": { "object(Content)" },
  "metadata": {
    "step": int,
    "tuningJobId": int64
  }
}
```

`example` 是 ProtoJSON 格式的 `ReinforcementTuningExample`，而
`response` 是 ProtoJSON 格式的 `Content`。

**Response body** (`application/json`)：

```json
{
  "reward": float,
  "...": {}
}
```

### Example request

```json
{
  "example": {
    "contents": [
      {
        "role": "user",
        "parts": [
          { "text": "What is the capital of France?" }
        ]
      }
    ],
    "references": {
      "answer": "Paris"
    }
  },
  "response": {
    "parts": [
      { "text": "London" }
    ]
  },
  "metadata": {
    "step": 1,
    "tuningJobId": 123456789
  }
}
```

### Example response

```json
{
  "reward": -1.0
}
```

### Set up Identity and Access Management permissions

如要允許微調工作叫用你的 Cloud Run 服務，請設定下列 IAM 權限：

- 你需要對你的 Cloud Run 服務具備 `roles/run.admin` 權限，才能為其授予額外的 IAM 權限。
- Gemini Enterprise Agent Platform Secure Fine Tuning Service Agent（`service-<var>PROJECT_NUMBER</var>@gcp-sa-vertex-tune.iam.gserviceaccount.com`）必須取得叫用你的 Cloud Run 服務的權限（例如，在 IAM 中授予 `roles/run.invoker`）。

### Timeouts and retries

Cloud Run 服務處理每個獎勵計算請求最多允許 **300 秒**。發生請求錯誤時，服務會以指數退避方式重試（例如在 2、4、8、16 與 32 秒後），直到放棄為止。如果在耗盡所有重試後仍未傳回有效回應，獎勵會標記為 `NaN`。

## Reward design recommendations

下列各節說明設計獎勵函式的最佳做法，以產生校準良好的訊號供強化學習微調使用。

### Reward scale

每個單一獎勵都必須位於 `[-1, 1]` 的尺度上。超出此範圍的獎勵值會被裁剪。

### Characteristics of an effective reward

設計你的獎勵函式時，應具備下列特性：

- **與目標結果一致**，並與人類偏好良好校準。
- **清晰且一致。** 例如，來自高變異 autorater 獎勵的訊號，會讓模型難以有效收斂。
- **對無效輸出具備穩健性。** 例如，當模型生成無效輸出時，獎勵應能傳回低值，而不是當機並傳回 `NaN`，如此微調工作才會對那些生成結果施加懲罰。如果你的獎勵叫用中有超過 80% 發生錯誤（RPC 錯誤、傳回 `NaN`），微調工作會自動停止。
- **設計上要防止獎勵駭取（reward hacking）。** 避免讓模型能鑽漏洞、在沒有真正良好表現的情況下取得高獎勵的設定。

## Validate a reward configuration

API spec: [`ValidateReinforcementTuningReward`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/validateReinforcementTuningReward.md.txt)

微調工作可能所費不貲，而獎勵對微調工作的成效至關重要。請在啟動微調工作之前驗證你的獎勵設定：

- 在 Google Cloud 控制台中測試獎勵的有效性與穩健性，或呼叫 `ValidateReinforcementTuningReward` API。解析錯誤、未處理的邊界情況或無效的程式碼片段等小錯誤，都可能讓你的獎勵與微調失效。
- 使用自訂獎勵，在資料集的樣本上執行一次評估。當獎勵對資料集而言不是太難（獎勵幾乎總是 `0`）就是太簡單（獎勵幾乎總是 `1`）時，強化學習的效果會較差。

### Validate in the Google Cloud console

在 **Create a tuned model** 精靈的 **Test reward (Optional)** 步驟中：

1. 在 **Training Example** 編輯器中，輸入一行包含 `systemInstruction`、`contents` 與 `references` 的範例 JSON 資料集行。
2. 在 **Sample model response** 欄位中，輸入範例回應，或按一下 **Generate from Training Example**，讓基礎模型生成範例回應。
3. 按一下 **Test**，以範例評估你的獎勵設定。
4. 查看產生的狀態橫幅（**Success** 、複合獎勵中個別子任務失敗時的 **Partial success**，或 **Error: Subtask** ）與整體分數。按一下 **See individual reward information**（或子任務回報錯誤時的 **See debug
   info**），開啟側邊抽屜，檢視每個獎勵的分數、錯誤訊息與偵錯記錄。

### Validate by using the REST API

`ValidateReinforcementTuningReward` API 預期會收到一個 `sampleResponse`（類型為 `Content`，通常取自 Gemini 模型輸出）、一個
`RLFTExample`，以及 `singleRewardConfig` 或 `compositeRewardConfig` 其中之一。如果傳回的結果包含錯誤或 `NaN`，就表示你的獎勵設定有問題，需要在執行實際微調工作之前先處理。

```bash
curl -i -X POST \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  "https://us-central1-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/us-central1/tuningJobs:validateReinforcementTuningReward" \
  -d @validate_reward_request.json
```

將 `<var>PROJECT_ID</var>` 替換為你的 Google Cloud 專案 ID。

## What's next

- [準備微調資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/tuning-dataset.md.txt)，並為你的獎勵函式填入 `references` 欄位。
- [設定超參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/hyperparameters.md.txt)。
- [監控工作狀態與指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/job-status-metrics-monitoring.md.txt)，包含複合獎勵的個別獎勵指標。
- 依照 [Google Cloud 控制台快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/quick-start-console.md.txt) 或 [API 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/quick-start.md.txt)，建立你的第一個強化學習微調工作。
