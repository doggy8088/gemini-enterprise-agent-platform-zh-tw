---
title: "從文字生成影片"
original_title: "Generate Videos From Text"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-text"
lastmod: "2026-11-24T17:59:54+00:00"
---

您可以使用 Gemini Enterprise Agent Platform 上的 Gemini Omni 或 Veo，從文字提示詞生成新影片。支援的介面包括 Google Cloud 控制台與 Agent Platform API。

以下模型支援從文字提示詞生成影片：

**Gemini Omni**

#### 點擊展開支援的模型

- [`gemini-omni-flash-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-flash-preview.md.txt) preview
- [`gemini-omni-1.2-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt)
- [`gemini-omni-1.1-flash-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-1-flash.md.txt) preview

**Veo**

#### 點擊展開支援的模型

- [`veo-3.1-lite-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-lite-generate-001-preview) preview
- [`veo-3.1-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001)
- [`veo-3.1-fast-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001)

如需進一步瞭解如何撰寫有效的影片生成文字提示詞，請參閱[影片生成提示詞指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide)。

[在 Colab 中試用 Gemini Omni](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb)

## 事前準備

1. 為您的環境設定驗證。

   選取您打算如何使用本頁範例的頁籤：

   ### Console


   透過 Google Cloud 控制台存取 Google Cloud 服務與 API 時，不需要設定驗證。

   ### REST


   若要在本機開發環境中使用本頁的 REST API 範例，請使用您提供給 gcloud CLI 的憑證。
   1. [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。
   2. 如果您使用外部身分提供者 (IdP)，必須先[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


   如需進一步資訊，請參閱 Google Cloud 驗證文件中的[使用 REST 進行驗證](https://docs.cloud.google.com/docs/authentication/rest.md.txt)。

## 使用 Gemini Omni 生成影片

如要使用 Gemini Omni 生成影片，請參閱以下
範例。這些範例雖然以文字轉影片為主，但也可以延伸
到其他使用案例，例如提供起始圖片來引導
生成。使用 `gemini-omni-1.2-flash` 時，您可以生成長度
3 到 15 秒的影片（預覽模型為 3 到 10 秒）、指定
`generation_config.seed` 以取得可重現的結果，並附加自訂中繼資料
[labels](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/add-labels-to-api-calls.md.txt) (`labels`)，以便整理
請求並追蹤帳單費用。

### REST

影片生成可能需要超過一分鐘才能完成。您可以依工作流程，從以下幾種互動模式中選擇：

- **同步：無狀態**：將 `store` 設為 `false`，即可在單一請求中生成影片，且不會在伺服器上保留互動狀態。
- **同步：有狀態**：將 `store` 設為 `true`，即可保留互動狀態，讓您稍後擷取結果，或引用互動 ID 進行多輪影片編輯。
- **同步：有狀態串流**：將 `store` 與 `stream` 都設為 `true`，即可在模型生成過程中逐步接收模型想法，接著在單一 `step.delta` 事件 (`"type": "video"`) 中收到輸出影片。
- **非同步**：將 `background` 設為 `true`，即可在背景執行影片生成，稍後再使用互動 ID 擷取結果。

已儲存與非同步的互動最多保留 7 天。

在 `response_format` 中設定 `"delivery": "uri"` 時，您也必須指定 `gcs_uri`。當 `"delivery"` 為 `"uri"` 卻省略 `gcs_uri` 時，會傳回 `400 INVALID_ARGUMENT` 錯誤。

一元回應會在 `steps[].content[].uri` 中傳回 Cloud Storage URI，串流回應則在 `delta.uri` 中傳回。如要改為在回應中內嵌傳回影片位元組，請將 `"delivery"` 設為 `"inline"` 並省略 `gcs_uri`（`"delivery"` 為 `"inline"` 時不支援 `gcs_uri`）。使用內嵌傳遞時，影片輸出會以 base64 編碼的位元組字串形式，連同 `"mime_type": "video/mp4"` 一併傳回，位置為 `steps[].content[].data`（一元 `POST` 與 `GET`）或 `delta.data`（SSE `step.delta`）。與文字或音訊 delta 不同，內嵌影片不會跨多個 `step.delta` 事件分塊傳遞——每部生成的影片都會在單一 `step.delta` 事件中，以一個完整的 base64 酬載傳遞。

對於大型或高解析度影片，請使用 `"delivery": "uri"` 搭配 `gcs_uri`，以避免龐大的 HTTP 或單一事件 SSE 回應酬載。

如需進一步瞭解如何透過 Interactions API 使用 Gemini Omni 模型，請參閱 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt)。

### 同步：無狀態


使用任何請求資料之前，請先進行以下替換：

- `PROJECT_ID`：代表您 Google Cloud 專案 ID 的字串。
- `MODEL_ID`：代表要使用之模型 ID 的字串。可接受的值如下：
  - `"gemini-omni-1.2-flash"`
  - `"gemini-omni-1.1-flash-preview"`
  - `"gemini-omni-flash-preview"`
- `TEXT_PROMPT`：用來引導影片生成的文字提示詞。
- `CLOUD_STORAGE_OUTPUT_URI`：代表用來儲存輸出影片之 Cloud Storage 值區的字串（例如 `"gs://video-bucket/output/"`）。當 `delivery` 設為 `"uri"` 時為必填。如要改為在回應中內嵌傳回影片位元組，請將 `"delivery"` 設為 `"inline"`，並從 `response_format` 中省略 `gcs_uri`。
- `ASPECT_RATIO`：選用：代表輸出影片預期長寬比的字串。若未提供，長寬比會從提示詞推斷。可接受的值如下：
  - `"16:9"`
  - `"9:16"`
- `OUTPUT_RESOLUTION`：


  選用：代表影片輸出解析度的字串。若未提供，輸出預設為 720p。


  `gemini-omni-1.2-flash` 與
  `gemini-omni-1.1-flash-preview` 支援以下
  值：
  - `"360p"`
  - `"720p"`
  - `"1080p"`
  - `"4k"`


  `gemini-omni-flash-preview` 僅支援
  `"720p"`。
- `DURATION`：代表生成之影片檔案長度的字串。允許的字串為 `gemini-omni-1.2-flash` 介於 `3` 到 `15` 之間的整數（預覽模型為 `3` 到 `10`），後面加上代表秒數的 "s"。例如 `"10s"` 或 `"15s"`。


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
    }
  ],
  "response_format": [
    {
      "type": "video",
      "delivery": "uri",
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI",
      "aspect_ratio": "ASPECT_RATIO",
      "resolution": "OUTPUT_RESOLUTION",
      "duration": "DURATION"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "text_to_video"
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
```回應包含一個互動，其中包括模型想法與一部輸出影片。

```
{
  "id":"INTERACTION_ID",
  "model":"gemini-omni-flash-preview",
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


使用任何請求資料之前，請先進行以下替換：

- `PROJECT_ID`：代表您 Google Cloud 專案 ID 的字串。
- `MODEL_ID`：代表要使用之模型 ID 的字串。可接受的值如下：
  - `"gemini-omni-1.2-flash"`
  - `"gemini-omni-1.1-flash-preview"`
- `TEXT_PROMPT`：用來引導影片生成的文字提示詞。
- `CLOUD_STORAGE_OUTPUT_URI`：代表用來儲存輸出影片之 Cloud Storage 值區的字串（例如 `"gs://video-bucket/output/"`）。當 `delivery` 設為 `"uri"` 時為必填。如要改為在回應中內嵌傳回影片位元組，請將 `"delivery"` 設為 `"inline"`，並從 `response_format` 中省略 `gcs_uri`。
- `ASPECT_RATIO`：選用：代表輸出影片預期長寬比的字串。若未提供，長寬比會從提示詞推斷。可接受的值如下：
  - `"16:9"`
  - `"9:16"`
- `DURATION`：代表生成之影片檔案長度的字串。允許的字串為 `gemini-omni-1.2-flash` 介於 `3` 到 `15` 之間的整數（預覽模型為 `3` 到 `10`），後面加上代表秒數的 "s"。例如 `"10s"` 或 `"15s"`。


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
  ]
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
```回應包含一個互動，其中包括模型想法與一部輸出影片。

```
{
  "id":"INTERACTION_ID",
  "status":"completed",
  "usage":{
    "total_tokens":17615,
    "total_input_tokens":21,
    "input_tokens_by_modality":[
      {
        "modality":"text",
        "tokens":21
      }
    ],
    "total_output_tokens":17376,
    "output_tokens_by_modality":[
      {
        "modality":"video",
        "tokens":17376
      }
    ],
    "total_thought_tokens":218
  },
  "created":"2026-08-12T21:28:40Z",
  "updated":"2026-08-12T21:28:40Z",
  "event_id":"EVENT_ID",
  "steps":[
    {
      "signature":"...",
      "summary":[
        {
          "text":"MODEL THOUGHTS",
          "type":"text"
        },
        {
          "text":"MODEL THOUGHTS",
          "type":"text"
        }
      ],
      "type":"thought"
    },
    {
      "content":[
        {
          "mime_type":"video/mp4",
          "uri":"gs://some/output_path/123.mp4",
          "type":"video"
        }
      ],
      "type":"model_output"
    }
  ],
  "object":"interaction",
  "model":"gemini-omni-flash-preview"
}
```使用 `INTERACTION_ID` 取得生成的影片：


使用任何請求資料之前，請先進行以下替換：

- `PROJECT_ID`：代表您 Google Cloud 專案 ID 的字串。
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
```回應格式與以下內容類似：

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


使用內嵌傳遞時（`"delivery": "inline"` 且省略 `gcs_uri`），`model_output` 步驟會在 `steps[].content[].data` 中傳回完整的影片（base64 編碼的位元組字串），並附帶 `"mime_type": "video/mp4"`，而不是 `uri`：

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


使用任何請求資料之前，請先進行以下替換：

- `PROJECT_ID`：代表您 Google Cloud 專案 ID 的字串。
- `MODEL_ID`：代表要使用之模型 ID 的字串。可接受的值如下：
  - `"gemini-omni-1.2-flash"`
  - `"gemini-omni-1.1-flash-preview"`
- `TEXT_PROMPT`：用來引導影片生成的文字提示詞。
- `CLOUD_STORAGE_OUTPUT_URI`：代表用來儲存輸出影片之 Cloud Storage 值區的字串（例如 `"gs://video-bucket/output/"`）。當 `delivery` 設為 `"uri"` 時為必填。如要改為在回應中內嵌傳回影片位元組，請將 `"delivery"` 設為 `"inline"`，並從 `response_format` 中省略 `gcs_uri`。
- `ASPECT_RATIO`：選用：代表輸出影片預期長寬比的字串。若未提供，長寬比會從提示詞推斷。可接受的值如下：
  - `"16:9"`
  - `"9:16"`
- `DURATION`：代表生成之影片檔案長度的字串。允許的字串為 `gemini-omni-1.2-flash` 介於 `3` 到 `15` 之間的整數（預覽模型為 `3` 到 `10`），後面加上代表秒數的 "s"。例如 `"10s"` 或 `"15s"`。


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
  ]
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
```回應包含一個互動，其中包括模型想法與一部輸出影片。

```
event: interaction.created
data: {"interaction":{"id":"INTERACTION_ID","status":"in_progress","object":"interaction","model":"gemini-omni-flash-preview"},"event_type":"interaction.created"}

event: interaction.status_update
data: {"interaction_id":"INTERACTION_ID","status":"in_progress","event_type":"interaction.status_update"}

event: step.start
data: {"index":0,"step":{"type":"thought"},"event_type":"step.start"}

event: step.delta
data: {"index":0,"delta":{"content":{"text":"MODEL THOUGHTS","type":"text"},"type":"thought_summary"},"event_id":"EVENT_ID","event_type":"step.delta"}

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
data: {"interaction":{"id":"INTERACTION_ID","status":"completed","usage":{"total_tokens":17812,"total_input_tokens":21,"input_tokens_by_modality":[{"modality":"text","tokens":21}],"total_output_tokens":17376,"output_tokens_by_modality":[{"modality":"video","tokens":17376}],"total_thought_tokens":415},"created":"2026-08-12T21:26:20Z","updated":"2026-08-12T21:26:20Z","event_id":"EVENT_ID","object":"interaction","model":"gemini-omni-flash-preview"},"event_id":"EVENT_ID","event_type":"interaction.completed"}

event: done
data: [DONE]
```


使用內嵌傳遞時（`"delivery": "inline"` 且省略 `gcs_uri`），影片 `step.delta` 事件會在 `delta.data` 中傳回影片位元組（base64 編碼字串），並附帶 `"mime_type": "video/mp4"`，而不是 `delta.uri`：

```
event: step.delta
data: {"index":1,"delta":{"mime_type":"video/mp4","data":"BASE64_ENCODED_VIDEO","type":"video"},"event_id":"EVENT_ID","event_type":"step.delta"}
```


與文字 (`"type": "text"`) 或音訊
(`"type": "audio"`) delta 不同，內嵌影片不會跨
多個 `step.delta` 事件分塊傳遞。每部生成的影片都會在單一 `step.delta`
事件 (`"type": "video"`) 中，以一個完整的 base64 編碼酬載傳遞。請勿跨多個影片 `step.delta` 事件串接
`delta.data`。
對於大型或高解析度影片，請使用 `"delivery": "uri"` 搭配
Cloud Storage 值區 (`gcs_uri`)，以避免龐大的
單一事件 SSE 酬載。
使用 `INTERACTION_ID` 搭配 \`?stream=true\` 來串流已儲存的互動與生成的影片：


使用任何請求資料之前，請先進行以下替換：

- `PROJECT_ID`：代表您 Google Cloud 專案 ID 的字串。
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
```回應是一串 Server-Sent Events (SSE)，格式與以下內容類似：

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


使用內嵌傳遞時（`"delivery": "inline"` 且省略 `gcs_uri`），影片 `step.delta` 事件會在 `delta.data` 中傳回影片位元組（base64 編碼字串），並附帶 `"mime_type": "video/mp4"`，而不是 `delta.uri`：

```
event: step.delta
data: {"index":1,"delta":{"mime_type":"video/mp4","data":"BASE64_ENCODED_VIDEO","type":"video"},"event_id":"EVENT_ID","event_type":"step.delta"}
```


與文字 (`"type": "text"`) 或音訊
(`"type": "audio"`) delta 不同，內嵌影片不會跨
多個 `step.delta` 事件分塊傳遞。每部生成的影片都會在單一 `step.delta`
事件 (`"type": "video"`) 中，以一個完整的 base64 編碼酬載傳遞。請勿跨多個影片 `step.delta` 事件串接
`delta.data`。
對於大型或高解析度影片，請使用 `"delivery": "uri"` 搭配
Cloud Storage 值區 (`gcs_uri`)，以避免龐大的
單一事件 SSE 酬載。

### 非同步


使用任何請求資料之前，請先進行以下替換：

- `PROJECT_ID`：代表您 Google Cloud 專案 ID 的字串。
- `MODEL_ID`：代表要使用之模型 ID 的字串。可接受的值如下：
  - `"gemini-omni-flash-preview"`
  - `"gemini-omni-1.2-flash"`
  - `"gemini-omni-1.1-flash-preview"`
- `TEXT_PROMPT`：用來引導影片生成的文字提示詞。
- `CLOUD_STORAGE_OUTPUT_URI`：代表用來儲存輸出影片之 Cloud Storage 值區的字串（例如 `"gs://video-bucket/output/"`）。當 `delivery` 設為 `"uri"` 時為必填。如要改為在回應中內嵌傳回影片位元組，請將 `"delivery"` 設為 `"inline"`，並從 `response_format` 中省略 `gcs_uri`。
- `ASPECT_RATIO`：選用：代表輸出影片預期長寬比的字串。若未提供，長寬比會從提示詞推斷。可接受的值如下：
  - `"16:9"`
  - `"9:16"`
- `OUTPUT_RESOLUTION`：


  選用：代表影片輸出解析度的字串。若未提供，輸出預設為 720p。


  `gemini-omni-1.2-flash` 與
  `gemini-omni-1.1-flash-preview` 支援以下
  值：
  - `"360p"`
  - `"720p"`
  - `"1080p"`
  - `"4k"`


  `gemini-omni-flash-preview` 僅支援
  `"720p"`。
- `DURATION`：代表生成之影片檔案長度的字串。允許的字串為 `gemini-omni-1.2-flash` 介於 `3` 到 `15` 之間的整數（預覽模型為 `3` 到 `10`），後面加上代表秒數的 "s"。例如 `"10s"` 或 `"15s"`。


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
    }
  ],
  "response_format": [
    {
      "type": "video",
      "delivery": "uri",
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI",
      "aspect_ratio": "ASPECT_RATIO",
      "resolution": "OUTPUT_RESOLUTION",
      "duration": "DURATION"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "text_to_video"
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
```回應包含一個互動 ID，您將用它來取得所生成的影片。

```
{
  "id":"INTERACTION_ID",
  "status":"in_progress",
  "object":"interaction"
}
```稍後，使用 `INTERACTION_ID` 取得生成的影片：


使用任何請求資料之前，請先進行以下替換：

- `PROJECT_ID`：代表您 Google Cloud 專案 ID 的字串。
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
```回應格式與以下內容類似：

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


使用內嵌傳遞時（`"delivery": "inline"` 且省略 `gcs_uri`），`model_output` 步驟會在 `steps[].content[].data` 中傳回完整的影片（base64 編碼的位元組字串），並附帶 `"mime_type": "video/mp4"`，而不是 `uri`：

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

## 使用 Veo 生成影片

以下範例說明如何使用 Veo 透過文字提示詞生成影片：

### Console

1. 在 Google Cloud 控制台中，前往 **Agent Platform \> Media Studio**
   頁面。

   [Media Studio](https://console.cloud.google.com/agent-platform/studio/media/video)
2. 按一下 **Video**。

3. 在 **Task** 選單中，選取 **Text-to-video**。

4. 從 **Model** 選單中，從顯示的選項中選取一個模型。

5. 在 **Prompt** 方塊中，輸入描述要生成之影片的文字提示詞。

6. 選用：調整以下 **Parameters**：

   - **Aspect ratio**：選擇 **16:9** 或 **9:16**。

   - **Number of results**：調整滑桿或輸入介於 **1**
     到 **4** 之間的值。

   - **Video length**：從選單中選取影片長度。

   - **Output directory**：按一下 **Browse**，建立或選取一個
     [Cloud Storage 值區](https://docs.cloud.google.com/storage/docs/buckets.md.txt) 來儲存生成的
     檔案。

7. 按一下 **Run**。

### Python

#### Install

```
pip install --upgrade google-genai
```


如需進一步資訊，請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/)。


設定環境變數，以便透過 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    import time
    from google import genai
    from google.genai.types import GenerateVideosConfig

    client = genai.Client()

    # TODO(developer): Update and un-comment below line
    # output_gcs_uri = "gs://your-bucket/your-prefix"

    operation = client.models.generate_videos(
        model="veo-3.1-generate-001",
        prompt="a cat reading a book",
        config=GenerateVideosConfig(
            aspect_ratio="16:9",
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

### Go

瞭解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如需進一步資訊，請參閱
[SDK 參考文件](https://pkg.go.dev/google.golang.org/genai)。


設定環境變數，以便透過 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    import (
    	"context"
    	"fmt"
    	"io"
    	"time"

    	"google.golang.org/genai"
    )

    // generateVideoWithText shows how to gen video from text.
    func generateVideoWithText(w io.Writer, outputGCSURI string) error {
    	//outputGCSURI = "gs://your-bucket/your-prefix"
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}

    	config := &genai.GenerateVideosConfig{
    		AspectRatio:  "16:9",
    		OutputGCSURI: outputGCSURI,
    	}

    	modelName := "veo-3.0-generate-preview"
    	prompt := "a cat reading a book"
    	operation, err := client.Models.GenerateVideos(ctx, modelName, prompt, nil, config)
    	if err != nil {
    		return fmt.Errorf("failed to start video generation: %w", err)
    	}

    	// Polling until the operation is done
    	for !operation.Done {
    		time.Sleep(15 * time.Second)
    		operation, err = client.Operations.GetVideosOperation(ctx, operation, nil)
    		if err != nil {
    			return fmt.Errorf("failed to get operation status: %w", err)
    		}
    	}

    	if operation.Response != nil && len(operation.Response.GeneratedVideos) > 0 {
    		videoURI := operation.Response.GeneratedVideos[0].Video.URI
    		fmt.Fprintln(w, videoURI)
    		return nil
    	}

    	// Example response:
    	// gs://your-bucket/your-prefix/videoURI

    	return fmt.Errorf("video generation failed or returned no results")
    }

### Node.js

#### Install

```
npm install @google/genai
```


如需進一步資訊，請參閱
[SDK 參考文件](https://googleapis.github.io/js-genai/)。


設定環境變數，以便透過 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    const {GoogleGenAI} = require('@google/genai');

    const GOOGLE_CLOUD_PROJECT = process.env.GOOGLE_CLOUD_PROJECT;
    const GOOGLE_CLOUD_LOCATION = process.env.GOOGLE_CLOUD_LOCATION || 'global';

    async function generateVideo(
      outputGcsUri,
      projectId = GOOGLE_CLOUD_PROJECT,
      location = GOOGLE_CLOUD_LOCATION
    ) {
      const client = new GoogleGenAI({
        vertexai: true,
        project: projectId,
        location: location,
      });

      let operation = await client.models.generateVideos({
        model: 'veo-3.1-fast-generate-001',
        prompt: 'a cat reading a book',
        config: {
          aspectRatio: '16:9',
          outputGcsUri: outputGcsUri,
        },
      });

      while (!operation.done) {
        await new Promise(resolve => setTimeout(resolve, 15000));
        operation = await client.operations.get({operation: operation});
        console.log(operation);
      }

      if (operation.response) {
        console.log(operation.response.generatedVideos[0].video.uri);
      }
      return operation;
    }

### Java

瞭解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如需進一步資訊，請參閱
[SDK 參考文件](https://central.sonatype.com/artifact/com.google.genai/google-genai)。


設定環境變數，以便透過 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />


    import com.google.genai.Client;
    import com.google.genai.types.GenerateVideosConfig;
    import com.google.genai.types.GenerateVideosOperation;
    import com.google.genai.types.GenerateVideosResponse;
    import com.google.genai.types.GenerateVideosSource;
    import com.google.genai.types.GeneratedVideo;
    import com.google.genai.types.GetOperationConfig;
    import com.google.genai.types.Video;
    import java.util.concurrent.TimeUnit;

    public class VideoGenWithTxt {

      public static void main(String[] args) throws InterruptedException {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "veo-3.1-generate-001";
        String outputGcsUri = "gs://your-bucket/your-prefix";
        generateContent(modelId, outputGcsUri);
      }

      // Generates a video with a text prompt.
      public static String generateContent(String modelId, String outputGcsUri)
          throws InterruptedException {
        // Client Initialization. Once created, it can be reused for multiple requests.
        try (Client client = Client.builder().location("global").vertexAI(true).build()) {

          GenerateVideosOperation operation =
              client.models.generateVideos(
                  modelId,
                  GenerateVideosSource.builder().prompt("a cat reading a book").build(),
                  GenerateVideosConfig.builder()
                      .aspectRatio("16:9")
                      .outputGcsUri(outputGcsUri)
                      .build());

          while (!operation.done().orElse(false)) {
            TimeUnit.SECONDS.sleep(15);
            operation =
                client.operations.getVideosOperation(operation, GetOperationConfig.builder().build());
          }

          String generatedVideoUri =
              operation
                  .response()
                  .flatMap(GenerateVideosResponse::generatedVideos)
                  .flatMap(videos -> videos.stream().findFirst())
                  .flatMap(GeneratedVideo::video)
                  .flatMap(Video::uri)
                  .orElseThrow(
                      () ->
                          new IllegalStateException(
                              "Could not get the URI from the generated video"));

          System.out.println("Generated video URI: " + generatedVideoUri);
          // Example response:
          // Generated video URI: gs://your-bucket/your-prefix/generated-video-123.mp4
          return generatedVideoUri;
        }
      }
    }

### REST

如需進一步瞭解 Veo API，請參閱以下內容：

- [方法：
  `endpoints.predict`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict)
- [`VideoGenerationModelInstance`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelInstance.md.txt)
- [`VideoGenerationModelParams`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelParams.md.txt)
- [`VideoGenerationModelResult`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelResult.md.txt)

1. 使用下列指令傳送影片生成請求。這個
   請求會啟動一項長時間執行作業，並將輸出儲存到您指定的
   Cloud Storage 值區。


   使用任何請求資料之前，
   請先進行以下替換：
   - `PROJECT_ID`：代表您 Google Cloud 專案 ID 的字串。
   - `MODEL_ID`：代表要使用之模型 ID 的字串。可接受的值如下：
     - **Veo 3.1:** `"veo-3.1-generate-001"`
     - **Veo 3.1:** `"veo-3.1-fast-generate-001"`
   - `TEXT_PROMPT`：用來引導影片生成的文字提示詞。
   - `OUTPUT_STORAGE_URI`：選用：代表用來儲存輸出影片之 Cloud Storage 值區的字串。若未提供，影片位元組會在回應中傳回。例如：`"gs://video-bucket/output/"`。
   - `RESPONSE_COUNT`：要生成的影片檔案數量。可接受的值範圍為 `1`-`4`。
   - `DURATION`：代表生成之影片檔案長度的整數。可接受的值為 `4`、`6` 或 `8`。預設值為 `8`。
   - **其他選用參數**

     依您的使用案例使用以下選用變數。在 `"parameters": {}` 物件中加入下列部分或全部參數。

     ```
     "parameters": {
       "aspectRatio": "ASPECT_RATIO",
       "negativePrompt": "NEGATIVE_PROMPT",
       "personGeneration": "PERSON_SAFETY_SETTING",
       // "resolution": RESOLUTION, // Veo 3 models only
       "sampleCount": RESPONSE_COUNT,
       "seed": SEED_NUMBER
     }
     ```     - `ASPECT_RATIO`：選用：描述生成影片長寬比的字串值。您可以使用以下值：
       - `"16:9"`（橫向）
       - `"9:16"`（直向）

       預設值為 `"16:9"`
     - `NEGATIVE_PROMPT`：選用：描述您希望防止模型生成之內容的字串值。
     - `PERSON_SAFETY_SETTING`：選用：控制生成人物或臉部之安全性設定的字串值。您可以使用以下值：
       - `"allow_adult"`：僅允許生成成人人物與臉部。
       - `"disallow"`：不生成人物或臉部。

       預設值為 `"allow_adult"`。
     - `RESOLUTION`：選用：控制生成影片解析度的字串值。**僅 Veo 3 模型支援。** 您可以使用以下值：
       - `"720p"`
       - `"1080p"`
       - `"4k"`（僅 Veo 3.1 Preview 模型）

       預設值為 `"720p"`。
     - `RESPONSE_COUNT`：選用。描述要生成之影片數量的整數值。可接受的值範圍為 `1`-`4`。
     - `SEED_NUMBER`：選用。模型用來生成確定性影片的 uint32 值。在不變更其他參數的情況下，於請求中指定種子編號可引導模型產生相同的影片。可接受的值範圍為 `0`-`4294967295`。


   HTTP 方法與 URL：

   ```
   POST https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:predictLongRunning
   ```


   請求 JSON 主體：

   ```
   {
     "instances": [
       {
         "prompt": "TEXT_PROMPT"
       }
     ],
     "parameters": {
       "storageUri": "OUTPUT_STORAGE_URI",
       "sampleCount": "RESPONSE_COUNT"
     }
   }
   ```

   如要傳送請求，請選擇下列其中一種方式：

   #### curl

   > [!NOTE]
   > **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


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
   > **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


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
   ```   此請求會傳回帶有唯一作業 ID 的完整作業名稱。請使用這個完整作業名稱來輪詢影片生成請求的狀態。

   ```
   {
     "name": "projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID/operations/a1b07c8e-7b5a-4aba-bb34-3e1ccb8afcc8"
   }
   ```

   <br />

2. 選用：檢查影片生成長時間執行
   作業的狀態。


   使用任何請求資料之前，
   請先進行以下替換：
   - <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
   - <var translate="no">MODEL_ID</var>：要使用的模型 ID。
   - <var translate="no">OPERATION_ID</var>：原始生成影片請求所傳回的唯一作業 ID。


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
   > **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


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
   > **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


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
   ```   此請求會傳回作業相關資訊，包括作業是否仍在執行或已完成。

   #### Response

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

- [生成影片的最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice.md.txt)

- [從圖片生成影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-an-image.md.txt)

- [從第一個與最後一個影片
  影格生成影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-first-and-last-frames)

- [從參考資料生成影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-references.md.txt)

- [延伸影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/extend-videos.md.txt)

- [編輯影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/edit-videos.md.txt)

- [放大影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/upscale-videos.md.txt)

- [瞭解 Gemini Enterprise Agent Platform 上 Veo 的負責任 AI 與使用指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/responsible-ai-and-usage-guidelines)