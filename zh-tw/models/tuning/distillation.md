---
title: "模型蒸餾"
original_title: "Distillation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/distillation"
lastmod: "2026-09-16T08:32:32+00:00"
---

> [!NOTE]
>
> **Early access**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

**Gemini Distillation Service**（Distillation）讓使用者能訓練出更小、更有效率的「學生」模型，運用較大型、能力較強的「教師」模型的輸出與推理模式。雖然前沿模型定義了 AI 的尖端水準，但對特定的企業使用案例而言可能配置過剩。模型蒸餾彌補了這道差距，讓較小的模型能達到更深層的推理水準，同時實現生產級的效率（更低的延遲與成本）。

> [!IMPORTANT]
> **Important:** This service is in early access and is intended for experimentation and development only. Don't use models distilled during this phase in production environments.

與僅使用最終文字輸出的標準監督式微調（SFT）不同，模型蒸餾會運用：

- **教師回應**：最終的文字輸出。
- **原始思考過程**：教師模型產生的內部推理路徑。

## 支援的模型

在搶先體驗期間，Distillation 支援下列模型：

- **教師模型**：`gemini-3.1-pro`
- **學生模型**：`gemini-2.5-flash`

![A flowchart illustrating a 5-step AI model distillation process. Step 1: Input
Dataset (GCS) takes a Prompt Dataset (JSONL) and an optional Validation Dataset.
Step 2: Data Ingestion & Preparation involves Format Validation and Sharding for
Parallel Processing. Step 3: Teacher Model Inference uses the Teacher model
(Gemini 3.1 Pro) to generate a high-quality labeled dataset consisting of
Detailed Responses and Internal Reasoning Paths. Step 4: Distillation Training
uses the Student model (Gemini 2.5 Flash), which learns to mimic the Teacher's
thinking process using responses, reasoning patterns, and distributions. Step 5:
Output: Distilled Model Creation produces three items: a Final Distilled Model
registered to the Model Registry, 10 Intermediate Checkpoints registered for
evaluation, and automatically created Agent Platform Prediction Endpoints for the
checkpoints.](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/distillation-1.png)

圖 1. Gemini Distillation Service 運作方式的系統示意圖。

## 適用的使用案例

在下列情境中，建議優先採用模型蒸餾，而非標準提示或監督式微調（SFT）：

- **高流量、對延遲敏感的應用程式**：當您的應用程式需要 Pro 等級模型的推理能力，但必須符合嚴格的延遲 SLA 或預算限制，而必須使用 Flash 等級模型時。
- **缺乏真值資料（SFT 不可行）**：當您擁有大量使用者提示詞或查詢資料集，卻缺乏人工標記或產生標準 SFT 所需高品質真值答案的資源時。
- **複雜的推理任務**：涉及多步驟邏輯、高度技術性文件摘要，或基礎 Flash 模型難以勝任、但 Pro 模型能成功處理的複雜程式設計任務。
- **顯著的成效差距**：當教師模型在您的特定任務上大幅優於基礎學生模型，能在蒸餾過程中提供明確的知識轉移空間時。

## 前置需求與專案設定

開始模型蒸餾工作之前，請確保您的 Google Cloud 環境已正確設定：

1. **申請加入許可清單**：確保您的 Google Cloud 專案 ID 已加入 Gemini Distillation Service 搶先體驗的許可清單。請聯絡您的 Google 業務代表，將您的專案加入許可清單。
2. **啟用 API**：在您的 Google Cloud 專案中啟用 Agent Platform API。
3. **設定 IAM 角色權限**：您必須擁有 Agent Platform Administrator（`roles/aiplatform.admin`）IAM 角色。
4. **設定區域**：模型蒸餾工作必須在 `us-central1` 區域執行。

## 資料集準備

這項服務的一大特色是使用**僅含提示詞的資料集**。由於教師模型會在蒸餾過程中產生目標輸出，您不需要提供預期答案。

### 資料集需求

資料集必須採用 JSON Lines（JSONL）格式，並儲存在 Cloud Storage 值區中。每個項目除了必須符合 [Gemini 微調資料集格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-supervised-tuning-prepare#dataset-example)之外，還須符合下列要求：

- **系統指令**：您可以加入選用的 `systemInstruction` 欄位（角色為 'system'），用來定義系統提示詞。
- **輸入**：contents 欄位（角色為 'user'）是主要輸入，必填。
- **多輪提示詞**：您可以在 'user' 與 'model' 角色之間交替，但序列中的最後一個項目必須是 'user'。

  > [!NOTE]
  > **注意：** 多輪範例的品質驗證有限，使用時請謹慎。

以下是兩個 `dataset.jsonl` 檔案範例：

    {
      "contents": [
        {
          "role": "user",
          "parts": [
            {
              "text": "You're the artist here. Choose as many strands of thread as you like, as long as you're using three or more. Go for color combinations that you think would make a pretty pattern. Get creative! If you only use one color of thread, you won't be able to create a pattern.\n\nProvide a summary of the article in two or three sentences:\n\n"
            }
          ]
        }
      ]
    },

    {
      "contents": [
        {
          "role": "user",
          "parts": [
            {
              "text": "You're the artist here. Choose as many strands of thread as you like, as long as you're using three or more. Go for color combinations that you think would make a pretty pattern. Get creative! If you only use one color of thread, you won't be able to create a pattern.\n\nProvide a summary of the article in two or three sentences:\n\n"
            }
          ]
        },
        {
          "role": "model",
          "parts": [
            {
              "text": "Choose several strands of embroidery thread in a variety of colors."
            }
          ]
        },
        {
          "role": "user",
          "parts": [
            {
              "text": "You will need one egg (raw or hard boiled but hard boiled is best) and one spoon for each person participating in the race. You might even like to use dyed Easter eggs as something special for Easter. It's best to have this race on grass or some other soft surface, to give dropped eggs a chance!"
            }
          ]
        }
      ]
    }

### 最佳做法

建立資料集時，請遵循下列準則：

- **規模**：建議至少 1,000 個範例，才能獲得明顯的品質提升。
- **多樣性**：確保您的提示詞涵蓋生產流量中預期出現的邊界案例與各種長度。

## 設定模型蒸餾請求

模型蒸餾工作需要同時設定教師的生成行為，以及學生的訓練超參數。

### 設定教師模型的生成行為

您必須定義教師模型如何回應您的資料集。學生模型的品質直接取決於教師輸出的品質。如要設定教師模型的生成行為，請設定 `candidateCount`：

- `candidateCount`：要產生的回應變化數量。（範例：`4`。範圍 `[1, 5]`）。如果請求中未指定，將使用預設值 `4`。

### 設定模型蒸餾超參數

模型蒸餾超參數控制學生模型的訓練過程。如要進一步瞭解 Gemini Enterprise Agent Platform 中的超參數，請參閱監督式微調指南的[「建立微調工作」一節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-use-supervised-tuning#create_a_text_model_supervised_tuning_job)。

建立模型蒸餾工作時，必須設定下列超參數：

- `epochCount`：學生模型迭代整個資料集的次數。（範例：`20`。範圍 `[1, 100]`）。未指定時，將使用預設值 `4`。
- `learningRateMultiplier`：調整學生模型的基礎學習率。（範例：`2.0`。範圍 `[0.25, 4]`）。未指定時，將使用預設值 `1`。

## 開始模型蒸餾工作

在搶先體驗期間，您可以使用 REST 版 Agent Platform API 提交並監控模型蒸餾工作。您可以發起[新的模型蒸餾工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/distillation#create-a-new-distillation-job)，或對已蒸餾的模型檢查點[執行持續微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/distillation#perform-continuous-tuning)。

### 建立新的模型蒸餾工作

建立一個名為 `request.json` 的 JSON 檔案，其中包含您的工作設定。在下列範例中，教師的生成設定巢狀置於 `hyperParameters` 欄位內：

    {
        "description": "Distillation testing job.",
        "baseModel": "gemini-2.5-flash",
        "tunedModelDisplayName": "flash-distillation-run-1",
        "distillationSpec": {
            "promptDatasetUri": "gs://your-bucket/path/to/prompt_dataset.jsonl",
            "validationDatasetUri": "",
            "base_teacher_model": "gemini-3.1-pro-preview",
            "hyperParameters": {
                "epochCount": "20",
                "learningRateMultiplier": 2.0,
                "generation_config": {
                  "candidateCount": 5
                }
            }
        }
    }

使用 `curl` 提交工作：

    curl -X POST \
      -H "Content-Type: application/json" \
      -H "Authorization: Bearer $(gcloud auth print-access-token)" \
      https://us-central1-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/us-central1/tuningJobs \
      -d @request.json

### 執行持續微調

如果您想從先前蒸餾的模型檢查點繼續微調，請在 `request.json` 檔案中加入 `preTunedModel` 區塊。持續微調僅支援先前蒸餾的模型檢查點，且須使用相同的基礎學生模型。先前經過監督式微調的模型檢查點（即使使用相同的基礎學生模型）不受支援。

以下範例示範如何為先前蒸餾的模型檢查點設定持續微調：

    {
        "description": "Continuous distillation testing job.",
        "preTunedModel": {
          "tunedModelName": "projects/YOUR_PROJECT_ID/locations/us-central1/models/PRETUNED_MODEL_ID@1",
          "checkpointId": "1",
          "baseModel": "gemini-2.5-flash"
        },
        "tunedModelDisplayName": "flash-distillation-continuous",
        "distillationSpec": {
            "promptDatasetUri": "gs://your-bucket/path/to/prompt_dataset.jsonl",
            "validationDatasetUri": "",
            "base_teacher_model": "gemini-3.1-pro-preview",
            "hyperParameters": {
                "epochCount": "20",
                "learningRateMultiplier": 2.0,
                "generation_config": {
                  "candidateCount": 5,
                }
            }
        }
    }

使用 `curl` 提交酬載：

    curl -X POST \
      -H "Content-Type: application/json" \
      -H "Authorization: Bearer $(gcloud auth print-access-token)" \
      https://us-central1-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/us-central1/tuningJobs \
      -d @request.json

## 監控模型蒸餾工作

提交後的回應會傳回包含您的 <var label="job-id" translate="no">JOB_ID</var> 的工作名稱。您可以傳送 GET 請求，查看工作的狀態（`state`、錯誤與最終超參數）：

    curl -X GET \
      -H "Authorization: Bearer $(gcloud auth print-access-token)" \
      -H "Content-Type: application/json; charset=utf-8" \
      https://us-central1-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/us-central1/tuningJobs/JOB_ID

您也可以在 Google Cloud 主控台中以視覺化方式監控進度：前往 **Agent Platform > Tuning**，並選擇 `us-central1` 區域。

在這個搶先體驗版本中，Agent Platform 主控台 UI 有下列已知限制：

- **教師取樣進度**：教師模型取樣過程沒有進度小工具。即使狀態顯示「Running Prepare for tuning」，工作仍在背景正常進行。
- **學生微調圖表**：在學生模型微調階段，UI 提供 Loss 曲線與訓練文字 token 總數的圖表。
- **檢查點表格**：UI 顯示中繼檢查點表格，以及連往所產生之 Agent Platform 預測端點的連結，供評估使用。由於已知問題，此表格中的「Epoch」欄會顯示 '0'。

## 取消模型蒸餾工作

如要取消進行中的模型蒸餾工作，請採用下列任一方式：

- 使用 Google Cloud 主控台，並變更下列網址：

  `https://console.cloud.google.com/agent-platform/tuning/managed?project=YOUR_PROJECT_ID&vertex_ai_region=us-central1`

  將 <var translate="no">YOUR_PROJECT_ID</var> 換成您的專案 ID。
- 使用 `curl` 傳送 POST 請求以取消工作：

      curl -X POST \
        -H "Authorization: Bearer $(gcloud auth print-access-token)" \
        -H "Content-Type: application/json; charset=utf-8" \
        https://us-central1-aiplatform.googleapis.com/v1beta1/projects/YOUR_PROJECT_ID/locations/us-central1/tuningJobs/YOUR_JOB_ID:cancel

  請取代下列內容：
  - `YOUR_PROJECT_ID`：您的專案 ID。
  - `YOUR_JOB_ID`：您的工作 ID。

## 評估結果

模型蒸餾工作成功完成後，新的學生模型會自動註冊到 Gemini Enterprise Agent Platform Model Registry，並建立一或多個專用端點來提供預測服務。如要評估結果，您需要找出端點、傳送預測請求，最後進行評估。

如要評估結果，請執行下列步驟：

1. 傳送下列 GET 請求，查看微調工作的狀態。

       curl -X GET \
         -H "Authorization: Bearer $(gcloud auth print-access-token)" \
         -H "Content-Type: application/json; charset=utf-8" \
         https://us-central1-aiplatform.googleapis.com/v1beta1/projects/YOUR_PROJECT_ID/locations/us-central1/tuningJobs/YOUR_JOB_ID

   請取代下列內容：
   - `YOUR_PROJECT_ID`：您的專案 ID。
   - `YOUR_JOB_ID`：您的工作 ID。
2. 已完成的工作會在 `tunedModel` 物件內巢狀顯示 `endpoint` 欄位。從傳回路徑字串的末端擷取 `ENDPOINT_ID`（例如 `projects/.../endpoints/YOUR_ENDPOINT_ID`）。請記下端點 ID。

   請確保微調工作已成功完成，因為在微調工作仍在執行或失敗時，端點無法使用。如果缺少 `endpoint` 欄位，請查看工作的 `state` 或 `error` 鍵，對微調工作進行偵錯。
3. 建立一個名為 `generate_content_request.json` 的 JSON 酬載請求，其中包含您的提示詞：

       {
         "contents": {
           "role": "user",
           "parts": [
             {
               "text": "hi, say something"
             }
           ]
         }
       }

4. 使用下列 POST 範例傳送預測請求：

       curl -X POST \
         -H "Content-Type: application/json" \
         -H "Authorization: Bearer $(gcloud auth print-access-token)" \
         https://us-central1-aiplatform.googleapis.com/v1beta1/projects/YOUR_PROJECT_ID/locations/us-central1/endpoints/YOUR_ENDPOINT_ID:generateContent \
         -d @generate_content_request.json

   請取代下列內容：
   - `YOUR_PROJECT_ID`：您的專案 ID。
   - `YOUR_JOB_ID`：您的工作 ID。
   - `ENDPOINT_ID`：您的端點 ID。
5. 執行下列步驟以評估結果：

   1. 使用未包含在訓練資料中的提示詞，對您新蒸餾的模型執行保留測試集。

   2. 將輸出與基礎 `gemini-2.5-flash` 模型比對，以衡量品質提升幅度。

   3. 將輸出與 `gemini-3.1-pro` 模型比對，以判斷學生模型近似教師推理的程度。

## 限制

下表說明 Distillation 的限制：

Distillation 有下列限制：

- **模型限制**：
  - 請參閱[支援的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/distillation#supported-models)
- **資料集限制**：
  - **容量限制**：
    - 訓練集容量上限為 50,000 個範例。
    - 來源 JSONL 檔案大小不得超過 1 GB。
  - **上下文視窗規格**：
    - 本服務每個項目最多可容納 8,000 個輸入 tokens。如果提供的項目中有超過 10% 超出此既定門檻，模型蒸餾工作將被終止。
    - 教師模型取樣的輸出上限為 24,000 tokens。當教師模型產生的內容超過 24,000 tokens 時，內容會在此上限處截斷，這可能影響學生模型的成效。
  - **模態**：僅限文字型資料。不支援多模態輸入，包括影片、圖片或函式呼叫。
- **設定與超參數限制**
  - 定義 distillationSpec 及其相關 hyperParameters 時，請遵守下列界限：
    - 加密：涉及 Google 第一方模型的蒸餾任務無法使用 CMEK。
    - `epochCount`：限於 1 到 100 之間的整數值。
    - `learningRateMultiplier`：值必須介於浮點數範圍 `0.25`–`4.0` 之間。
- **單步蒸餾**：教師模型取樣與學生模型微調在單一 API 呼叫中執行。如果您有大量資料需要取樣，在後續的微調中必須再次對相同資料進行取樣。

## 取得存取權

如果您有興趣試用 Gemini Distillation Service，請聯絡我們的 Tuning Service 團隊：[cloud-ai-tuning-service-support@google.com](mailto:cloud-ai-tuning-service-support@google.com)，申請存取權與專案許可清單加入。

為確保最佳成效與資源管理，我們建議為您的模型蒸餾任務建立專用的 Google Cloud 專案。聯絡我們的團隊時，請提供您的 Project ID 或專案編號，以加快許可清單處理流程。

### 配額與存取政策

目前實施下列配額與存取政策：

- 容量：最近加入許可清單的專案，預設並行配額為 4。為避免資源爭用，我們建議使用獨立的專案，而非已在執行其他 Gemini 微調工作的專案。

- 存取期間：存取權的初始授予期間為 30 天。
