---
title: "延伸影片"
original_title: "Extend videos"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/extend-videos"
lastmod: "2026-11-24T17:59:14+00:00"
---

您可以使用 Gemini Enterprise Agent Platform 上的 Gemini Omni 或 Veo 來延伸影片。使用
Gemini Omni 時，您可以提供任意長度的輸入影片；模型
會使用最後 10 秒來產生 3 至 10 秒的延伸內容，並
將其串連到輸入影片的最後 30 秒（輸出總長度最長可達 40 秒
）。使用 Veo 時，輸入影片
長度必須為 1 至 30 秒，可延伸 7 秒（總長最長 37
秒）。您可以使用 Google Cloud 控制台或
Agent Platform API 來延伸影片。

以下模型支援延伸影片：

**Gemini Omni**

#### 點按展開支援的模型

- [`gemini-omni-1.2-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt)
- [`gemini-omni-1.1-flash-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-1-flash.md.txt) preview

**Veo**

#### 點按展開支援的模型

- [`veo-3.1-lite-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-lite-generate-001-preview) preview
- [`veo-3.1-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001)
- [`veo-3.1-fast-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001)

如需瞭解如何為影片生成撰寫有效的文字提示詞，
請參閱[影片提示詞
指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide)。

[在 Colab 中試用 Gemini Omni](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb)

## 開始之前

1. 為您的環境設定驗證。

   請選擇您打算如何使用本頁範例的頁籤：

   ### Console


   當您使用 Google Cloud 控制台存取 Google Cloud 服務與
   API 時，不需要設定驗證。

   ### REST


   如要在本機開發環境中使用本頁的 REST API 範例，您需要使用
   您提供給 gcloud CLI 的憑證。
   1. [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。
   2. 如果您使用外部身分提供者（IdP），必須先[以您的聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


   詳情請參閱 Google Cloud 驗證文件中的
   [使用 REST 的驗證](https://docs.cloud.google.com/docs/authentication/rest.md.txt)
   。

## Veo 限制

使用 Veo 延伸影片時，輸入影片須符合
下列限制：

- 輸入檔案必須為 MP4。
- 長度必須為 1 至 30 秒。
- 影格率必須為每秒 24 個影格。
- 解析度必須為下列其中之一：720p、1080p 或 4k。
- 輸入影片的長寬比可為 9:16 或 16:9。

使用 Veo 延伸影片時，輸出影片須符合
下列限制：

- 輸出檔案為 MP4。
- 延伸後的長度為 7 秒。
- 影格率為每秒 24 個影格。
- 解析度可為 720p、1080p 或 4k。
- 輸出影片的長寬比可為 9:16 或 16:9。

## 使用 Gemini Omni 延伸影片

如要使用 Gemini Omni 延伸影片，請提供任意
長度的輸入影片，以及描述延續內容（3 至 10
秒）的文字提示詞。模型會使用輸入影片的最後 10 秒來
產生延伸內容，並將產生的影片串連到輸入影片的最後
30 秒（例如，將 60 秒的輸入影片
延伸 10 秒，會產生 40 秒的輸出影片）。使用
`gemini-omni-1.2-flash` 時，您還可以在 `input` 陣列中加入最多兩張選用的
參考圖像（`"type": "image"`）來引導延伸
片段、指定 `generation_config.seed` 以獲得可重現的結果，並附加
自訂中繼資料[標籤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/add-labels-to-api-calls.md.txt)
（`labels`）來整理請求並追蹤帳單費用。

### REST

影片生成可能需要超過一分鐘才能完成。您可以依據工作流程，從
幾種互動模式中選擇：

- **同步：無狀態**：將 `store` 設為 `false`，在單一請求中產生影片，且不在伺服器上保留互動狀態。
- **同步：有狀態**：將 `store` 設為 `true` 以保留互動狀態，讓您稍後擷取結果，或引用互動 ID 進行多輪影片編輯。
- **同步：有狀態串流**：同時將 `store` 與 `stream` 設為 `true`，在模型思考過程產生時逐步接收，最後在單一 `step.delta` 事件（`"type": "video"`）中接收輸出影片。
- **非同步**：將 `background` 設為 `true`，在背景執行影片生成，稍後使用互動 ID 擷取結果。

已儲存與非同步的互動最多保留 7 天。

當您在 `response_format` 中設定 `"delivery": "uri"` 時，也必須
指定 `gcs_uri`。當 `"delivery"` 為 `"uri"` 時若省略 `gcs_uri`，將傳回
`400 INVALID_ARGUMENT` 錯誤。

一元回應會在
`steps[].content[].uri` 中傳回 Cloud Storage URI，串流回應則在 `delta.uri` 中傳回。如要
改為在回應中內嵌傳回影片位元組，請將 `"delivery"` 設為 `"inline"`
並省略 `gcs_uri`（當 `"delivery"` 為
`"inline"` 時不支援 `gcs_uri`）。使用內嵌傳遞時，影片輸出會
以 base64 編碼的位元組字串形式傳回，並在
`steps[].content[].data`（一元 `POST` 與 `GET`）或 `delta.data`（SSE
`step.delta`）中附帶 `"mime_type": "video/mp4"`。與文字或音訊 delta 不同，內嵌影片不會分散在
多個 `step.delta` 事件中——每段產生的影片都會在單一 `step.delta` 事件中以一份完整的 base64 酬載傳遞。

對於大型或高解析度
影片，請使用 `"delivery": "uri"` 搭配 `gcs_uri`，以避免龐大的 HTTP 或
單一事件 SSE 回應酬載。

如需瞭解如何透過 Interactions API 使用 Gemini Omni 模型，
請參閱 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt)。

### 同步：無狀態

在使用任何請求資料之前，
請先進行以下替換：

- `PROJECT_ID`：代表您的 Google Cloud 專案 ID 的字串。
- `MODEL_ID`：代表要使用的模型 ID 的字串。可接受的值如下：
  - `"gemini-omni-1.2-flash"`
  - `"gemini-omni-1.1-flash-preview"`
- `TEXT_PROMPT`：用來引導影片生成的文字提示詞。
- `CLOUD_STORAGE_VIDEO_URI`：代表包含輸入影片的 Cloud Storage 值區的字串。例如：`"gs://video-bucket/input/"`。
- `VIDEO_MIME`：代表影片 MIME 類型的字串。可接受的值如下：
  - `video/3gpp`
  - `video/mp4`
  - `video/mpeg`
  - `video/quicktime`
  - `video/webm`
  - `video/x-flv`
  - `video/x-ms-wmv`
- `CLOUD_STORAGE_OUTPUT_URI`：代表用來儲存輸出影片的 Cloud Storage 值區的字串（例如 `"gs://video-bucket/output/"`）。當 `delivery` 設為 `"uri"` 時為必填。如要在回應中改為內嵌傳回影片位元組，請將 `"delivery"` 設為 `"inline"`，並從 `response_format` 中省略 `gcs_uri`。
- `ASPECT_RATIO`：選用：代表輸出影片預期長寬比的字串。若未提供，長寬比會從提示詞推斷。可接受的值如下：
  - `"16:9"`
  - `"9:16"`
- `DURATION`：代表所產生影片檔案長度的字串。允許的字串為 `3` 至 `10` 之間的整數，後面加上代表秒數的 "s"。例如 `"10s"`。

HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions
```


請求 JSON 主體：

```
{
  "model": "MODEL_ID",
  "store": false,
  "input": [
    {
      "type": "text",
      "text": "TEXT_PROMPT"
    },
    {
      "type": "video",
      "uri": "CLOUD_STORAGE_VIDEO_URI",
      "mime_type": "VIDEO_MIME"
    }
  ],
  "response_format": [
    {
      "type": "video",
      "delivery": "uri",
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI",
      "aspect_ratio": "ASPECT_RATIO",
      "duration": "DURATION"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "extend"
    }
  }
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer TOKEN" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```
回應包含一個互動，其中包括模型的思考過程與一段輸出影片。

```
{
  "id":"INTERACTION_ID",
  "model":"gemini-omni-1.2-flash",
  "status":"completed",
  "usage":{
    "total_tokens":479,
    "total_input_tokens":26,
    "input_tokens_by_modality":[
      {
        "modality":"text",
        "tokens":26
      },
      {
        "modality":"image",
        "tokens":124
      }
    ],
    "output_tokens_by_modality": [
      {
        "modality": "video",
        "tokens": 28832
      }
    ],
    "total_output_tokens":28832,
    "total_thought_tokens":453
  },
  "steps":[
    {
      "type":"thought",
      "summary":[
        {
          "type":"text",
          "text":"MODEL THOUGHTS"
        }
      ]
    },
    { 
      "type":"model_output",
      "content":[
        {
          "type":"video",
          "uri":"gs://some/output_path/123.mp4",
          "mime_type":"video/mp4" 
        }
      ]
    }
  ],
  "object":"interaction",
  "role":"model",
  "created":"2026-05-29T02:17:56Z",
  "updated":"2026-05-29T02:17:56Z"
}
```

### 同步：有狀態

在使用任何請求資料之前，
請先進行以下替換：

- `PROJECT_ID`：代表您的 Google Cloud 專案 ID 的字串。
- `MODEL_ID`：代表要使用的模型 ID 的字串。可接受的值如下：
  - `"gemini-omni-1.2-flash"`
  - `"gemini-omni-1.1-flash-preview"`
- `TEXT_PROMPT`：用來引導影片生成的文字提示詞。
- `CLOUD_STORAGE_VIDEO_URI`：代表包含輸入影片的 Cloud Storage 值區的字串。例如：`"gs://video-bucket/input/"`。
- `VIDEO_MIME`：代表影片 MIME 類型的字串。可接受的值如下：
  - `video/3gpp`
  - `video/mp4`
  - `video/mpeg`
  - `video/quicktime`
  - `video/webm`
  - `video/x-flv`
  - `video/x-ms-wmv`
- `CLOUD_STORAGE_OUTPUT_URI`：代表用來儲存輸出影片的 Cloud Storage 值區的字串（例如 `"gs://video-bucket/output/"`）。當 `delivery` 設為 `"uri"` 時為必填。如要在回應中改為內嵌傳回影片位元組，請將 `"delivery"` 設為 `"inline"`，並從 `response_format` 中省略 `gcs_uri`。
- `ASPECT_RATIO`：選用：代表輸出影片預期長寬比的字串。若未提供，長寬比會從提示詞推斷。可接受的值如下：
  - `"16:9"`
  - `"9:16"`
- `DURATION`：代表所產生影片檔案長度的字串。允許的字串為 `3` 至 `10` 之間的整數，後面加上代表秒數的 "s"。例如 `"10s"`。

HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions
```


請求 JSON 主體：

```
{
  "model": "MODEL_ID",
  "background": false,
  "store": true,
  "stream": false,
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "TEXT_PROMPT"
        },
        {
          "type": "video",
          "uri": "CLOUD_STORAGE_VIDEO_URI",
          "mime_type": "VIDEO_MIME"
        }
      ]
    }
  ],
  "response_format": [
    {
      "type": "video",
      "delivery": "uri",
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI",
      "aspect_ratio": "ASPECT_RATIO",
      "duration": "DURATION"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "extend"
    }
  }
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer TOKEN" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```
回應包含一個互動，其中包括模型的思考過程與一段輸出影片。

```
{
  "id":"INTERACTION_ID",
  "model":"gemini-omni-1.2-flash",
  "status":"completed",
  "usage":{
    "total_tokens":479,
    "total_input_tokens":26,
    "input_tokens_by_modality":[
      {
        "modality":"text",
        "tokens":26
      },
      {
        "modality":"image",
        "tokens":124
      }
    ],
    "output_tokens_by_modality": [
      {
        "modality": "video",
        "tokens": 28832
      }
    ],
    "total_output_tokens":28832,
    "total_thought_tokens":453
  },
  "steps":[
    {
      "type":"thought",
      "summary":[
        {
          "type":"text",
          "text":"MODEL THOUGHTS"
        }
      ]
    },
    { 
      "type":"model_output",
      "content":[
        {
          "type":"video",
          "uri":"gs://some/output_path/123.mp4",
          "mime_type":"video/mp4" 
        }
      ]
    }
  ],
  "object":"interaction",
  "role":"model",
  "created":"2026-05-29T02:17:56Z",
  "updated":"2026-05-29T02:17:56Z"
}
```
使用 `INTERACTION_ID` 取得產生的影片：

在使用任何請求資料之前，
請先進行以下替換：

- `PROJECT_ID`：代表您的 Google Cloud 專案 ID 的字串。
- `INTERACTION_ID`：請求中的互動 ID。

HTTP 方法與 URL：

```
GET https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID
```

如要傳送請求，請選擇下列其中一種方式：

#### curl


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer TOKEN" \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID"
```

#### PowerShell


執行下列指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID" | Select-Object -Expand Content
```
回應的格式與下列內容相似：

```
{
  "id":"INTERACTION_ID",
  "model":"gemini-omni-1.2-flash",
  "status":"completed",
  "usage":{
    "total_tokens":29435,
    "total_input_tokens":150,
    "input_tokens_by_modality":[
      {
        "modality":"text",
        "tokens":26
      },
      {
        "modality":"image",
        "tokens":124
      }
    ],
    "output_tokens_by_modality": [
      {
        "modality": "video",
        "tokens": 28832
      }
    ],
    "total_output_tokens":28832,
    "total_thought_tokens":453
  },
  "steps":[
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "5 second, 9:16 video. Use the image as the first frame."
        },
        {
          "type": "image",
          "uri": "gs://some/path",
          "mime_type": "image/png"
        }
      ]
    },
    {
      "type":"thought",
      "summary":[
        {
          "type":"text",
          "text":"MODEL THOUGHTS"
        }
      ]
    },
    { 
      "type":"model_output",
      "content":[
        {
          "type":"video",
          "uri":"gs://some/output_path/123.mp4",
          "mime_type":"video/mp4" 
        }
      ]
    }
  ],
  "object":"interaction",
  "role":"model",
  "created":"2026-05-29T02:17:56Z",
  "updated":"2026-05-29T02:17:56Z"
}
```

使用內嵌傳遞時（`"delivery": "inline"` 且
省略 `gcs_uri`），`model_output` 步驟會在
`steps[].content[].data` 中傳回完整的影片（base64 編碼的
位元組字串），並附帶
`"mime_type": "video/mp4"`，而非 `uri`：

```
{
  "type": "model_output",
  "content": [
    {
      "type": "video",
      "data": "BASE64_ENCODED_VIDEO",
      "mime_type": "video/mp4"
    }
  ]
}
```

### 同步：有狀態串流

在使用任何請求資料之前，
請先進行以下替換：

- `PROJECT_ID`：代表您的 Google Cloud 專案 ID 的字串。
- `MODEL_ID`：代表要使用的模型 ID 的字串。可接受的值如下：
  - `"gemini-omni-1.2-flash"`
  - `"gemini-omni-1.1-flash-preview"`
- `TEXT_PROMPT`：用來引導影片生成的文字提示詞。
- `CLOUD_STORAGE_VIDEO_URI`：代表包含輸入影片的 Cloud Storage 值區的字串。例如：`"gs://video-bucket/input/"`。
- `VIDEO_MIME`：代表影片 MIME 類型的字串。可接受的值如下：
  - `video/3gpp`
  - `video/mp4`
  - `video/mpeg`
  - `video/quicktime`
  - `video/webm`
  - `video/x-flv`
  - `video/x-ms-wmv`
- `CLOUD_STORAGE_OUTPUT_URI`：代表用來儲存輸出影片的 Cloud Storage 值區的字串（例如 `"gs://video-bucket/output/"`）。當 `delivery` 設為 `"uri"` 時為必填。如要在回應中改為內嵌傳回影片位元組，請將 `"delivery"` 設為 `"inline"`，並從 `response_format` 中省略 `gcs_uri`。
- `ASPECT_RATIO`：選用：代表輸出影片預期長寬比的字串。若未提供，長寬比會從提示詞推斷。可接受的值如下：
  - `"16:9"`
  - `"9:16"`
- `DURATION`：代表所產生影片檔案長度的字串。允許的字串為 `3` 至 `10` 之間的整數，後面加上代表秒數的 "s"。例如 `"10s"`。

HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions
```


請求 JSON 主體：

```
{
  "model": "MODEL_ID",
  "background": false,
  "store": true,
  "stream": true,
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "TEXT_PROMPT"
        },
        {
          "type": "video",
          "uri": "CLOUD_STORAGE_VIDEO_URI",
          "mime_type": "VIDEO_MIME"
        }
      ]
    }
  ],
  "response_format": [
    {
      "type": "video",
      "delivery": "uri",
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI",
      "aspect_ratio": "ASPECT_RATIO",
      "duration": "DURATION"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "extend"
    }
  }
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer TOKEN" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```
回應包含一個互動，其中包括模型的思考過程與一段輸出影片。

```
event: interaction.created
data: {"interaction":{"id":"INTERACTION_ID","status":"in_progress","object":"interaction","model":"gemini-omni-1.2-flash"},"event_type":"interaction.created"}

event: interaction.status_update
data: {"interaction_id":"INTERACTION_ID","status":"in_progress","event_type":"interaction.status_update"}

event: step.start
data: {"index":0,"step":{"type":"thought"},"event_type":"step.start"}

event: step.delta
data: {"index":0,"delta":{"content":{"text":"MODEL THOUGHTS","type":"text"},"type":"thought_summary"},"event_id":"EVENT_ID","event_type":"step.delta"}

event: step.delta
data: {"index":0,"delta":{"content":{"text":"MODEL THOUGHTS","type":"text"},"type":"thought_summary"},"event_id":"EVENT_ID","event_type":"step.delta"}

event: step.delta
data: {"index":0,"delta":{"signature":"...","type":"thought_signature"},"event_type":"step.delta"}

event: step.stop
data: {"index":0,"event_type":"step.stop"}

event: step.start
data: {"index":1,"step":{"type":"model_output"},"event_type":"step.start"}

event: step.delta
data: {"index":1,"delta":{"mime_type":"video/mp4","uri":"gs://some/output_path/123.mp4","type":"video"},"event_id":"EVENT_ID","event_type":"step.delta"}

event: step.stop
data: {"index":1,"event_type":"step.stop"}

event: interaction.completed
data: {"interaction":{"id":"INTERACTION_ID","status":"completed","usage":{"total_tokens":17812,"total_input_tokens":21,"input_tokens_by_modality":[{"modality":"text","tokens":21}],"total_output_tokens":17376,"output_tokens_by_modality":[{"modality":"video","tokens":17376}],"total_thought_tokens":415},"created":"2026-08-12T21:26:20Z","updated":"2026-08-12T21:26:20Z","event_id":"EVENT_ID","object":"interaction","model":"gemini-omni-1.2-flash"},"event_id":"EVENT_ID","event_type":"interaction.completed"}

event: done
data: [DONE]
```

使用內嵌傳遞時（`"delivery": "inline"` 且
省略 `gcs_uri`），影片 `step.delta` 事件會在
`delta.data` 中傳回影片位元組（base64 編碼的字串），並附帶
`"mime_type": "video/mp4"`，而非 `delta.uri`：

```
event: step.delta
data: {"index":1,"delta":{"mime_type":"video/mp4","data":"BASE64_ENCODED_VIDEO","type":"video"},"event_id":"EVENT_ID","event_type":"step.delta"}
```

與文字（`"type": "text"`）或音訊
（`"type": "audio"`）delta 不同，內嵌影片不會分散在
多個 `step.delta` 事件中。每段產生的影片都會在單一 `step.delta`
事件（`"type": "video"`）中以一份完整、base64 編碼的酬載傳遞。請勿將
多個影片 `step.delta` 事件的 `delta.data` 串連起來。
對於大型或高解析度影片，請使用 `"delivery": "uri"` 搭配
Cloud Storage 值區（`gcs_uri`），以避免龐大的
單一事件 SSE 酬載。
使用 `INTERACTION_ID` 搭配 \`?stream=true\` 串流已儲存的互動與產生的影片：

在使用任何請求資料之前，
請先進行以下替換：

- `PROJECT_ID`：代表您的 Google Cloud 專案 ID 的字串。
- `INTERACTION_ID`：請求中的互動 ID。

HTTP 方法與 URL：

```
GET https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID?stream=true
```

如要傳送請求，請選擇下列其中一種方式：

#### curl


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer TOKEN" \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID?stream=true"
```

#### PowerShell


執行下列指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID?stream=true" | Select-Object -Expand Content
```
回應是一串伺服器推送事件（SSE），格式與下列內容相似：

```
event: interaction.created
data: {"interaction":{"id":"INTERACTION_ID","status":"in_progress","object":"interaction","model":"gemini-omni-1.2-flash"},"event_type":"interaction.created"}

event: interaction.status_update
data: {"interaction_id":"INTERACTION_ID","status":"in_progress","event_type":"interaction.status_update"}

event: step.start
data: {"index":0,"step":{"type":"thought"},"event_type":"step.start"}

event: step.delta
data: {"index":0,"delta":{"content":{"text":"MODEL THOUGHTS","type":"text"},"type":"thought_summary"},"event_id":"EVENT_ID","event_type":"step.delta"}

event: step.delta
data: {"index":0,"delta":{"content":{"text":"MODEL THOUGHTS","type":"text"},"type":"thought_summary"},"event_id":"EVENT_ID","event_type":"step.delta"}

event: step.delta
data: {"index":0,"delta":{"signature":"...","type":"thought_signature"},"event_type":"step.delta"}

event: step.stop
data: {"index":0,"event_type":"step.stop"}

event: step.start
data: {"index":1,"step":{"type":"model_output"},"event_type":"step.start"}

event: step.delta
data: {"index":1,"delta":{"mime_type":"video/mp4","uri":"gs://some/output_path/123.mp4","type":"video"},"event_id":"EVENT_ID","event_type":"step.delta"}

event: step.stop
data: {"index":1,"event_type":"step.stop"}

event: interaction.completed
data: {"interaction":{"id":"INTERACTION_ID","status":"completed","usage":{"total_tokens":17664,"total_input_tokens":21,"input_tokens_by_modality":[{"modality":"text","tokens":21}],"total_output_tokens":17376,"output_tokens_by_modality":[{"modality":"video","tokens":17376}],"total_thought_tokens":267},"created":"2026-08-12T21:33:08Z","updated":"2026-08-12T21:33:08Z","event_id":"EVENT_ID","object":"interaction","model":"gemini-omni-1.2-flash"},"event_id":"EVENT_ID","event_type":"interaction.completed"}

event: done
data: [DONE]
```

使用內嵌傳遞時（`"delivery": "inline"` 且
省略 `gcs_uri`），影片 `step.delta` 事件會在
`delta.data` 中傳回影片位元組（base64 編碼的字串），並附帶
`"mime_type": "video/mp4"`，而非 `delta.uri`：

```
event: step.delta
data: {"index":1,"delta":{"mime_type":"video/mp4","data":"BASE64_ENCODED_VIDEO","type":"video"},"event_id":"EVENT_ID","event_type":"step.delta"}
```

與文字（`"type": "text"`）或音訊
（`"type": "audio"`）delta 不同，內嵌影片不會分散在
多個 `step.delta` 事件中。每段產生的影片都會在單一 `step.delta`
事件（`"type": "video"`）中以一份完整、base64 編碼的酬載傳遞。請勿將
多個影片 `step.delta` 事件的 `delta.data` 串連起來。
對於大型或高解析度影片，請使用 `"delivery": "uri"` 搭配
Cloud Storage 值區（`gcs_uri`），以避免龐大的
單一事件 SSE 酬載。

### 非同步

在使用任何請求資料之前，
請先進行以下替換：

- `PROJECT_ID`：代表您的 Google Cloud 專案 ID 的字串。
- `MODEL_ID`：代表要使用的模型 ID 的字串。可接受的值如下：
  - `"gemini-omni-1.2-flash"`
  - `"gemini-omni-1.1-flash-preview"`
- `TEXT_PROMPT`：用來引導影片生成的文字提示詞。
- `CLOUD_STORAGE_VIDEO_URI`：代表包含輸入影片的 Cloud Storage 值區的字串。例如：`"gs://video-bucket/input/"`。
- `VIDEO_MIME`：代表影片 MIME 類型的字串。可接受的值如下：
  - `video/3gpp`
  - `video/mp4`
  - `video/mpeg`
  - `video/quicktime`
  - `video/webm`
  - `video/x-flv`
  - `video/x-ms-wmv`
- `CLOUD_STORAGE_OUTPUT_URI`：代表用來儲存輸出影片的 Cloud Storage 值區的字串（例如 `"gs://video-bucket/output/"`）。當 `delivery` 設為 `"uri"` 時為必填。如要在回應中改為內嵌傳回影片位元組，請將 `"delivery"` 設為 `"inline"`，並從 `response_format` 中省略 `gcs_uri`。
- `ASPECT_RATIO`：選用：代表輸出影片預期長寬比的字串。若未提供，長寬比會從提示詞推斷。可接受的值如下：
  - `"16:9"`
  - `"9:16"`
- `DURATION`：代表所產生影片檔案長度的字串。允許的字串為 `3` 至 `10` 之間的整數，後面加上代表秒數的 "s"。例如 `"10s"`。

HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions
```


請求 JSON 主體：

```
{
  "model": "MODEL_ID",
  "background": true,
  "input": [
    {
      "type": "text",
      "text": "TEXT_PROMPT"
    },
    {
      "type": "video",
      "uri": "CLOUD_STORAGE_VIDEO_URI",
      "mime_type": "VIDEO_MIME"
    }
  ],
  "response_format": [
    {
      "type": "video",
      "delivery": "uri",
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI",
      "aspect_ratio": "ASPECT_RATIO",
      "duration": "DURATION"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "extend"
    }
  }
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer TOKEN" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```
回應包含一個互動 ID，您將用它來取得所產生的影片。

```
{
  "id":"INTERACTION_ID",
  "status":"in_progress",
  "object":"interaction"
}
```
稍後，使用 `INTERACTION_ID` 取得產生的影片：

在使用任何請求資料之前，
請先進行以下替換：

- `PROJECT_ID`：代表您的 Google Cloud 專案 ID 的字串。
- `INTERACTION_ID`：請求中的互動 ID。

HTTP 方法與 URL：

```
GET https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID
```

如要傳送請求，請選擇下列其中一種方式：

#### curl


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer TOKEN" \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID"
```

#### PowerShell


執行下列指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID" | Select-Object -Expand Content
```
回應的格式與下列內容相似：

```
{
  "id":"INTERACTION_ID",
  "model":"gemini-omni-1.2-flash",
  "status":"completed",
  "usage":{
    "total_tokens":29435,
    "total_input_tokens":150,
    "input_tokens_by_modality":[
      {
        "modality":"text",
        "tokens":26
      },
      {
        "modality":"image",
        "tokens":124
      }
    ],
    "output_tokens_by_modality": [
      {
        "modality": "video",
        "tokens": 28832
      }
    ],
    "total_output_tokens":28832,
    "total_thought_tokens":453
  },
  "steps":[
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "5 second, 9:16 video. Use the image as the first frame."
        },
        {
          "type": "image",
          "uri": "gs://some/path",
          "mime_type": "image/png"
        }
      ]
    },
    {
      "type":"thought",
      "summary":[
        {
          "type":"text",
          "text":"MODEL THOUGHTS"
        }
      ]
    },
    { 
      "type":"model_output",
      "content":[
        {
          "type":"video",
          "uri":"gs://some/output_path/123.mp4",
          "mime_type":"video/mp4" 
        }
      ]
    }
  ],
  "object":"interaction",
  "role":"model",
  "created":"2026-05-29T02:17:56Z",
  "updated":"2026-05-29T02:17:56Z"
}
```

使用內嵌傳遞時（`"delivery": "inline"` 且
省略 `gcs_uri`），`model_output` 步驟會在
`steps[].content[].data` 中傳回完整的影片（base64 編碼的
位元組字串），並附帶
`"mime_type": "video/mp4"`，而非 `uri`：

```
{
  "type": "model_output",
  "content": [
    {
      "type": "video",
      "data": "BASE64_ENCODED_VIDEO",
      "mime_type": "video/mp4"
    }
  ]
}
```

<br />

## 使用 Veo 延伸影片

下列範例說明如何延伸 Veo 影片：
<br />


### Console

1. 在 Google Cloud 控制台中，前往 **Agent Platform \> Media Studio**
   頁面。

   [Media Studio](https://console.cloud.google.com/agent-platform/studio/media/video)
2. 按一下 **Video**。

3. 在 **Task** 選單中，選取 **Video extension**。

4. 從 **Model** 選單中，從顯示的選項中選取一個模型。

5. 在 **Input video** 區段中，按一下 **Add**。

6. 在 **Prompt** 方塊中，輸入描述要產生之影片的文字提示詞
   。

7. 選用：調整下列 **Parameters**：

   - **Number of results**：調整滑桿或輸入 **1**
     至 **4** 之間的值。

   - **Video length**：從選單中選取影片長度。

- **Output directory**：按一下 **Browse**，建立或選取一個 [Cloud Storage 值區](https://docs.cloud.google.com/storage/docs/buckets.md.txt) 來儲存產生的檔案。

1. 按一下 **Run**。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


詳情請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/)。


設定環境變數，以搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

```python
import time
from google import genai
from google.genai.types import GenerateVideosConfig, Video

client = genai.Client()

# TODO(developer): Update and un-comment below line
# output_gcs_uri = "gs://your-bucket/your-prefix"

operation = client.models.generate_videos(
    model="veo-3.1-generate-preview",
    prompt="a butterfly flies in and lands on the flower",
    video=Video(
        uri="gs://cloud-samples-data/generative-ai/video/flower.mp4",
        mime_type="video/mp4",
    ),
    config=GenerateVideosConfig(
        output_gcs_uri=output_gcs_uri,
    ),
)

while not operation.done:
    time.sleep(15)
    operation = client.operations.get(operation)
    print(operation)

if operation.response:
    print(operation.result.generated_videos[0].video.uri)

# Example response:
# gs://your-bucket/your-prefix
```

### REST

如需 Veo API 的詳細資訊，請參閱下列內容：

- [方法：
  `endpoints.predict`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict)
- [`VideoGenerationModelInstance`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelInstance.md.txt)
- [`VideoGenerationModelParams`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelParams.md.txt)
- [`VideoGenerationModelResult`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelResult.md.txt)

1. 使用下列指令傳送影片生成請求。此
   請求會啟動一項長時間執行作業，並將輸出儲存至您指定的
   Cloud Storage 值區。


   在使用任何請求資料之前，
   請先進行以下替換：
   - `PROJECT_ID`：代表您的 Google Cloud 專案 ID 的字串。
   - `MODEL_ID`：代表要使用的模型 ID 的字串。延伸影片時請使用下列其中之一：
     - **Veo 3.1: `veo-3.1-generate-001`**
     - **Veo 3.1: `veo-3.1-fast-generate-001`**
   - `TEXT_PROMPT`：用來引導影片生成的文字提示詞。
   - `PATH_TO_VIDEO`：代表您要延伸的 Veo 影片的 Cloud Storage 路徑的字串。例如：`"gs://video-bucket/input/veo-video.mp4"`。
   - `OUTPUT_STORAGE_URI`：選用：代表用來儲存輸出影片的 Cloud Storage 值區的字串。若未提供，影片位元組會在回應中傳回。例如：`"gs://video-bucket/output/"`。
   - `RESPONSE_COUNT`：要產生的影片檔案數量。可接受的值範圍為 `1`-`4`。
   - **其他選用參數**

     依您的使用案例使用下列選用變數。在 `"parameters": {}` 物件中加入下列部分或全部參數。

     ```
     "parameters": {
       "aspectRatio": "ASPECT_RATIO",
       "negativePrompt": "NEGATIVE_PROMPT",
       "personGeneration": "PERSON_SAFETY_SETTING",
       // "resolution": RESOLUTION, // Veo 3 models only
       "sampleCount": RESPONSE_COUNT,
       "seed": SEED_NUMBER
     }
     ```
     - `ASPECT_RATIO`：選用：描述所產生影片長寬比的字串值。您可以使用下列值：
       - `"16:9"` 代表橫向
       - `"9:16"` 代表直向

       預設值為 `"16:9"`
     - `NEGATIVE_PROMPT`：選用：描述您不想讓模型產生的內容的字串值。
     - `PERSON_SAFETY_SETTING`：選用：控制人物或臉部生成安全設定的字串值。您可以使用下列值：
       - `"allow_adult"`：僅允許產生成人的人物與臉部。
       - `"disallow"`：不產生人物或臉部。

       預設值為 `"allow_adult"`。
     - `RESOLUTION`：選用：控制所產生影片解析度的字串值。**僅 Veo 3 模型支援。** 您可以使用下列值：
       - `"720p"`
       - `"1080p"`
       - `"4k"`（僅 Veo 3.1 Preview 模型）

       預設值為 `"720p"`。
     - `RESPONSE_COUNT`：選用。描述要產生之影片數量的整數值。可接受的值範圍為 `1`-`4`。
     - `SEED_NUMBER`：選用。模型用來產生確定性影片的 uint32 值。在請求中指定 seed 編號且不變更其他參數，可引導模型產生相同的影片。可接受的值範圍為 `0`-`4294967295`。


   HTTP 方法與 URL：

   ```
   POST https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:predictLongRunning
   ```


   請求 JSON 主體：

   ```
   {
     "instances": [
       {
         "prompt": "TEXT_PROMPT",
          "video": {
            "gcsUri": "PATH_TO_VIDEO",
            "mimeType": "video/mp4"
          }
       }
     ],
     "parameters": {
       "storageUri": "OUTPUT_STORAGE_URI",
       "sampleCount": RESPONSE_COUNT
     }
   }
   ```

   如要傳送請求，請選擇下列其中一種方式：

   #### curl

   > [!NOTE]
   > **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


   將請求主體儲存在名為 `request.json` 的檔案中，
   並執行下列指令：

   ```
   curl -X POST \
        -H "Authorization: Bearer $(gcloud auth print-access-token)" \
        -H "Content-Type: application/json; charset=utf-8" \
        -d @request.json \
        "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:predictLongRunning"
   ```

   #### PowerShell

   > [!NOTE]
   > **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


   將請求主體儲存在名為 `request.json` 的檔案中，
   並執行下列指令：

   ```
   $cred = gcloud auth print-access-token
   $headers = @{ "Authorization" = "Bearer $cred" }

   Invoke-WebRequest `
       -Method POST `
       -Headers $headers `
       -ContentType: "application/json; charset=utf-8" `
       -InFile request.json `
       -Uri "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:predictLongRunning" | Select-Object -Expand Content
   ```
   此請求會傳回帶有唯一作業 ID 的完整作業名稱。使用此完整作業名稱來輪詢影片生成請求的狀態。

   ```
   {
     "name":
     "projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID/operations/a1b07c8e-7b5a-4aba-bb34-3e1ccb8afcc8"
   }
   ```

   <br />

2. 選用：檢查影片生成長時間執行
   作業的狀態。


   在使用任何請求資料之前，
   請先進行以下替換：
   - <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
   - <var translate="no">MODEL_ID</var>：要使用的模型 ID。
   - <var translate="no">OPERATION_ID</var>：原始產生影片請求所傳回的唯一作業 ID。


   HTTP 方法與 URL：

   ```
   POST https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:fetchPredictOperation
   ```


   請求 JSON 主體：

   ```
   {
     "operationName": "projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID/operations/OPERATION_ID"
   }
   ```

   如要傳送請求，請選擇下列其中一種方式：

   #### curl

   > [!NOTE]
   > **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


   將請求主體儲存在名為 `request.json` 的檔案中，
   並執行下列指令：

   ```
   curl -X POST \
        -H "Authorization: Bearer $(gcloud auth print-access-token)" \
        -H "Content-Type: application/json; charset=utf-8" \
        -d @request.json \
        "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:fetchPredictOperation"
   ```

   #### PowerShell

   > [!NOTE]
   > **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


   將請求主體儲存在名為 `request.json` 的檔案中，
   並執行下列指令：

   ```
   $cred = gcloud auth print-access-token
   $headers = @{ "Authorization" = "Bearer $cred" }

   Invoke-WebRequest `
       -Method POST `
       -Headers $headers `
       -ContentType: "application/json; charset=utf-8" `
       -InFile request.json `
       -Uri "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:fetchPredictOperation" | Select-Object -Expand Content
   ```
   此請求會傳回作業的相關資訊，包括作業是否仍在執行或已完成。

   #### 回應

   ```
   {
     "name": "projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID/operations/OPERATION_ID",
     "done": true,
     "response": {
       "raiMediaFilteredCount": 0,
       "@type": "type.googleapis.com/cloud.ai.large_models.vision.GenerateVideoResponse",
       "videos": [
         {
           "gcsUri":"gs://BUCKET_NAME/TIMESTAMPED_FOLDER/sample_0.mp4",
           "mimeType": "video/mp4"
         }
       ]
     }
   }
   ```

   <br />

<br />

## 後續步驟

- [影片生成提示詞指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide.md.txt)

- [產生影片的最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice.md.txt)

- [從文字提示詞產生影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-text.md.txt)

- [從圖像產生影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-an-image.md.txt)

- [使用第一個與最後一個影片
  影格產生影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-first-and-last-frames)

- [從參考素材產生影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-references.md.txt)

- [編輯影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/edit-videos.md.txt)

- [放大影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/upscale-videos.md.txt)

- [瞭解 Gemini Enterprise Agent Platform 上
  Veo 的負責任 AI 與使用指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/responsible-ai-and-usage-guidelines)
