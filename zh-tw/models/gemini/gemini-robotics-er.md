---
title: "Gemini Robotics ER"
original_title: "Gemini Robotics ER"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er"
lastmod: "2026-11-20T00:25:16+00:00"
---

> [!WARNING]
> **Preview**
>
>
> This feature is a Generative AI Preview offering, subject to the "Pre-GA
> Offerings Terms" of the
> [Service Specific Terms](https://docs.cloud.google.com/terms/service-terms#1) and the
> [Additional Terms for Generative AI Preview Products](https://cloud.google.com/terms/genai-preview-products). Pre-GA features
> are available "as is" and might have limited support. For more information,
> see the [launch
> stage descriptions](https://cloud.google.com/products/#product-launch-stages).
>
>
> For this Generative AI Preview offering, Customers may elect to use it for
> production or commercial purposes, or disclose Generated Output to
> third-parties, and may process personal data as outlined in the
> [Cloud Data Processing Addendum](https://cloud.google.com/terms/data-processing-addendum), subject to the obligations and
> restrictions described in the agreement under which you access Google
> Cloud.

<br />

Gemini Robotics ER 是*視覺語言模型*（VLM），為機器人技術帶來對實體世界的進階推理能力。此模型能解讀視覺資料、執行空間與時間推理、規劃多步驟任務，並編排機器人與工具。

## 模型

Gemini Robotics ER 2 是我們推理模型的更新版本，能對機器人的實體環境進行精確推理。它專精於具身推理能力，例如機器人的代理式編排（例如使用視覺語言動作（VLA）模型）、機器人影片理解（包括進度理解與成功偵測）、儀器判讀、指向與空間推理。

以下模型以 Preview 形式提供：

- **[`gemini-robotics-er-2-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2.md.txt)**：以 Gemini 3.5 Flash 為基礎，具備更佳的空間推理、影片時刻查找、影片進度分類、多機器人編排與多步驟工具使用。如需技術規格、token 與配額限制、支援的功能、區域可用性與[定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#gemini-robotics)，請參閱 [Gemini Robotics ER 2 模型資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2.md.txt) 頁面。

本指南使用 Google Gen AI SDK 搭配
Gemini Enterprise Agent Platform。每個範例都以
`enterprise=True` 初始化用戶端，並使用 Google Cloud
憑證進行驗證，因此您可以使用自己的 Google Cloud 專案呼叫此模型。

## 機器人功能

下表彙整 Gemini Robotics ER 2 的核心功能：

| 功能 | 說明 | 指南 |
|---|---|---|
| 空間推理 | 指向物體、在影片中追蹤物體、以邊界框偵測、規劃軌跡。 | [空間推理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/spatial.md.txt) |
| 代理式程式碼執行 | 使用程式碼執行來縮放／裁切圖片、判讀儀器並標註場景。 | [代理式功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/agentic.md.txt) |
| 任務編排 | 結合空間推理與自訂機器人 API，完成長程任務。 | [任務編排](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/orchestration.md.txt) |
| 影片理解 | 從連續影片來源進行時刻查找與進度分類。 | [影片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/video-understanding.md.txt) |

## 開始使用前

Agent Platform 使用 Google Cloud
憑證進行驗證，而非 Gemini API 金鑰。執行
範例之前，請先完成下列設定：

1. **安裝 Google Gen AI SDK。**

   ```bash
   pip install --upgrade google-genai
   ```
2. **啟用 API**：在您的 Google Cloud 專案中啟用 API，並確認您有
   專案 ID。您可以使用現有專案，或
   [建立新專案](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt)。

3. **使用應用程式預設憑證（ADC）進行驗證。** 本機
   開發時，請執行：

   ```bash
   gcloud auth application-default login
   ```
4. **初始化用戶端**，使用
   Agent Platform 後端。本頁所有 Python 範例
   都使用下列用戶端，請設定您自己的專案 ID：

   ```python
   from google import genai

   client = genai.Client(
       enterprise=True,
       project="your-project-id",
       location="global",
   )
   ```

   或者，您也可以設定 `GOOGLE_GENAI_USE_ENTERPRISE=True`
   環境變數，不必將 `enterprise=True` 傳入用戶端。

> [!NOTE]
> **注意：** Preview 期間，端點僅在 `global` 提供。

## 開始使用

下列範例會找出圖片中的物體，並傳回其正規化 2D
座標與標籤。您可以將此輸出直接傳給機器人 API 或
視覺語言動作（VLA）模型，以生成機器人動作。

### Python

```python
from google import genai
from google.genai import types

PROMPT = """
          Point to no more than 10 items in the image. The label returned
          should be an identifying name for the object detected.
          The answer should follow the json format: [{"point": <point>,
          "label": <label1>}, ...]. The points are in [y, x] format
          normalized to 0-1000.
        """
client = genai.Client(
    enterprise=True,
    project="your-project-id",
    location="global",
)

# Load your image
with open("my-image.png", 'rb') as f:
    image_bytes = f.read()

image_response = client.models.generate_content(
    model="gemini-robotics-er-2-preview",
    contents=[
        types.Part.from_bytes(
            data=image_bytes,
            mime_type='image/png',
        ),
        PROMPT
    ],
    config = types.GenerateContentConfig(
        temperature=1.0,
        thinking_config=types.ThinkingConfig(
            thinking_level=types.ThinkingLevel.HIGH
        ),
    )
)

print(image_response.text)
```

### REST

```bash
# First, ensure you have the image file locally.
# Encode the image to base64
IMAGE_BASE64=$(base64 -w 0 my-image.png)

# Set your Google Cloud project and location.
export PROJECT_ID="your-project-id"
export LOCATION="global"
export MODEL="gemini-robotics-er-2-preview"

# For the "global" location, use the aiplatform.googleapis.com host.
# For a regional location, prefix the host with the region, for example:
# https://us-central1-aiplatform.googleapis.com

curl -X POST \
  "https://aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/publishers/google/models/${MODEL}:generateContent" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  -d '{
    "contents": [
      {
        "parts": [
          {
            "inlineData": {
              "mimeType": "image/png",
              "data": "'"${IMAGE_BASE64}"'"
            }
          },
          {
            "text": "Point to no more than 10 items in the image. The label returned should be an identifying name for the object detected. The answer should follow the json format: [{\"point\": [y, x], \"label\": <label1>}, ...]. The points are in [y, x] format normalized to 0-1000."
          }
        ]
      }
    ],
    "generationConfig": {
      "temperature": 1.0,
      "thinkingConfig": {
        "thinkingLevel": "HIGH"
      }
    }
  }'
```

輸出會是一個 JSON 陣列，其中包含多個物體，每個物體都有 `point`
（正規化的 `[y, x]` 座標）與標示物體的 `label`。

### JSON

```json
[
  {"point": [376, 508], "label": "small banana"},
  {"point": [287, 609], "label": "larger banana"},
  {"point": [223, 303], "label": "pink starfruit"},
  {"point": [435, 172], "label": "paper bag"},
  {"point": [270, 786], "label": "green plastic bowl"},
  {"point": [488, 775], "label": "metal measuring cup"},
  {"point": [673, 580], "label": "dark blue bowl"},
  {"point": [471, 353], "label": "light blue bowl"},
  {"point": [492, 497], "label": "bread"},
  {"point": [525, 429], "label": "lime"}
]
```

下圖是這些指向位置的顯示範例：

![顯示圖片中物體指向位置的範例](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/images/point-to-object.png)

## 運作方式

Gemini Robotics ER 2 接受圖片、影片或音訊輸入與自然語言
提示詞。它能識別物體、推理場景脈絡與空間
關係，並傳回座標或邊界框等結構化輸出。

它同時具備代理能力：能將複雜任務拆解為子任務，並透過
呼叫您的機器人函式或執行生成的程式碼來完成。例如，「把
蘋果放進碗裡」會變成定位、抓取與放置的一系列步驟。

如要進一步瞭解 Gemini 的函式呼叫運作方式，請參閱
[函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) 頁面。

## 安全性

Gemini Robotics ER 2 在設計時已納入安全性考量，但
維護機器人周圍環境的安全仍是您的責任。生成式 AI
模型可能出錯，實體機器人也可能造成損害。安全性是
首要考量，讓生成式 AI 模型在與真實世界
機器人搭配使用時保持安全，是我們研究中持續進行且至關重要的領域。如要瞭解詳情，請造訪
[Google DeepMind 機器人安全頁面](https://deepmind.google/models/gemini-robotics/safety)。

## 最佳做法

遵循下列最佳做法，以從 Gemini Robotics ER 2 取得最佳結果：

1. 使用平實的自然語言。像對人說話一樣描述您希望機器人做的事。
   如果某個詞彙效果不佳，請改用常見的同義詞。

2. 最佳化視覺輸入。傳送圖片前，先裁切或放大較小或不清晰的物體。
   光線與低色彩對比可能影響偵測。

3. 將複雜任務拆解為步驟。將每個步驟以個別提示詞傳送，
   提高每個子任務的準確度。

4. 對於高精確度任務，多次查詢並平均結果。這種
   共識方法可降低空間輸出的變異。

## 限制

使用 Gemini Robotics ER 2 開發時，請留意下列限制：

- **延遲與效能的取捨：** 複雜查詢、高解析度輸入或 `thinking_level.HIGH` 可能導致處理時間增加。使用 `thinking_level.MEDIUM` 可在延遲與效能之間取得良好平衡。
- **幻覺：** 與所有大型語言模型一樣，Gemini Robotics ER 2 偶爾可能「產生幻覺」或提供不正確的資訊，特別是對於含糊的提示詞或分布外輸入。
- **對提示詞品質的依賴：** 模型輸出的品質高度取決於輸入提示詞的清晰度與具體程度。含糊或結構不良的提示詞可能導致次佳結果。
- **運算資源：** 執行此模型（特別是搭配影片輸入或 `thinking_level.HIGH`）會消耗額外的運算資源。詳情請參閱[思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt)頁面。
- **輸入類型：** 各模態的限制詳情，請參閱下列
  主題：

  - [圖片輸入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-understanding.md.txt)
  - [影片輸入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt)
  - [音訊輸入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/audio-understanding.md.txt)

## Privacy notice

You acknowledge that the models referenced in this document (the "Robotics
Models") leverage video and audio data in order to operate and move your
hardware in accordance with your instructions. You therefore may operate the
Robotics Models such that data from identifiable persons, such as voice,
imagery, and likeness data ("Personal Data"), will be collected by the Robotics
Models. If you elect to operate the Robotics Models in a manner that collects
Personal Data, you agree that you will not permit any identifiable persons to
interact with, or be present in the area surrounding, the Robotics Models,
unless and until such identifiable persons have been sufficiently notified of
and consented to the collection and use of their Personal Data as outlined in
the applicable Agent Platform terms of service. You
will ensure that such notice permits the collection and use of Personal Data as
outlined in those terms, and you will use commercially reasonable efforts to
minimize the collection and distribution of Personal Data by using techniques
such as face blurring and operating the Robotics Models in areas not containing
identifiable persons to the extent practicable.

## 後續步驟

如要進一步瞭解 Gemini Robotics ER 2，請參閱下列資源：

- [Gemini Robotics ER 2 模型資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2.md.txt)：技術規格、token 限制與支援的功能。
- [Gemini Robotics ER 定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#gemini-robotics)：Agent Platform 上的定價詳情。
- [空間推理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/spatial.md.txt)：指向、追蹤、邊界框與軌跡。
- [代理式功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/agentic.md.txt)：程式碼執行、儀器判讀與圖片標註。
- [任務編排](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/orchestration.md.txt)：使用自訂機器人 API 的長程任務。
- [影片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/video-understanding.md.txt)：時刻查找與進度分類。
- [Gemini Robotics ER 2 模型卡](https://deepmind.google/models/model-cards/gemini-robotics-er-2/)：評估基準、架構與訓練詳情。
- [Gemini Robotics ER 2 部落格文章](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-robotics-er-2/)：Google DeepMind 的公告與總覽。
- [Google DeepMind 機器人安全](https://deepmind.google/models/gemini-robotics/safety)：此模型家族背後的安全研究。
