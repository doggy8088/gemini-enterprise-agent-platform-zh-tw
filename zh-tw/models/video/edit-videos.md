---
title: "編輯影片"
original_title: "Edit videos"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/edit-videos"
lastmod: "2026-11-24T17:59:04+00:00"
---

您可以使用 Gemini Omni 模型，透過
Google Cloud 控制台或 Agent Platform API 來編輯影片。

以下模型支援編輯影片：

#### 點按展開支援的模型

- [`gemini-omni-flash-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-flash-preview.md.txt) preview
- [`gemini-omni-1.2-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt)
- [`gemini-omni-1.1-flash-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-1-flash.md.txt) preview

如需瞭解如何為影片生成撰寫有效的文字提示詞，
請參閱[影片生成提示詞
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

## 使用 Gemini Omni 編輯影片

如要使用 Gemini Omni 編輯影片，請提供一段輸入影片以及
描述編輯內容的文字提示詞。輸入影片的長度必須與
輸出影片的長度相符（`gemini-omni-1.2-flash` 為 3 至 15 秒，
preview 模型為 3 至 10 秒，輸入影片長度上限為
15 秒）。使用 `gemini-omni-1.2-flash` 時，您還可以在 `input` 陣列中加入最多
兩張選用的參考圖像（`"type": "image"`）來
引導編輯後的影片、指定 `generation_config.seed` 以獲得可重現的
結果，並附加自訂中繼資料
[標籤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/add-labels-to-api-calls.md.txt)（`labels`）來整理
請求並追蹤帳單費用。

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
  - `"gemini-omni-flash-preview"`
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
- `OUTPUT_RESOLUTION`：


  選用：代表影片輸出解析度的字串。若未
  提供，輸出預設為 720p。


  `gemini-omni-1.2-flash` 與
  `gemini-omni-1.1-flash-preview` 支援以下
  值：
  - `"360p"`
  - `"720p"`
  - `"1080p"`
  - `"4k"`


  `gemini-omni-flash-preview` 僅支援
  `"720p"`。
- `CLOUD_STORAGE_OUTPUT_URI`：代表用來儲存輸出影片的 Cloud Storage 值區的字串（例如 `"gs://video-bucket/output/"`）。當 `delivery` 設為 `"uri"` 時為必填。如要在回應中改為內嵌傳回影片位元組，請將 `"delivery"` 設為 `"inline"`，並從 `response_format` 中省略 `gcs_uri`。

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
      "resolution": "OUTPUT_RESOLUTION",
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "edit"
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
  - `"gemini-omni-flash-preview"`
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
- `OUTPUT_RESOLUTION`：


  選用：代表影片輸出解析度的字串。若未
  提供，輸出預設為 720p。


  `gemini-omni-1.2-flash` 與
  `gemini-omni-1.1-flash-preview` 支援以下
  值：
  - `"360p"`
  - `"720p"`
  - `"1080p"`
  - `"4k"`


  `gemini-omni-flash-preview` 僅支援
  `"720p"`。
- `CLOUD_STORAGE_OUTPUT_URI`：代表用來儲存輸出影片的 Cloud Storage 值區的字串（例如 `"gs://video-bucket/output/"`）。當 `delivery` 設為 `"uri"` 時為必填。如要在回應中改為內嵌傳回影片位元組，請將 `"delivery"` 設為 `"inline"`，並從 `response_format` 中省略 `gcs_uri`。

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
      "resolution": "OUTPUT_RESOLUTION",
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "edit"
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
  - `"gemini-omni-flash-preview"`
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
- `OUTPUT_RESOLUTION`：


  選用：代表影片輸出解析度的字串。若未
  提供，輸出預設為 720p。


  `gemini-omni-1.2-flash` 與
  `gemini-omni-1.1-flash-preview` 支援以下
  值：
  - `"360p"`
  - `"720p"`
  - `"1080p"`
  - `"4k"`


  `gemini-omni-flash-preview` 僅支援
  `"720p"`。
- `CLOUD_STORAGE_OUTPUT_URI`：代表用來儲存輸出影片的 Cloud Storage 值區的字串（例如 `"gs://video-bucket/output/"`）。當 `delivery` 設為 `"uri"` 時為必填。如要在回應中改為內嵌傳回影片位元組，請將 `"delivery"` 設為 `"inline"`，並從 `response_format` 中省略 `gcs_uri`。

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
      "resolution": "OUTPUT_RESOLUTION",
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "edit"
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
  - `"gemini-omni-flash-preview"`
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
- `OUTPUT_RESOLUTION`：


  選用：代表影片輸出解析度的字串。若未
  提供，輸出預設為 720p。


  `gemini-omni-1.2-flash` 與
  `gemini-omni-1.1-flash-preview` 支援以下
  值：
  - `"360p"`
  - `"720p"`
  - `"1080p"`
  - `"4k"`


  `gemini-omni-flash-preview` 僅支援
  `"720p"`。
- `CLOUD_STORAGE_OUTPUT_URI`：代表用來儲存輸出影片的 Cloud Storage 值區的字串（例如 `"gs://video-bucket/output/"`）。當 `delivery` 設為 `"uri"` 時為必填。如要在回應中改為內嵌傳回影片位元組，請將 `"delivery"` 設為 `"inline"`，並從 `response_format` 中省略 `gcs_uri`。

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
      "resolution": "OUTPUT_RESOLUTION",
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "edit"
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

## 後續步驟

- [影片生成提示詞指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide.md.txt)

- [產生影片的最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice.md.txt)

- [從文字提示詞產生影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-text.md.txt)

- [從圖像產生影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-an-image.md.txt)

- [使用第一個與最後一個影片
  影格產生影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-first-and-last-frames)

- [從參考素材產生影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-references.md.txt)

- [延伸影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/extend-videos.md.txt)

- [放大影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/upscale-videos.md.txt)

- [瞭解 Gemini Enterprise Agent Platform 上 Veo 的負責任 AI 與使用指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/responsible-ai-and-usage-guidelines)
