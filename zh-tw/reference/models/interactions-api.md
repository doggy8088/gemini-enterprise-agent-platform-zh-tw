---
title: "互動 API"
original_title: "Interactions API"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api"
lastmod: "2026-12-04T06:08:54+00:00"
---

Interactions API 可讓開發人員使用託管於 Gemini Enterprise Agent Platform 的生成式模型和代理程式，建構生成式 AI 應用程式。如需概念性資訊、支援的模型和工具，以及計費與合規詳細資料，請參閱
[Interactions API 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt)。
如需常見互動工作流程的 SDK 設定操作說明和程式碼範例，請參閱
[Interactions API 開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide.md.txt)。

## 建立互動

post https://aiplatform.googleapis.com/v1/projects/{project}/locations/global/interactions 建立新的互動。
- [請求主體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#CreateInteraction.request_body)
- [回應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#CreateInteraction.response)

### 請求主體

請求主體包含具有下列結構的資料：
model ModelOption（選填）用於產生互動的 `Model` 名稱。

**若未提供 `agent`，則為必填。**

可能的值：

- `gemini-4-neon`

  Google 的模型專為
  高效能程式設計、多步驟推理與多模態理解而打造，
  在代理式工作流程中保持低延遲。
- `gemini-4-neon-cyber-permissive`

  網路安全變體
  `gemini-4-neon`，用於防禦性網路安全工作流程（可透過
  Fairwind Program 允許清單取得）。
- `gemini-4-hydrogen`

  Google 的模型專為
  速度與效率而打造，涵蓋日常程式設計與代理式工作流程、多模態
  分析及工具使用。
- `gemini-4-carbon`

  Google 的前沿模型，擅長
  在涵蓋程式設計、金融、法律、網路安全與科學等領域的複雜真實世界任務中
  進行深度工作。
- `gemini-4-carbon-cyber-permissive`

  網路安全變體
  `gemini-4-carbon`，用於防禦性網路安全工作流程（可透過
  Fairwind Program 允許清單取得）。
- `gemini-4-argon`

  Google 的前沿模型，擅長
  在涵蓋程式設計、金融、法律、網路安全與科學等領域的複雜真實世界任務中
  進行深度工作。
- `gemini-4-argon-cyber-permissive`

  網路安全變體
  `gemini-4-argon`，用於防禦性網路安全工作流程（可透過
  Fairwind Program 允許清單取得）。
- `gemini-3.8-flash`

  我們快速、高效能的
  多模態模型，針對程式設計、推理、多模態理解，
  以及代理式工作流程進行最佳化。
- `gemini-3.7-flash`

  我們快速、高效能的
  多模態模型，針對程式設計、推理與代理式工作流程進行最佳化。
  Interactions API 的預設模型。
- `gemini-3.6-flash`

  快速、高效能的多模態
  模型，針對推理、多模態理解與
  代理式工作流程進行最佳化。
- `gemini-3.5-flash-lite`

  輕量、具高成本效益的
  多模態模型，針對高輸送量與低延遲的代理式工作進行最佳化。
- `gemini-3.1-pro-preview`

  我們功能最強大的多模態模型，
  適用於複雜推理、程式設計與多步驟代理式工作。
- `gemini-3.1-flash-lite`

  具高成本效益、低延遲的
  模型，適用於高頻率請求。
- `gemini-omni-1.2-flash`

  我們正式推出的多模態
  模型，專為影片、圖像與文字工作而設計，並針對最長 15 秒的影片生成
  與編輯、影片延長，以及獨立影片放大
  連同文字回應進行最佳化。
- `gemini-omni-1.1-flash-preview`

  我們更新後的多模態模型，
  專為影片、圖像與文字工作而設計，並針對影片生成
  搭配文字回應進行最佳化。
- `gemini-omni-flash-preview`

  我們的高效能多模態
  模型，專為快速、對話式影片生成、編輯與
  電影級控制而設計。
- `lyria-3-clip-preview`

  我們的低延遲音樂生成
  模型，針對高保真音訊片段與精確節奏控制進行最佳化。
  僅提供於無狀態互動（`store=false`）。
- `lyria-3-pro-preview`

  我們先進的完整歌曲生成
  模型，具備深入的作曲理解，並針對精確的結構
  控制與跨多元音樂風格的複雜轉換進行最佳化。僅提供於
  無狀態互動（`store=false`）。

將完成您的提示詞的模型。\\n\\n如需其他詳細資訊，請參閱 \[模型\](https://ai.google.dev/gemini-api/docs/models)。
agent AgentOption (選用) 用於產生互動的 \`Agent\` 名稱。
**若未提供 \`model\`，則為必填。**

可能的值：

- `antigravity-preview-05-2026`

  我們的通用型自主代理
  專為多步驟推理、程式設計、檔案操作與工具使用而設計。
- `deep-research-preview-04-2026`

  Gemini Deep Research Agent 專為自主、多步驟的網路研究和綜合分析而設計。

要互動的代理程式。
`input` [Content](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:Content) 或陣列（[Content](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:Content)）或陣列（[Step](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:Step)）或字串（必填）互動的輸入（Model 和 Agent 皆通用）。
`system_instruction` 字串（選填）互動的系統指令。
`tools` 陣列（[Tool](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:Tool)）（選填）模型在互動期間可呼叫的工具宣告清單。
`response_format` [ResponseFormat](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:ResponseFormat) 或陣列（[ResponseFormat](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:ResponseFormat)）（選填）強制產生的回應是符合此欄位指定之 JSON 結構定義的 JSON 物件。
`stream` 布林值（選填）僅限輸入。互動是否要以串流方式進行。
`store` 布林值（選填）僅限輸入。是否要儲存請求和回應以供日後擷取。預設為 `true`；若為無狀態互動，請設為 `false`。
`background` 布林值（選填）僅限輸入。是否要在背景執行模型互動。
`generation_config` GenerationConfig（選填）**模型設定** 模型互動的設定參數。
*替代 `agent_config`。僅適用於已設定 `model` 時。*
模型互動的設定參數。

#### 欄位

`temperature` 數字（選填）控制輸出的隨機性。
`top_p` 數字（選填）取樣時要考慮的 token 最大累積機率。
`seed` 整數（選填）解碼時使用的種子，以確保可重現性。
`stop_sequences` 陣列（字串）（選填）將停止輸出互動的字元序列清單。
`thinking_level` ThinkingLevel（選填）模型應產生的思考 token 層級。

可能的值：

- `minimal`
- `low`
- `medium`
- `high`

<br />

`thinking_summaries` ThinkingSummaries（選填）是否要在回應中包含思考摘要。

可能的值：

- `auto`
- `none`

<br />

max_output_tokens integer（選用）回應中包含的 token 數量上限。
speech_config SpeechConfig（選用）語音互動的設定。
語音互動的設定。

#### 欄位

voice string（選用）說話者的聲音。
language string（選用）語音的語言。
speaker string（選用）說話者的名稱，應與提示詞中提供的說話者名稱相符。
image_config ImageConfig（選用）圖片互動的設定。
圖片互動的設定。

#### 欄位

aspect_ratio enum (string)（選用）未提供說明。

可能的值：

- `1:1`
- `2:3`
- `3:2`
- `3:4`
- `4:3`
- `4:5`
- `5:4`
- `9:16`
- `16:9`
- `21:9`
- `1:8`
- `8:1`
- `1:4`
- `4:1`
image_size enum (string)（選用）未提供說明。

可能的值：

- `1K`
- `2K`
- `4K`
- `512`
tool_choice [ToolChoiceConfig](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:ToolChoiceConfig) 或 [ToolChoiceType](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:ToolChoiceType)（選用）工具選擇設定。
agent_config object（選用）**代理程式設定**
代理程式的設定。
*替代 \`generation_config\`。僅在設定 \`agent\` 時適用。*

#### 可能的類型

多型判別器：`type`
DynamicAgentConfig 動態代理程式的設定。
type object（必填） 未提供說明。

一律設為 `"dynamic"`。
previous_interaction_id string（選填）前一次互動的 ID（如有）。
response_modalities ResponseModality（選填）所請求的回應模態（TEXT、IMAGE、AUDIO）。

可能的值：

- `text`
- `image`
- `audio`
- `video`
- `document`

<br />

### 回應

傳回 [Interaction](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:Interaction) 資源，或 [InteractionSseEvent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:InteractionSseEvent) 資源的伺服器傳送事件串流。

### 簡單請求

<iframe src="https:///frame/gemini-enterprise-agent-platform/reference/models/interactions-api_d622e64f3cfa7c15f486c69e339afb5a92189d48b4701df263202bdac978da69.frame" class="framebox inherit-locale " allow="clipboard-write https://" allowfullscreen is-upgraded></iframe>

#### 範例回應

```json
{
  "id": "u-sAauOtHceE6dgPnsup0Qo",
  "status": "completed",
  "created": "2026-05-10T20:34:13Z",
  "updated": "2026-05-10T20:34:13Z",
  "steps": [
    {
      "content": [
        {
          "text": "[0.0:] Let the music lift you high\n[3.8:] Dancing under neon skies\n[7.5:] Feel the rhythm in your soul\n[11.3:] Lose yourself and lose control",
          "type": "text"
        }
      ],
      "type": "model_output"
    },
    {
      "content": [
        {
          "text": "Caption: This is a quintessential example of high-energy, euphoric Progressive House, a subgenre of EDM defined by its massive scale and uplifting melodic content...",
          "type": "text"
        }
      ],
      "type": "model_output"
    },
    {
      "content": [
        {
          "mime_type": "audio/mpeg",
          "data": "",
          "type": "audio"
        }
      ],
      "type": "model_output"
    }
  ],
  "object": "interaction",
  "model": "lyria-3-clip-preview"
}
```

### 圖片輸入

<iframe src="https:///frame/gemini-enterprise-agent-platform/reference/models/interactions-api_3550e4510a1aaeffaecf51c497da357a1a00c14dfe1544d57f30adb787fec451.frame" class="framebox inherit-locale " allow="clipboard-write https://" allowfullscreen is-upgraded></iframe>

#### 範例回應

```json
{
  "id": "v1_ChdPU0F4YWFtNkFwS2kxZThQZ05lbXdROBIXT1NBeGFhbTZBcEtpMWU4UGdOZW13UTg",
  "status": "completed",
  "created": "2026-05-10T20:35:12Z",
  "updated": "2026-05-10T20:35:12Z",
  "steps": [
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "[0.0:] High energy beats\n[3.8:] Matching the vibrant neon street"
        }
      ]
    },
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "Caption: Inspired by the cyberpunk aesthetic of the image, this upbeat EDM track features heavy synthesizer bass and crisp percussion..."
        }
      ]
    },
    {
      "type": "model_output",
      "content": [
        {
          "type": "audio",
          "mime_type": "audio/mpeg",
          "data": ""
        }
      ]
    }
  ],
  "object": "interaction",
  "model": "lyria-3-clip-preview",
  "usage": {
    "input_tokens_by_modality": [
      {
        "modality": "text",
        "tokens": 10
      },
      {
        "modality": "image",
        "tokens": 258
      }
    ],
    "total_cached_tokens": 0,
    "total_input_tokens": 268,
    "total_output_tokens": 45,
    "total_thought_tokens": 0,
    "total_tokens": 313,
    "total_tool_use_tokens": 0
  }
}
```

### 深度研究

<iframe src="https:///frame/gemini-enterprise-agent-platform/reference/models/interactions-api_02333a33abcfac8d52e26624dbe3df109d083158cb985b6175b5e39da544c8d5.frame" class="framebox inherit-locale " allow="clipboard-write https://" allowfullscreen is-upgraded></iframe>

#### 範例回應

```json
{
  "id": "v1_ChdPU0F4YWFtNkFwS2kxZThQZ05lbXdROBIXT1NBeGFhbTZBcEtpMWU4UGdOZW13UTg",
  "agent": "deep-research-preview-04-2026",
  "status": "completed",
  "object": "interaction",
  "created": "2025-11-26T12:22:47Z",
  "updated": "2025-11-26T12:22:47Z",
  "steps": [
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "Here is an investment memo about the luxury retail industry over the last 3 years..."
        }
      ]
    }
  ],
  "usage": {
    "input_tokens_by_modality": [
      {
        "modality": "text",
        "tokens": 20
      }
    ],
    "total_cached_tokens": 0,
    "total_input_tokens": 20,
    "total_output_tokens": 1000,
    "total_thought_tokens": 500,
    "total_tokens": 1520,
    "total_tool_use_tokens": 0
  }
}
```

## 列出已建立的互動

get https://aiplatform.googleapis.com/v1/projects/{project}/locations/global/interactions 擷取互動清單。
- [路徑 / 查詢參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#listInteractions.PATH_PARAMETERS)
- [回應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#listInteractions.response)

### 路徑 / 查詢參數

page_size 整數 (選填) 每頁要傳回的互動數量上限。

*如未指定，預設為 10。允許的最大值為 500。*
page_token 字串 (選填) 從先前的 `ListInteractions` 呼叫收到的頁面 token。

### 回應

傳回包含 [InteractionMetadata](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:InteractionMetadata) 資源清單與 `next_page_token` 的回應。

### 列出互動

```
curl -X GET \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  "https://aiplatform.googleapis.com/v1/projects/$PROJECT_ID/locations/global/interactions?page_size=10&page_token=page-token-67890"
```

### 回應

```
{
  "interaction_metadatas": [
    {
      "id": "interaction-12345"
    }
  ],
  "next_page_token": "page-token-67890"
}
```

## 擷取互動

get https://aiplatform.googleapis.com/v1/projects/{project}/locations/global/interactions/{id} 根據其 `Interaction.id` 擷取單一互動的完整詳細資料。
- [路徑 / 查詢參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#getInteractionById.PATH_PARAMETERS)
- [回應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#getInteractionById.response)

### 路徑 / 查詢參數

id string (必填) 要擷取之互動的唯一識別碼。
stream boolean (選用) 若設為 true，產生的內容將會以增量方式串流。

*預設為：`False`*
last_event_id string (選用) 選用。若設定，會從事件 ID 所標記事件後的下一個區塊繼續互動串流。僅能在 `stream` 為 true 時使用。

### 回應

傳回 [Interaction](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:Interaction) 資源，或 [InteractionSseEvent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:InteractionSseEvent) 資源的伺服器傳送事件串流。

### 取得 Interaction

<iframe src="https:///frame/gemini-enterprise-agent-platform/reference/models/interactions-api_1031fc0ec7d917d376c19c14e2653422f2e567fa23ed1c98738eb915b860039d.frame" class="framebox inherit-locale " allow="clipboard-write https://" allowfullscreen is-upgraded></iframe>

#### 範例回應

```
event: interaction.created
data: {
  "interaction": {
    "id": "v1_ChdPU0F4YWFtNkFwS2kxZThQZ05lbXdROBIXT1NBeGFhbTZBcEtpMWU4UGdOZW13UTg",
    "status": "in_progress",
    "object": "interaction"
  },
  "event_type": "interaction.created"
}

event: interaction.status_update
data: {
  "interaction_id": "v1_ChdPU0F4YWFtNkFwS2kxZThQZ05lbXdROBIXT1NBeGFhbTZBcEtpMWU4UGdOZW13UTg",
  "status": "in_progress",
  "event_type": "interaction.status_update"
}

event: step.start
data: {
  "index": 0,
  "step": {
    "type": "model_output"
  },
  "event_type": "step.start"
}

event: step.delta
data: {
  "index": 0,
  "delta": {
    "text": "Hello! How can I help you today? If you have a question or need research on a specific topic, just let me know!",
    "type": "text"
  },
  "event_type": "step.delta"
}

event: step.stop
data: {
  "index": 0,
  "event_type": "step.stop"
}

event: interaction.completed
data: {
  "interaction": {
    "id": "v1_ChdPU0F4YWFtNkFwS2kxZThQZ05lbXdROBIXT1NBeGFhbTZBcEtpMWU4UGdOZW13UTg",
    "status": "completed",
    "usage": {
      "total_tokens": 790,
      "total_input_tokens": 533,
      "input_tokens_by_modality": [
        {
          "modality": "text",
          "tokens": 533
        }
      ],
      "total_output_tokens": 27,
      "output_tokens_by_modality": [
        {
          "modality": "text",
          "tokens": 27
        }
      ],
      "total_thought_tokens": 230
    },
    "created": "2026-05-10T22:14:16Z",
    "updated": "2026-05-10T22:14:16Z",
    "object": "interaction"
  },
  "event_type": "interaction.completed"
}

event: done
data: [DONE]
```

## 取消互動

post https://aiplatform.googleapis.com/v1/projects/{project}/locations/global/interactions/{id}/cancel 依 ID 取消互動。這僅適用於仍在進行中的背景互動。使用者仍須為已取消互動中部分產生的 tokens 付費。
- [路徑 / 查詢參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#cancelInteractionById.PATH_PARAMETERS)
- [回應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#cancelInteractionById.response)

### 路徑 / 查詢參數

id string (required) 要取消之互動的唯一識別碼。

### 回應

傳回 [Interaction](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:Interaction) 資源。

### 取消互動

<iframe src="https:///frame/gemini-enterprise-agent-platform/reference/models/interactions-api_4fc81bcd761c4228c44463cb993ba7605c51381f2e2ffc141a73432a330bdf7d.frame" class="framebox inherit-locale " allow="clipboard-write https://" allowfullscreen is-upgraded></iframe>

#### 範例回應

```json
{
  "id": "v1_ChdXS0l4YWZXTk9xbk0xZThQczhEcmlROBIXV0tJeGFmV05PcW5NMWU4UHM4RHJpUTg",
  "status": "cancelled",
  "created": "2026-08-17T18:00:00Z",
  "updated": "2026-08-17T18:00:02Z",
  "object": "interaction",
  "model": "gemini-3.8-flash"
}
```

## 刪除互動

delete https://aiplatform.googleapis.com/v1/projects/{project}/locations/global/interactions/{id} 刪除互動。
- [路徑參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#deleteInteraction.PATH_PARAMETERS)
- [回應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#deleteInteraction.response)

### 路徑參數

id string (required) 要刪除的互動的唯一識別碼。

### 回應

成功時會傳回空回應。

### 刪除 Interaction

```bash
curl -X DELETE \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  "https://aiplatform.googleapis.com/v1/projects/$PROJECT_ID/locations/global/interactions/v1_ChdPU0F4YWFtNkFwS2kxZThQZ05lbXdROBIXT1NBeGFhbTZBcEtpMWU4UGdOZW13UTg"
```

## 資源

### InteractionMetadata

互動的中繼資料。注意：目前僅支援 id 欄位；其他欄位尚未支援。

#### 欄位

id string (optional) 互動的唯一識別碼。

### 互動

Interaction 資源。

#### 欄位

model ModelOption（選用）用於產生互動的 `Model` 名稱。

可能的值：

- `gemini-4-neon`

  Google 的模型專為
  高效能程式設計、多步驟推理與多模態理解而打造，
  在代理式工作流程中保持低延遲。
- `gemini-4-neon-cyber-permissive`

  網路安全變體
  `gemini-4-neon`，用於防禦性網路安全工作流程（可透過
  Fairwind Program 允許清單取得）。
- `gemini-4-hydrogen`

  Google 的模型專為
  速度與效率而打造，涵蓋日常程式設計與代理式工作流程、多模態
  分析及工具使用。
- `gemini-4-carbon`

  Google 的前沿模型，擅長
  在涵蓋程式設計、金融、法律、網路安全與科學等領域的複雜真實世界任務中
  進行深度工作。
- `gemini-4-carbon-cyber-permissive`

  網路安全變體
  `gemini-4-carbon`，用於防禦性網路安全工作流程（可透過
  Fairwind Program 允許清單取得）。
- `gemini-4-argon`

  Google 的前沿模型，擅長
  在涵蓋程式設計、金融、法律、網路安全與科學等領域的複雜真實世界任務中
  進行深度工作。
- `gemini-4-argon-cyber-permissive`

  網路安全變體
  `gemini-4-argon`，用於防禦性網路安全工作流程（可透過
  Fairwind Program 允許清單取得）。
- `gemini-3.8-flash`

  我們快速、高效能的
  多模態模型，針對程式設計、推理、多模態理解，
  以及代理式工作流程進行最佳化。
- `gemini-3.7-flash`

  我們快速、高效能的
  多模態模型，針對程式設計、推理與代理式工作流程進行最佳化。
  Interactions API 的預設模型。
- `gemini-3.6-flash`

  快速、高效能的多模態
  模型，針對推理、多模態理解與
  代理式工作流程進行最佳化。
- `gemini-3.5-flash-lite`

  輕量、具高成本效益的
  多模態模型，針對高輸送量與低延遲的代理式工作進行最佳化。
- `gemini-3.1-pro-preview`

  我們功能最強大的多模態模型，
  適用於複雜推理、程式設計與多步驟代理式工作。
- `gemini-3.1-flash-lite`

  具高成本效益、低延遲的
  模型，適用於高頻率請求。
- `gemini-omni-1.2-flash`

  我們正式推出的多模態
  模型，專為影片、圖像與文字工作而設計，並針對最長 15 秒的影片生成
  與編輯、影片延長，以及獨立影片放大
  連同文字回應進行最佳化。
- `gemini-omni-1.1-flash-preview`

  我們更新後的多模態模型，
  專為影片、圖像與文字工作而設計，並針對影片生成
  搭配文字回應進行最佳化。
- `gemini-omni-flash-preview`

  我們的高效能多模態
  模型，專為快速、對話式影片生成、編輯與
  電影級控制而設計。
- `lyria-3-clip-preview`

  我們的低延遲音樂生成
  模型，針對高保真音訊片段與精確節奏控制進行最佳化。
  僅提供於無狀態互動（`store=false`）。
- `lyria-3-pro-preview`

  我們先進的完整歌曲生成
  模型，具備深入的作曲理解，並針對精確的結構
  控制與跨多元音樂風格的複雜轉換進行最佳化。僅提供於
  無狀態互動（`store=false`）。

將完成提示詞的模型。\\n\\n如需更多詳細資訊，請參閱 \[模型\](https://ai.google.dev/gemini-api/docs/models)。
agent AgentOption（選填）用於產生互動的 `Agent` 名稱。

可能的值：

- `antigravity-preview-05-2026`

  我們的通用型自主代理
  專為多步驟推理、程式設計、檔案操作與工具使用而設計。
- `deep-research-preview-04-2026`

  Gemini Deep Research Agent 專為自主、多步驟的網路研究和綜合分析而設計。

要與之互動的代理程式。
id string (optional) 必填。僅限輸出。互動完成項的唯一識別碼。
errors array (Error) (optional) 僅限輸出。記錄於互動的診斷故障 / 平台錯誤。
來自互動的錯誤訊息。

#### 欄位

code string (選填) 用來識別錯誤類型的 URI。
message string (選填) 人類可讀的錯誤訊息。
status enum (string) (選填) 必填。僅供輸出。互動的狀態。

可能的值：

- `in_progress`
- `requires_action`
- `completed`
- `failed`
- `cancelled`
- `incomplete`
created string (選用) 必要。僅供輸出。以 ISO 8601 格式表示的回應建立時間
(YYYY-MM-DDThh:mm:ssZ)。
updated string (選用) 必要。僅供輸出。以 ISO 8601 格式表示的回應上次更新時間
(YYYY-MM-DDThh:mm:ssZ)。
system_instruction string (選用) 互動的系統指令。
tools array ([Tool](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:Tool)) (選用) 模型在互動期間可呼叫的工具宣告清單。
usage Usage (選用) 僅供輸出。互動請求的 token 使用量統計資料。
互動請求的 token 使用量統計資料。

#### 欄位

total_input_tokens integer (選用) 提示詞中的 token 數量（上下文）。
input_tokens_by_modality ModalityTokens (選用) 依模態細分的輸入 token 使用量。
單一回應模態的 token 數量。

#### 欄位

modality ResponseModality (選用) 與 token 數量相關聯的模態。

可能的值：

- `text`
- `image`
- `audio`
- `video`
- `document`

<br />

tokens integer (選用) 該模態的 token 數量。
total_cached_tokens integer (選用) 提示詞快取部分（快取內容）中的 token 數量。
cached_tokens_by_modality ModalityTokens (選用) 依模態細分的快取 token 使用量。
單一回應模態的 token 數量。

#### 欄位

modality ResponseModality (選用) 與 token 數量相關聯的模態。

可能的值：

- `text`
- `image`
- `audio`
- `video`
- `document`

<br />

tokens integer (選用) 該模態的 token 數量。
total_output_tokens integer (選用) 所有生成回應的 token 總數。
output_tokens_by_modality ModalityTokens (選用) 依模態細分的輸出 token 使用量。
單一回應模態的 token 數量。

#### 欄位

modality ResponseModality (選用) 與 token 數量相關聯的模態。

可能的值：

- `text`
- `image`
- `audio`
- `video`
- `document`

<br />

tokens integer (選用) 該模態的 token 數量。
total_tool_use_tokens integer (選用) 工具使用提示詞中的 token 數量。
tool_use_tokens_by_modality ModalityTokens (選用) 依模態細分的工具使用 token 使用量。
單一回應模態的 token 數量。

#### 欄位

modality ResponseModality (選用) 與 token 數量相關聯的模態。

可能的值：

- `text`
- `image`
- `audio`
- `video`
- `document`

<br />

tokens integer（選用）模態的 token 數量。
total_thought_tokens integer（選用）思考模型的思考內容 token 數量。
total_tokens integer（選用）互動請求的 token 總數（提示詞 + 回應 + 其他
內部 token）。
grounding_tool_count GroundingToolCount（選用）接地工具計數。
接地工具計數的數量。

#### 欄位

type enum (string)（選用）與計數相關聯的接地工具類型。

可能的值：

- `google_search`
- `google_maps`
- `retrieval`
count integer（選用）接地工具計數的數量。
response_modalities ResponseModality（選用）回應所要求的模態（TEXT、IMAGE、AUDIO）。

可能的值：

- `text`
- `image`
- `audio`
- `video`
- `document`

<br />

previous_interaction_id string（選用）先前的互動 ID（若有）。
steps array ([Step](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:Step))（選用）僅供輸出。組成互動的步驟。
互動中的一個步驟。

#### 可能的類型

多型判別器：`type`
UserInputStep 使用者提供的輸入。
type object（必填）未提供說明。

一律設為 `"user_input"`。
content array ([Content](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:Content))（選用）未提供說明。
ModelOutputStep 模型產生的輸出。
type object（必填）未提供說明。

一律設為 `"model_output"`。
content array ([Content](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:Content)) (選用) 未提供說明。
ThoughtStep 一個思考步驟。
type object (必填) 未提供說明。

一律設為 `"thought"`。
signature string (選用) 用於後端驗證的簽章雜湊。
summary ThoughtSummaryContent (選用) 思考的摘要。
<br />

#### 可能的類型

多型判別器：`type`
TextContent 文字內容區塊。
type object (必填) 未提供說明。

一律設為 `"text"`。
text string (必填) 必填。文字內容。
annotations Annotation (選用) 模型生成內容的引用資訊。
模型生成內容的引用資訊。

#### 可能的類型

多型判別器：`type`
UrlCitation 一個 URL 引用註解。
type object (必填) 未提供說明。

一律設為 `"url_citation"`。
url string (選用) URL。
title string (選用) URL 的標題。
start_index integer (選用) 回應中歸因於此來源的區段起點。

Index 表示區段的開頭，以位元組為單位。
end_index integer (optional) 歸屬區段的結尾（不含）。
FileCitation 檔案引用標註。
type object (required) 未提供說明。

一律設為 `"file_citation"`。
document_uri string (optional) 檔案的 URI。
file_name string (optional) 檔案的名稱。
source string (optional) 文字某部分所歸屬的來源。
custom_metadata object (optional) 使用者提供關於所擷取上下文的中繼資料。
page_number integer (optional) 所引用文件的頁碼（如適用）。
media_id string (optional) 若是圖片引用，則為 Media ID（如適用）。
start_index integer (optional) 回應中歸屬於此來源的區段開頭。

Index 表示區段的開頭，以位元組為單位。
end_index integer (optional) 歸屬區段的結尾（不含）。
PlaceCitation 地點引用標註。
type object (required) 未提供說明。

一律設為 `"place_citation"`。
place_id string (optional) 地點的 ID，格式為 \`places/{place_id}\`。
name string (optional) 地點的標題。
url string (optional) 地點的 URI 參照。
review_snippets ReviewSnippet (optional) 用來產生關於
Google Maps 中指定地點功能的答案的評論摘要。
封裝一段使用者評論摘要，該摘要會回答有關
Google Maps 中特定地點功能的問題。

#### 欄位

title string (optional) 評論的標題。
url string (optional) 對應到 Google Maps 上使用者評論的連結。
review_id string (optional) 評論摘要的 ID。
start_index integer (optional) 回應中歸屬於此來源的區段開頭。

Index 表示區段的開頭，以位元組為單位。
end_index integer (optional) 歸屬區段的結尾（不含）。
ImageContent 圖片內容區塊。
type object (required) 未提供說明。

一律設為 `"image"`。
data string (選填) 圖片內容。
uri string (選填) 圖片的 URI。
mime_type enum (string) (選填) 圖片的 MIME 類型。

可能的值：

- `image/png`
- `image/jpeg`
- `image/webp`
- `image/heic`
- `image/heif`
- `image/gif`
- `image/bmp`
- `image/tiff`
resolution MediaResolution (選填) 媒體的解析度。

可能的值：

- `low`
- `medium`
- `high`
- `ultra_high`

<br />

FunctionCallStep 函式工具呼叫步驟。
type object (必填) 未提供說明。

一律設為 `"function_call"`。
name string (必填) 必填。要呼叫的工具名稱。
arguments object (必填) 必填。要傳遞給函式的引數。
id string (必填) 必填。此特定工具呼叫的唯一 ID。
signature string (選填) 用於後端驗證的簽章雜湊。
CodeExecutionCallStep 程式碼執行呼叫步驟。
type object (必填) 未提供說明。

一律設為 `"code_execution_call"`。
arguments CodeExecutionCallStepArguments (必填) 必填。要傳遞給程式碼執行的引數。
要傳遞給程式碼執行的引數。

#### 欄位

language enum (string) (optional) `code` 的程式語言。

可能的值：

- `python`
code string (optional) 要執行的程式碼。
id string (required) 必填。此特定工具呼叫的唯一 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
UrlContextCallStep URL 上下文呼叫步驟。
type object (required) 未提供說明。

一律設為 `"url_context_call"`。
arguments UrlContextCallStepArguments (required) 必填。要傳遞至 URL 上下文的引數。
要傳遞至 URL 上下文的引數。

#### 欄位

urls array (string) (optional) 要擷取的 URL。
id string (required) 必填。此特定工具呼叫的唯一 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
McpServerToolCallStep MCPServer 工具呼叫步驟。
type object (required) 未提供說明。

一律設為 `"mcp_server_tool_call"`。
name string (required) 必填。所呼叫工具的名稱。
server_name string (required) 必填。所使用 MCP 伺服器的名稱。
arguments object (required) 必填。函式的引數 JSON 物件。
id string (required) 必填。此特定工具呼叫的唯一 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
GoogleSearchCallStep Google 搜尋呼叫步驟。
type object (required) 未提供說明。

一律設為 `"google_search_call"`。
arguments GoogleSearchCallStepArguments (required) 必填。要傳遞至 Google 搜尋的引數。
要傳遞至 Google 搜尋的引數。

#### 欄位

queries array (string) (optional) 用於後續網路搜尋的網路搜尋查詢。
search_type enum (string) (optional) 已啟用的搜尋接地類型。

可能的值：

- `web_search`
- `image_search`
- `enterprise_web_search`
id string (required) 必填。此特定工具呼叫的唯一 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
FileSearchCallStep File Search 呼叫步驟。
type object (required) 未提供說明。

一律設為 `"file_search_call"`。
id string (required) 必填。此特定工具呼叫的唯一 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
GoogleMapsCallStep Google Maps 呼叫步驟。
type object (required) 未提供說明。

一律設為 `"google_maps_call"`。
arguments GoogleMapsCallStepArguments (optional) 要傳遞至 Google Maps 工具的引數。
要傳遞至 Google Maps 工具的引數。

#### 欄位

queries array (string) (optional) 要執行的查詢。
id string (required) 必填。此特定工具呼叫的唯一 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
FunctionResultStep 函式工具呼叫的結果。
type object (required) 未提供說明。

一律設為 `"function_result"`。
name string (optional) 所呼叫工具的名稱。
is_error boolean (optional) 工具呼叫是否導致錯誤。
call_id string (required) 必填。用來與函式呼叫區塊中的 ID 相符的 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
result array ([FunctionResultSubcontent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:FunctionResultSubcontent)) or string (required) 工具呼叫的結果。
CodeExecutionResultStep 程式碼執行結果步驟。
type object (required) 未提供說明。

一律設為 `"code_execution_result"`。
result string (required) 必填。程式碼執行的輸出。
is_error boolean (optional) 程式碼執行是否發生錯誤。
call_id string (required) 必填。用來與函式呼叫區塊中的 ID 比對的 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
UrlContextResultStep URL 上下文結果步驟。
type object (required) 未提供說明。

一律設為 `"url_context_result"`。
result UrlContextResultItem (required) 必填。URL 上下文的結果。
URL 上下文的結果。

#### 欄位

url string (optional) 擷取的 URL。
status enum (string) (optional) URL 擷取的狀態。

可能的值：

- `success`
- `error`
- `paywall`
- `unsafe`
is_error boolean (optional) URL 上下文是否發生錯誤。
call_id string (required) 必填。用來與函式呼叫區塊中的 ID 比對的 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
GoogleSearchResultStep Google 搜尋結果步驟。
type object (required) 未提供說明。

一律設為 `"google_search_result"`。
result GoogleSearchResultItem (required) 必填。Google 搜尋的結果。
Google 搜尋的結果。

#### 欄位

search_suggestions string (optional) 可內嵌於網頁或應用程式 webview 的網頁內容片段。
is_error boolean (optional) Google 搜尋是否發生錯誤。
call_id string (required) 必填。用來與函式呼叫區塊中的 ID 比對的 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
McpServerToolResultStep MCPServer 工具結果步驟。
type object (required) 未提供說明。

一律設為 `"mcp_server_tool_result"`。
name string (選填) 此特定工具呼叫所呼叫的工具名稱。
server_name string (選填) 所使用的 MCP 伺服器名稱。
call_id string (必填) 必填。用來與函式呼叫區塊中的 ID 比對的 ID。
signature string (選填) 用於後端驗證的簽章雜湊。
result array ([FunctionResultSubcontent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:FunctionResultSubcontent)) or string (必填) MCP 伺服器呼叫的輸出。可以是簡單文字或豐富內容。
FileSearchResultStep File Search 結果步驟。
type object (必填) 未提供說明。

一律設為 `"file_search_result"`。
call_id string (必填) 必填。用來與函式呼叫區塊中的 ID 比對的 ID。
signature string (選填) 用於後端驗證的簽章雜湊。
GoogleMapsResultStep Google Maps 結果步驟。
type object (必填) 未提供說明。

一律設為 `"google_maps_result"`。
result GoogleMapsResultItem (必填) 未提供說明。
Google Maps 的結果。

#### 欄位

places GoogleMapsResultPlaces (選填) 未提供說明。
<br />

#### 欄位

place_id string (選填) 未提供說明。
name string (選填) 未提供說明。
url string (選填) 未提供說明。
review_snippets ReviewSnippet (選填) 未提供說明。
封裝一段使用者評論的摘錄，該評論回答了關於
Google Maps 中特定地點功能的問題。

#### 欄位

title string (選填) 評論的標題。
url string (選填) 對應 Google Maps 上使用者評論的連結。
review_id string (選填) 評論摘錄的 ID。
widget_context_token string (選填) 未提供說明。
call_id string (必填) 必填。用來與函式呼叫區塊中的 ID 比對的 ID。
signature string (選填) 用於後端驗證的簽章雜湊。
input [Content](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:Content) or array ([Content](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:Content)) or array ([Step](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:Step)) or string (選填) 互動的輸入。
response_format [ResponseFormat](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:ResponseFormat) or array ([ResponseFormat](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:ResponseFormat)) (選填) 強制要求產生的回應為符合此欄位所指定 JSON schema 的 JSON 物件。
agent_config object (選填) 代理程式互動的設定參數。

#### 可能的類型

多型判別器：`type`
DynamicAgentConfig 動態代理程式的設定。
type object（必填） 未提供說明。

一律設為 `"dynamic"`。

### 範例

### 範例

```bash
{
  "created": "2025-12-04T15:01:45Z",
  "id": "v1_ChdXS0l4YWZXTk9xbk0xZThQczhEcmlROBIXV0tJeGFmV05PcW5NMWU4UHM4RHJpUTg",
  "agent": "deep-research-preview-04-2026",
  "object": "interaction",
  "steps": [
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "Hello! I'm doing well, functioning as expected. Thank you for asking! How are you doing today?"
        }
      ]
    }
  ],
  "status": "completed",
  "updated": "2025-12-04T15:01:45Z",
  "usage": {
    "input_tokens_by_modality": [
      {
        "modality": "text",
        "tokens": 7
      }
    ],
    "total_cached_tokens": 0,
    "total_input_tokens": 7,
    "total_output_tokens": 23,
    "total_thought_tokens": 49,
    "total_tokens": 79,
    "total_tool_use_tokens": 0
  }
}
```

## 資料模型

### Content

回應的內容。

### 可能的類型

多型判別器：`type`
TextContent 文字內容區塊。
type object (必填) 未提供說明。

一律設為 `"text"`。
text string (必填) 必填。文字內容。
annotations Annotation (選用) 模型生成內容的引用資訊。
模型生成內容的引用資訊。

#### 可能的類型

多型判別器：`type`
UrlCitation 一個 URL 引用註解。
type object (必填) 未提供說明。

一律設為 `"url_citation"`。
url string (選用) URL。
title string (選用) URL 的標題。
start_index integer (選用) 回應中歸因於此來源的區段起點。

Index 表示區段的開頭，以位元組為單位。
end_index integer (optional) 歸屬區段的結尾（不含）。
FileCitation 檔案引用標註。
type object (required) 未提供說明。

一律設為 `"file_citation"`。
document_uri string (optional) 檔案的 URI。
file_name string (optional) 檔案的名稱。
source string (optional) 文字某部分所歸屬的來源。
custom_metadata object (optional) 使用者提供關於所擷取上下文的中繼資料。
page_number integer (optional) 所引用文件的頁碼（如適用）。
media_id string (optional) 若是圖片引用，則為 Media ID（如適用）。
start_index integer (optional) 回應中歸屬於此來源的區段開頭。

Index 表示區段的開頭，以位元組為單位。
end_index integer (optional) 歸屬區段的結尾（不含）。
PlaceCitation 地點引用標註。
type object (required) 未提供說明。

一律設為 `"place_citation"`。
place_id string (optional) 地點的 ID，格式為 \`places/{place_id}\`。
name string (optional) 地點的標題。
url string (optional) 地點的 URI 參照。
review_snippets ReviewSnippet (optional) 用來產生關於
Google Maps 中指定地點功能的答案的評論摘要。
封裝一段使用者評論摘要，該摘要會回答有關
Google Maps 中特定地點功能的問題。

#### 欄位

title string (optional) 評論的標題。
url string (optional) 對應到 Google Maps 上使用者評論的連結。
review_id string (optional) 評論摘要的 ID。
start_index integer (optional) 回應中歸屬於此來源的區段開頭。

Index 表示區段的開頭，以位元組為單位。
end_index integer (optional) 歸屬區段的結尾（不含）。
ImageContent 圖片內容區塊。
type object (required) 未提供說明。

一律設為 `"image"`。
data string (選填) 圖片內容。
uri string (選填) 圖片的 URI。
mime_type enum (string) (選填) 圖片的 MIME 類型。

可能的值：

- `image/png`
- `image/jpeg`
- `image/webp`
- `image/heic`
- `image/heif`
- `image/gif`
- `image/bmp`
- `image/tiff`
resolution MediaResolution (選填) 媒體的解析度。

可能的值：

- `low`
- `medium`
- `high`
- `ultra_high`

<br />

AudioContent 音訊內容區塊。
type object (required) 未提供說明。

一律設為 `"audio"`。
data string (optional) 音訊內容。
uri string (optional) 音訊的 URI。
mime_type enum (string) (optional) 音訊的 MIME 類型。

可能的值：

- `audio/wav`
- `audio/mp3`
- `audio/aiff`
- `audio/aac`
- `audio/ogg`
- `audio/flac`
- `audio/mpeg`
- `audio/m4a`
- `audio/l16`
- `audio/opus`
- `audio/alaw`
- `audio/mulaw`
channels integer (optional) 音訊聲道數。
sample_rate integer (optional) 音訊的取樣率。
DocumentContent 文件內容區塊。
type object (required) 未提供說明。

一律設為 `"document"`。
data string (optional) 文件內容。
uri string (optional) 文件的 URI。
mime_type enum (string) (optional) 文件的 MIME 類型。

可能的值：

- `application/pdf`
VideoContent 影片內容區塊。
type object (required) 未提供說明。

一律設為 `"video"`。
data string (選用) 影片內容。
uri string (選用) 影片的 URI。
mime_type enum (string) (選用) 影片的 MIME 類型。

可能的值：

- `video/mp4`
- `video/mpeg`
- `video/mpg`
- `video/mov`
- `video/avi`
- `video/x-flv`
- `video/webm`
- `video/wmv`
- `video/3gpp`
resolution MediaResolution (選用) 媒體的解析度。

可能的值：

- `low`
- `medium`
- `high`
- `ultra_high`

<br />

### 範例

### 文字

```json
{
  "type": "text",
  "text": "Hello, how are you?"
}
```

### 圖片

```json
{
  "type": "image",
  "data": "BASE64_ENCODED_IMAGE",
  "mime_type": "image/png"
}
```

### 音訊

```json
{
  "type": "audio",
  "data": "BASE64_ENCODED_AUDIO",
  "mime_type": "audio/wav"
}
```

### 文件

```json
{
  "type": "document",
  "data": "BASE64_ENCODED_DOCUMENT",
  "mime_type": "application/pdf"
}
```

### Video

```json
{
  "type": "video",
  "uri": "https://www.youtube.com/watch?v=9hE5-98ZeCg"
}
```

### Step

互動中的一個步驟。

### 可能的類型

多型判別器：`type`
UserInputStep 使用者提供的輸入。
type object（必填）未提供說明。

一律設為 `"user_input"`。
content array ([Content](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:Content))（選用）未提供說明。
ModelOutputStep 模型產生的輸出。
type object（必填）未提供說明。

一律設為 `"model_output"`。
content array ([Content](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:Content)) (選用) 未提供說明。
ThoughtStep 一個思考步驟。
type object (必填) 未提供說明。

一律設為 `"thought"`。
signature string (選用) 用於後端驗證的簽章雜湊。
summary ThoughtSummaryContent (選用) 思考的摘要。
<br />

#### 可能的類型

多型判別器：`type`
TextContent 文字內容區塊。
type object (必填) 未提供說明。

一律設為 `"text"`。
text string (必填) 必填。文字內容。
annotations Annotation (選用) 模型生成內容的引用資訊。
模型生成內容的引用資訊。

#### 可能的類型

多型判別器：`type`
UrlCitation 一個 URL 引用註解。
type object (必填) 未提供說明。

一律設為 `"url_citation"`。
url string (選用) URL。
title string (選用) URL 的標題。
start_index integer (選用) 回應中歸因於此來源的區段起點。

Index 表示區段的開頭，以位元組為單位。
end_index integer (optional) 歸屬區段的結尾（不含）。
FileCitation 檔案引用標註。
type object (required) 未提供說明。

一律設為 `"file_citation"`。
document_uri string (optional) 檔案的 URI。
file_name string (optional) 檔案的名稱。
source string (optional) 文字某部分所歸屬的來源。
custom_metadata object (optional) 使用者提供關於所擷取上下文的中繼資料。
page_number integer (optional) 所引用文件的頁碼（如適用）。
media_id string (optional) 若是圖片引用，則為 Media ID（如適用）。
start_index integer (optional) 回應中歸屬於此來源的區段開頭。

Index 表示區段的開頭，以位元組為單位。
end_index integer (optional) 歸屬區段的結尾（不含）。
PlaceCitation 地點引用標註。
type object (required) 未提供說明。

一律設為 `"place_citation"`。
place_id string (optional) 地點的 ID，格式為 \`places/{place_id}\`。
name string (optional) 地點的標題。
url string (optional) 地點的 URI 參照。
review_snippets ReviewSnippet (optional) 用來產生關於
Google Maps 中指定地點功能的答案的評論摘要。
封裝一段使用者評論摘要，該摘要會回答有關
Google Maps 中特定地點功能的問題。

#### 欄位

title string (optional) 評論的標題。
url string (optional) 對應到 Google Maps 上使用者評論的連結。
review_id string (optional) 評論摘要的 ID。
start_index integer (optional) 回應中歸屬於此來源的區段開頭。

Index 表示區段的開頭，以位元組為單位。
end_index integer (optional) 歸屬區段的結尾（不含）。
ImageContent 圖片內容區塊。
type object (required) 未提供說明。

一律設為 `"image"`。
data string (選填) 圖片內容。
uri string (選填) 圖片的 URI。
mime_type enum (string) (選填) 圖片的 MIME 類型。

可能的值：

- `image/png`
- `image/jpeg`
- `image/webp`
- `image/heic`
- `image/heif`
- `image/gif`
- `image/bmp`
- `image/tiff`
resolution MediaResolution (選填) 媒體的解析度。

可能的值：

- `low`
- `medium`
- `high`
- `ultra_high`

<br />

FunctionCallStep 函式工具呼叫步驟。
type object (必填) 未提供說明。

一律設為 `"function_call"`。
name string (必填) 必填。要呼叫的工具名稱。
arguments object (必填) 必填。要傳遞給函式的引數。
id string (必填) 必填。此特定工具呼叫的唯一 ID。
signature string (選填) 用於後端驗證的簽章雜湊。
CodeExecutionCallStep 程式碼執行呼叫步驟。
type object (必填) 未提供說明。

一律設為 `"code_execution_call"`。
arguments CodeExecutionCallStepArguments (必填) 必填。要傳遞給程式碼執行的引數。
要傳遞給程式碼執行的引數。

#### 欄位

language enum (string) (optional) `code` 的程式語言。

可能的值：

- `python`
code string (optional) 要執行的程式碼。
id string (required) 必填。此特定工具呼叫的唯一 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
UrlContextCallStep URL 上下文呼叫步驟。
type object (required) 未提供說明。

一律設為 `"url_context_call"`。
arguments UrlContextCallStepArguments (required) 必填。要傳遞至 URL 上下文的引數。
要傳遞至 URL 上下文的引數。

#### 欄位

urls array (string) (optional) 要擷取的 URL。
id string (required) 必填。此特定工具呼叫的唯一 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
McpServerToolCallStep MCPServer 工具呼叫步驟。
type object (required) 未提供說明。

一律設為 `"mcp_server_tool_call"`。
name string (required) 必填。所呼叫工具的名稱。
server_name string (required) 必填。所使用 MCP 伺服器的名稱。
arguments object (required) 必填。函式的引數 JSON 物件。
id string (required) 必填。此特定工具呼叫的唯一 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
GoogleSearchCallStep Google 搜尋呼叫步驟。
type object (required) 未提供說明。

一律設為 `"google_search_call"`。
arguments GoogleSearchCallStepArguments (required) 必填。要傳遞至 Google 搜尋的引數。
要傳遞至 Google 搜尋的引數。

#### 欄位

queries array (string) (optional) 用於後續網路搜尋的網路搜尋查詢。
search_type enum (string) (optional) 已啟用的搜尋接地類型。

可能的值：

- `web_search`
- `image_search`
- `enterprise_web_search`
id string (required) 必填。此特定工具呼叫的唯一 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
FileSearchCallStep File Search 呼叫步驟。
type object (required) 未提供說明。

一律設為 `"file_search_call"`。
id string (required) 必填。此特定工具呼叫的唯一 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
GoogleMapsCallStep Google Maps 呼叫步驟。
type object (required) 未提供說明。

一律設為 `"google_maps_call"`。
arguments GoogleMapsCallStepArguments (optional) 要傳遞至 Google Maps 工具的引數。
要傳遞至 Google Maps 工具的引數。

#### 欄位

queries array (string) (optional) 要執行的查詢。
id string (required) 必填。此特定工具呼叫的唯一 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
FunctionResultStep 函式工具呼叫的結果。
type object (required) 未提供說明。

一律設為 `"function_result"`。
name string (optional) 所呼叫工具的名稱。
is_error boolean (optional) 工具呼叫是否導致錯誤。
call_id string (required) 必填。用來與函式呼叫區塊中的 ID 相符的 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
result array ([FunctionResultSubcontent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:FunctionResultSubcontent)) or string (required) 工具呼叫的結果。
CodeExecutionResultStep 程式碼執行結果步驟。
type object (required) 未提供說明。

一律設為 `"code_execution_result"`。
result string (required) 必填。程式碼執行的輸出。
is_error boolean (optional) 程式碼執行是否發生錯誤。
call_id string (required) 必填。用來與函式呼叫區塊中的 ID 比對的 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
UrlContextResultStep URL 上下文結果步驟。
type object (required) 未提供說明。

一律設為 `"url_context_result"`。
result UrlContextResultItem (required) 必填。URL 上下文的結果。
URL 上下文的結果。

#### 欄位

url string (optional) 擷取的 URL。
status enum (string) (optional) URL 擷取的狀態。

可能的值：

- `success`
- `error`
- `paywall`
- `unsafe`
is_error boolean (optional) URL 上下文是否發生錯誤。
call_id string (required) 必填。用來與函式呼叫區塊中的 ID 比對的 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
GoogleSearchResultStep Google 搜尋結果步驟。
type object (required) 未提供說明。

一律設為 `"google_search_result"`。
result GoogleSearchResultItem (required) 必填。Google 搜尋的結果。
Google 搜尋的結果。

#### 欄位

search_suggestions string (optional) 可內嵌於網頁或應用程式 webview 的網頁內容片段。
is_error boolean (optional) Google 搜尋是否發生錯誤。
call_id string (required) 必填。用來與函式呼叫區塊中的 ID 比對的 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
McpServerToolResultStep MCPServer 工具結果步驟。
type object (required) 未提供說明。

一律設為 `"mcp_server_tool_result"`。
name string (選填) 此特定工具呼叫所呼叫的工具名稱。
server_name string (選填) 所使用的 MCP 伺服器名稱。
call_id string (必填) 必填。用來與函式呼叫區塊中的 ID 比對的 ID。
signature string (選填) 用於後端驗證的簽章雜湊。
result array ([FunctionResultSubcontent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:FunctionResultSubcontent)) or string (必填) MCP 伺服器呼叫的輸出。可以是簡單文字或豐富內容。
FileSearchResultStep File Search 結果步驟。
type object (必填) 未提供說明。

一律設為 `"file_search_result"`。
call_id string (必填) 必填。用來與函式呼叫區塊中的 ID 比對的 ID。
signature string (選填) 用於後端驗證的簽章雜湊。
GoogleMapsResultStep Google Maps 結果步驟。
type object (必填) 未提供說明。

一律設為 `"google_maps_result"`。
result GoogleMapsResultItem (必填) 未提供說明。
Google Maps 的結果。

#### 欄位

places GoogleMapsResultPlaces (選填) 未提供說明。
<br />

#### 欄位

place_id string (選填) 未提供說明。
name string (選填) 未提供說明。
url string (選填) 未提供說明。
review_snippets ReviewSnippet (選填) 未提供說明。
封裝一段使用者評論的摘錄，該評論回答了關於
Google Maps 中特定地點功能的問題。

#### 欄位

title string (選填) 評論的標題。
url string (選填) 對應 Google Maps 上使用者評論的連結。
review_id string (選填) 評論摘要的 ID。
widget_context_token string (選填) 未提供說明。
call_id string (必填) 必填。用來與函式呼叫區塊中的 ID 比對的 ID。
signature string (選填) 用於後端驗證的簽章雜湊。

### 範例

### UserInputStep

```json
{
  "type": "user_input",
  "content": [
    {
      "type": "text",
      "text": "What is the capital of France?"
    }
  ]
}
```

### ModelOutputStep

```json
{
  "type": "model_output",
  "content": [
    {
      "type": "text",
      "text": "The capital of France is Paris."
    }
  ]
}
```

### ThoughtStep

```json
{
  "type": "thought",
  "signature": "thought_sig_abcd1234",
  "summary": [
    {
      "type": "text",
      "text": "The model is searching Google for the capital of France."
    }
  ]
}
```

### FunctionCallStep

```json
{
  "name": "get_weather",
  "type": "function_call",
  "arguments": {
    "location": "Boston, MA"
  },
  "id": "call_98231"
}
```

### CodeExecutionCallStep

```json
{
  "type": "code_execution_call",
  "arguments": {
    "code": "print(sum(range(1, 11)))"
  },
  "id": "code_call_71021"
}
```

### UrlContextCallStep

```json
{
  "type": "url_context_call",
  "arguments": {
    "urls": [
      "https://www.example.com"
    ]
  },
  "id": "url_call_10219"
}
```

### McpServerToolCallStep

```json
{
  "name": "calculate_tax",
  "type": "mcp_server_tool_call",
  "arguments": {
    "income": 120000,
    "state": "CA"
  },
  "id": "mcp_call_29012",
  "server_name": "financial_mcp_server"
}
```

### GoogleSearchCallStep

```json
{
  "type": "google_search_call",
  "arguments": {
    "queries": [
      "Who won the men's 100m in Paris 2024?"
    ]
  },
  "id": "search_call_19201"
}
```

### FileSearchCallStep

```json
{
  "type": "file_search_call",
  "id": "file_call_88192"
}
```

### GoogleMapsCallStep

```json
{
  "type": "google_maps_call",
  "arguments": {
    "queries": [
      "coffee shops near Golden Gate Park"
    ]
  },
  "id": "maps_call_39201"
}
```

### FunctionResultStep

```json
{
  "name": "get_weather",
  "type": "function_result",
  "call_id": "call_98231",
  "result": [
    {
      "type": "text",
      "text": "{\"weather\":\"sunny\"}"
    }
  ]
}
```

### CodeExecutionResultStep

```json
{
  "type": "code_execution_result",
  "call_id": "code_call_71021",
  "result": "55\n"
}
```

### UrlContextResultStep

```json
{
  "type": "url_context_result",
  "call_id": "url_call_10219",
  "result": [
    {
      "url": "https://www.example.com",
      "status": "success"
    }
  ]
}
```

### GoogleSearchResultStep

```json
{
  "type": "google_search_result",
  "call_id": "search_call_19201",
  "result": [
    {
      "title": "Paris 2024 Olympics: Noah Lyles wins men's 100m gold",
      "url": "https://olympics.com/en/news/paris-2024-noah-lyles-wins-mens-100m-gold"
    }
  ]
}
```

### McpServerToolResultStep

```json
{
  "name": "calculate_tax",
  "server_name": "financial_mcp_server",
  "type": "mcp_server_tool_result",
  "call_id": "mcp_call_29012",
  "result": {
    "tax_due": 32400
  }
}
```

### FileSearchResultStep

```json
{
  "type": "file_search_result",
  "call_id": "file_call_88192",
  "result": [
    {
      "title": "Project Overview",
      "text": "Summary of the document content.",
      "file_search_store": "projects/my-project/locations/global/fileSearchStores/my-store"
    }
  ]
}
```

### GoogleMapsResultStep

```json
{
  "type": "google_maps_result",
  "call_id": "maps_call_39201",
  "result": [
    {
      "places": [
        {
          "name": "Golden Gate Park",
          "place_id": "ChIJIQBpAG2ahYAR9R7bNdTLg8M",
          "url": "https://maps.google.com/?cid=14084699562006944757"
        }
      ]
    }
  ]
}
```

### Tool

模型可使用的工具。

### 可能的類型

多型判別器：`type`
Function 模型可使用的工具。
type object (required) 未提供說明。

一律設為 `"function"`。
name string (optional) 函式的名稱。
description string (optional) 函式的說明。
parameters object (optional) 函式參數的 JSON Schema。
CodeExecution 是模型可用來執行程式碼的工具。
type object (required) 未提供說明。

一律設為 `"code_execution"`。
UrlContext 是模型可用來擷取 URL 上下文的工具。
type object (required) 未提供說明。

一律設為 `"url_context"`。
ComputerUse 是模型可用來與電腦互動的工具。
type object (required) 未提供說明。

一律設為 `"computer_use"`。
environment enum (string) (optional) 運作所在的環境。

可能的值：

- `browser`
excluded_predefined_functions array (string) (optional) 從模型呼叫中排除的預先定義函式清單。
McpServer MCPServer 是一種可由模型呼叫來執行動作的伺服器。
type object (required) 未提供說明。

一律設為 `"mcp_server"`。
name string (optional) MCPServer 的名稱。
url string (optional) MCPServer 端點的完整 URL。
範例："https://api.example.com/mcp"
headers object (optional) 選填：如有需要，用於驗證標頭、逾時等的欄位。
allowed_tools AllowedTools (optional) 允許的工具。
允許工具的設定。

#### 欄位

mode ToolChoiceType (選用) 工具選擇的模式。

可能的值：

- `auto`
- `any`
- `none`
- `validated`

<br />

tools array (string) (選用) 允許的工具名稱。
GoogleSearch 模型可用來搜尋 Google 的工具。
type object (必填) 未提供說明。

一律設為 `"google_search"`。
search_types array (enum (string)) (選用) 要啟用的搜尋接地類型。

可能的值：

- `web_search`
- `image_search`
- `enterprise_web_search`
GoogleMaps 模型可用來呼叫 Google Maps 的工具。
type object (必填) 未提供說明。

一律設為 `"google_maps"`。
enable_widget boolean (選用) 是否在
回應的工具呼叫結果中傳回 widget context token。
latitude number (選用) 使用者位置的緯度。
longitude number (選用) 使用者位置的經度。
Retrieval 模型可用來擷取檔案的工具。
type object (必填) 未提供說明。

一律設為 `"retrieval"`。
retrieval_types array (enum (string)) (optional) 要啟用的檔案檢索類型。

可能的值：

- `vertex_ai_search`
vertex_ai_search_config VertexAISearchConfig (optional) 用於指定 VertexAISearch 的設定。
用於指定 VertexAISearch 的設定。

#### 欄位

engine string (optional) 選用。用於指定 Agent Platform Search 引擎。
datastores array (string) (optional) 選用。用於指定 Agent Platform Search 資料儲存庫。

### 範例

### Function

<iframe src="https:///frame/gemini-enterprise-agent-platform/reference/models/interactions-api_28f71b7fd29782b705131c39a62cea5bb731f9416538712d6db5708eb207d7d7.frame" class="framebox inherit-locale " allow="clipboard-write https://" allowfullscreen is-upgraded></iframe>

### CodeExecution

<iframe src="https:///frame/gemini-enterprise-agent-platform/reference/models/interactions-api_e795d15b07ed7c9174df7822635cef47e872aadb0c71302e75565a7640108c27.frame" class="framebox inherit-locale " allow="clipboard-write https://" allowfullscreen is-upgraded></iframe>

### UrlContext

<iframe src="https:///frame/gemini-enterprise-agent-platform/reference/models/interactions-api_6fc5140531fb31287e44ce2ad1813a86fca61d7d0a4c544248b726da8ea2d49c.frame" class="framebox inherit-locale " allow="clipboard-write https://" allowfullscreen is-upgraded></iframe>

### ComputerUse

<iframe src="https:///frame/gemini-enterprise-agent-platform/reference/models/interactions-api_ee1fdd33d738bdd751687788cbf2b588e287debb7cc90d82c8d6543d694ab825.frame" class="framebox inherit-locale " allow="clipboard-write https://" allowfullscreen is-upgraded></iframe>

### McpServer

<iframe src="https:///frame/gemini-enterprise-agent-platform/reference/models/interactions-api_976056887c9dbec0a9cf86c7eef6677669b3474779c6937f684fa035be29cb8d.frame" class="framebox inherit-locale " allow="clipboard-write https://" allowfullscreen is-upgraded></iframe>

### GoogleSearch

<iframe src="https:///frame/gemini-enterprise-agent-platform/reference/models/interactions-api_bd28374979a3789fbd9f74eed4e047ebc48e9ee96a3a41783c90f58665fb0de5.frame" class="framebox inherit-locale " allow="clipboard-write https://" allowfullscreen is-upgraded></iframe>

### GoogleMaps

<iframe src="https:///frame/gemini-enterprise-agent-platform/reference/models/interactions-api_65addf471df8860adc520b23c7d41dbd60224b8e769f0236bbf07a02c397be71.frame" class="framebox inherit-locale " allow="clipboard-write https://" allowfullscreen is-upgraded></iframe>

### Retrieval

此類型沒有可用的範例。

### InteractionSseEvent

<br />

### 可能的類型

多型判別器：`event_type`
InteractionCreatedEvent <br />

event_type object（必填） 未提供說明。

一律設為 `"interaction.created"`。
interaction [Interaction](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:Interaction)（必填） 未提供說明。
event_id string（選填）要用來從
此事件接續互動串流的 event_id token。
InteractionCompletedEvent <br />

event_type object（必填） 未提供說明。

一律設為 `"interaction.completed"`。
interaction [Interaction](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:Interaction)（必填） 必填。已完成的 interaction，其輸出為空，以縮小酬載大小。
請使用先前的 ContentDelta 事件來取得實際輸出。
event_id string（選填）要用來從
此事件接續互動串流的 event_id token。
InteractionStatusUpdate <br />

event_type object（必填） 未提供說明。

一律設為 `"interaction.status_update"`。
interaction_id string (必填) 未提供說明。
status enum (string) (必填) 未提供說明。

可能的值：

- `in_progress`
- `requires_action`
- `completed`
- `failed`
- `cancelled`
- `incomplete`
event_id string (選填) 用來從
此事件恢復互動串流的 event_id token。
ErrorEvent <br />

event_type object（必填） 未提供說明。

一律設為 `"error"`。
error Error (選填) 未提供說明。
來自互動的錯誤訊息。

#### 欄位

code string (選填) 用於識別錯誤類型的 URI。
message string (選填) 人類可讀的錯誤訊息。
event_id string (選填) 用來從
此事件恢復互動串流的 event_id token。
StepStart <br />

event_type object（必填） 未提供說明。

一律設為 `"step.start"`。
index integer (必填) 未提供說明。
step [Step](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:Step) (必填) 未提供說明。
互動中的步驟。

#### 可能的類型

多型判別器：`type`
UserInputStep 使用者提供的輸入。
type object（必填）未提供說明。

一律設為 `"user_input"`。
content array ([Content](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:Content))（選用）未提供說明。
ModelOutputStep 模型產生的輸出。
type object（必填）未提供說明。

一律設為 `"model_output"`。
content array ([Content](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:Content)) (選用) 未提供說明。
ThoughtStep 一個思考步驟。
type object (必填) 未提供說明。

一律設為 `"thought"`。
signature string (選用) 用於後端驗證的簽章雜湊。
summary ThoughtSummaryContent (選用) 思考的摘要。
<br />

#### 可能的類型

多型判別器：`type`
TextContent 文字內容區塊。
type object (必填) 未提供說明。

一律設為 `"text"`。
text string (必填) 必填。文字內容。
annotations Annotation (選用) 模型生成內容的引用資訊。
模型生成內容的引用資訊。

#### 可能的類型

多型判別器：`type`
UrlCitation 一個 URL 引用註解。
type object (必填) 未提供說明。

一律設為 `"url_citation"`。
url string (選用) URL。
title string (選用) URL 的標題。
start_index integer (選用) 回應中歸因於此來源的區段起點。

Index 表示區段的開頭，以位元組為單位。
end_index integer (optional) 歸屬區段的結尾（不含）。
FileCitation 檔案引用標註。
type object (required) 未提供說明。

一律設為 `"file_citation"`。
document_uri string (optional) 檔案的 URI。
file_name string (optional) 檔案的名稱。
source string (optional) 文字某部分所歸屬的來源。
custom_metadata object (optional) 使用者提供關於所擷取上下文的中繼資料。
page_number integer (optional) 所引用文件的頁碼（如適用）。
media_id string (optional) 若是圖片引用，則為 Media ID（如適用）。
start_index integer (optional) 回應中歸屬於此來源的區段開頭。

Index 表示區段的開頭，以位元組為單位。
end_index integer (optional) 歸屬區段的結尾（不含）。
PlaceCitation 地點引用標註。
type object (required) 未提供說明。

一律設為 `"place_citation"`。
place_id string (optional) 地點的 ID，格式為 \`places/{place_id}\`。
name string (optional) 地點的標題。
url string (optional) 地點的 URI 參照。
review_snippets ReviewSnippet (optional) 用來產生關於
Google Maps 中指定地點功能的答案的評論摘要。
封裝一段使用者評論摘要，該摘要會回答有關
Google Maps 中特定地點功能的問題。

#### 欄位

title string (optional) 評論的標題。
url string (optional) 對應到 Google Maps 上使用者評論的連結。
review_id string (optional) 評論摘要的 ID。
start_index integer (optional) 回應中歸屬於此來源的區段開頭。

Index 表示區段的開頭，以位元組為單位。
end_index integer (optional) 歸屬區段的結尾（不含）。
ImageContent 圖片內容區塊。
type object (required) 未提供說明。

一律設為 `"image"`。
data string (選填) 圖片內容。
uri string (選填) 圖片的 URI。
mime_type enum (string) (選填) 圖片的 MIME 類型。

可能的值：

- `image/png`
- `image/jpeg`
- `image/webp`
- `image/heic`
- `image/heif`
- `image/gif`
- `image/bmp`
- `image/tiff`
resolution MediaResolution (選填) 媒體的解析度。

可能的值：

- `low`
- `medium`
- `high`
- `ultra_high`

<br />

FunctionCallStep 函式工具呼叫步驟。
type object (必填) 未提供說明。

一律設為 `"function_call"`。
name string (必填) 必填。要呼叫的工具名稱。
arguments object (必填) 必填。要傳遞給函式的引數。
id string (必填) 必填。此特定工具呼叫的唯一 ID。
signature string (選填) 用於後端驗證的簽章雜湊。
CodeExecutionCallStep 程式碼執行呼叫步驟。
type object (必填) 未提供說明。

一律設為 `"code_execution_call"`。
arguments CodeExecutionCallStepArguments (必填) 必填。要傳遞給程式碼執行的引數。
要傳遞給程式碼執行的引數。

#### 欄位

language enum (string) (optional) `code` 的程式語言。

可能的值：

- `python`
code string (optional) 要執行的程式碼。
id string (required) 必填。此特定工具呼叫的唯一 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
UrlContextCallStep URL 上下文呼叫步驟。
type object (required) 未提供說明。

一律設為 `"url_context_call"`。
arguments UrlContextCallStepArguments (required) 必填。要傳遞至 URL 上下文的引數。
要傳遞至 URL 上下文的引數。

#### 欄位

urls array (string) (optional) 要擷取的 URL。
id string (required) 必填。此特定工具呼叫的唯一 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
McpServerToolCallStep MCPServer 工具呼叫步驟。
type object (required) 未提供說明。

一律設為 `"mcp_server_tool_call"`。
name string (required) 必填。所呼叫工具的名稱。
server_name string (required) 必填。所使用 MCP 伺服器的名稱。
arguments object (required) 必填。函式的引數 JSON 物件。
id string (required) 必填。此特定工具呼叫的唯一 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
GoogleSearchCallStep Google 搜尋呼叫步驟。
type object (required) 未提供說明。

一律設為 `"google_search_call"`。
arguments GoogleSearchCallStepArguments (required) 必填。要傳遞至 Google 搜尋的引數。
要傳遞至 Google 搜尋的引數。

#### 欄位

queries array (string) (optional) 用於後續網路搜尋的網路搜尋查詢。
search_type enum (string) (optional) 已啟用的搜尋接地類型。

可能的值：

- `web_search`
- `image_search`
- `enterprise_web_search`
id string (required) 必填。此特定工具呼叫的唯一 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
FileSearchCallStep File Search 呼叫步驟。
type object (required) 未提供說明。

一律設為 `"file_search_call"`。
id string (required) 必填。此特定工具呼叫的唯一 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
GoogleMapsCallStep Google Maps 呼叫步驟。
type object (required) 未提供說明。

一律設為 `"google_maps_call"`。
arguments GoogleMapsCallStepArguments (optional) 要傳遞至 Google Maps 工具的引數。
要傳遞至 Google Maps 工具的引數。

#### 欄位

queries array (string) (optional) 要執行的查詢。
id string (required) 必填。此特定工具呼叫的唯一 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
FunctionResultStep 函式工具呼叫的結果。
type object (required) 未提供說明。

一律設為 `"function_result"`。
name string (optional) 所呼叫工具的名稱。
is_error boolean (optional) 工具呼叫是否導致錯誤。
call_id string (required) 必填。用來與函式呼叫區塊中的 ID 相符的 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
result array ([FunctionResultSubcontent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:FunctionResultSubcontent)) or string (required) 工具呼叫的結果。
CodeExecutionResultStep 程式碼執行結果步驟。
type object (required) 未提供說明。

一律設為 `"code_execution_result"`。
result string (required) 必填。程式碼執行的輸出。
is_error boolean (optional) 程式碼執行是否發生錯誤。
call_id string (required) 必填。用來與函式呼叫區塊中的 ID 比對的 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
UrlContextResultStep URL 上下文結果步驟。
type object (required) 未提供說明。

一律設為 `"url_context_result"`。
result UrlContextResultItem (required) 必填。URL 上下文的結果。
URL 上下文的結果。

#### 欄位

url string (optional) 擷取的 URL。
status enum (string) (optional) URL 擷取的狀態。

可能的值：

- `success`
- `error`
- `paywall`
- `unsafe`
is_error boolean (optional) URL 上下文是否發生錯誤。
call_id string (required) 必填。用來與函式呼叫區塊中的 ID 比對的 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
GoogleSearchResultStep Google 搜尋結果步驟。
type object (required) 未提供說明。

一律設為 `"google_search_result"`。
result GoogleSearchResultItem (required) 必填。Google 搜尋的結果。
Google 搜尋的結果。

#### 欄位

search_suggestions string (optional) 可內嵌於網頁或應用程式 webview 的網頁內容片段。
is_error boolean (optional) Google 搜尋是否發生錯誤。
call_id string (required) 必填。用來與函式呼叫區塊中的 ID 比對的 ID。
signature string (optional) 用於後端驗證的簽章雜湊。
McpServerToolResultStep MCPServer 工具結果步驟。
type object (required) 未提供說明。

一律設為 `"mcp_server_tool_result"`。
name string (選填) 此特定工具呼叫所呼叫的工具名稱。
server_name string (選填) 所使用的 MCP 伺服器名稱。
call_id string (必填) 必填。用來與函式呼叫區塊中的 ID 比對的 ID。
signature string (選填) 用於後端驗證的簽章雜湊。
result array ([FunctionResultSubcontent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:FunctionResultSubcontent)) or string (必填) MCP 伺服器呼叫的輸出。可以是簡單文字或豐富內容。
FileSearchResultStep File Search 結果步驟。
type object (必填) 未提供說明。

一律設為 `"file_search_result"`。
call_id string (必填) 必填。用來與函式呼叫區塊中的 ID 比對的 ID。
signature string (選填) 用於後端驗證的簽章雜湊。
GoogleMapsResultStep Google Maps 結果步驟。
type object (必填) 未提供說明。

一律設為 `"google_maps_result"`。
result GoogleMapsResultItem (必填) 未提供說明。
Google Maps 的結果。

#### 欄位

places GoogleMapsResultPlaces (選填) 未提供說明。
<br />

#### 欄位

place_id string (選填) 未提供說明。
name string (選填) 未提供說明。
url string (選填) 未提供說明。
review_snippets ReviewSnippet (選填) 未提供說明。
封裝一段使用者評論的摘錄，該評論回答了關於
Google Maps 中特定地點功能的問題。

#### 欄位

title string (選填) 評論的標題。
url string (選填) 對應 Google Maps 上使用者評論的連結。
review_id string (選填) 評論摘要的 ID。
widget_context_token string (選填) 未提供說明。
call_id string (必填) 必填。用來與函式呼叫區塊中的 ID 相符的 ID。
signature string (選填) 用於後端驗證的簽章雜湊。
event_id string (選填) 用來從
此事件恢復互動串流的 event_id token。
StepDelta <br />

event_type object（必填） 未提供說明。

一律設為 `"step.delta"`。
index integer (必填) 未提供說明。
delta StepDeltaData (必填) 未提供說明。
<br />

#### 可能的類型

多型判別器：`type`
TextDelta <br />

type object (必填) 未提供說明。

一律設為 `"text"`。
text string (必填) 未提供說明。
ImageDelta <br />

type object (必填) 未提供說明。

一律設為 `"image"`。
data string (選填) 未提供說明。
uri string (選填) 未提供說明。
mime_type enum (string) (選填) 未提供說明。

可能的值：

- `image/png`
- `image/jpeg`
- `image/webp`
- `image/heic`
- `image/heif`
- `image/gif`
- `image/bmp`
- `image/tiff`
resolution MediaResolution (選填) 媒體的解析度。

可能的值：

- `low`
- `medium`
- `high`
- `ultra_high`

<br />

AudioDelta <br />

type object (必填) 未提供說明。

一律設為 `"audio"`。
data string（選填）未提供說明。
uri string（選填）未提供說明。
mime_type enum (string)（選填）未提供說明。

可能的值：

- `audio/wav`
- `audio/mp3`
- `audio/aiff`
- `audio/aac`
- `audio/ogg`
- `audio/flac`
- `audio/mpeg`
- `audio/m4a`
- `audio/l16`
- `audio/opus`
- `audio/alaw`
- `audio/mulaw`
rate integer（選填）已淘汰。請改用 sample_rate。此值會被忽略。
sample_rate integer（選填）音訊的取樣率。
channels integer（選填）音訊的聲道數。
DocumentDelta <br />

type object (必填) 未提供說明。

一律設為 `"document"`。
data string（選填）未提供說明。
uri string（選填）未提供說明。
mime_type enum (string)（選填）未提供說明。

可能的值：

- `application/pdf`
VideoDelta <br />

type object (必填) 未提供說明。

一律設為 `"video"`。
data string（選填）未提供說明。
uri string（選填）未提供說明。
mime_type enum (string)（選填）未提供說明。

可能的值：

- `video/mp4`
- `video/mpeg`
- `video/mpg`
- `video/mov`
- `video/avi`
- `video/x-flv`
- `video/webm`
- `video/wmv`
- `video/3gpp`
resolution MediaResolution (選用) 媒體的解析度。

可能的值：

- `low`
- `medium`
- `high`
- `ultra_high`

<br />

ThoughtSummaryDelta <br />

type object (必填) 未提供說明。

一律設為 `"thought_summary"`。
content ThoughtSummaryContent（選用）要加入思考內容的新摘要項目。
<br />

#### 可能的類型

多型判別器：`type`
TextContent 文字內容區塊。
type object (必填) 未提供說明。

一律設為 `"text"`。
text string (必填) 必填。文字內容。
annotations Annotation (選用) 模型生成內容的引用資訊。
模型生成內容的引用資訊。

#### 可能的類型

多型判別器：`type`
UrlCitation 一個 URL 引用註解。
type object (必填) 未提供說明。

一律設為 `"url_citation"`。
url string (選用) URL。
title string (選用) URL 的標題。
start_index integer (選用) 回應中歸因於此來源的區段起點。

Index 表示區段的開頭，以位元組為單位。
end_index integer (optional) 歸屬區段的結尾（不含）。
FileCitation 檔案引用標註。
type object (required) 未提供說明。

一律設為 `"file_citation"`。
document_uri string (optional) 檔案的 URI。
file_name string (optional) 檔案的名稱。
source string (optional) 文字某部分所歸屬的來源。
custom_metadata object (optional) 使用者提供關於所擷取上下文的中繼資料。
page_number integer (optional) 所引用文件的頁碼（如適用）。
media_id string (optional) 若是圖片引用，則為 Media ID（如適用）。
start_index integer (optional) 回應中歸屬於此來源的區段開頭。

Index 表示區段的開頭，以位元組為單位。
end_index integer (optional) 歸屬區段的結尾（不含）。
PlaceCitation 地點引用標註。
type object (required) 未提供說明。

一律設為 `"place_citation"`。
place_id string (optional) 地點的 ID，格式為 \`places/{place_id}\`。
name string (optional) 地點的標題。
url string (optional) 地點的 URI 參照。
review_snippets ReviewSnippet (optional) 用來產生關於
Google Maps 中指定地點功能的答案的評論摘要。
封裝一段使用者評論摘要，該摘要會回答有關
Google Maps 中特定地點功能的問題。

#### 欄位

title string (optional) 評論的標題。
url string (optional) 對應到 Google Maps 上使用者評論的連結。
review_id string (optional) 評論摘要的 ID。
start_index integer (optional) 回應中歸屬於此來源的區段開頭。

Index 表示區段的開頭，以位元組為單位。
end_index integer (optional) 歸屬區段的結尾（不含）。
ImageContent 圖片內容區塊。
type object (required) 未提供說明。

一律設為 `"image"`。
data string (選填) 圖片內容。
uri string (選填) 圖片的 URI。
mime_type enum (string) (選填) 圖片的 MIME 類型。

可能的值：

- `image/png`
- `image/jpeg`
- `image/webp`
- `image/heic`
- `image/heif`
- `image/gif`
- `image/bmp`
- `image/tiff`
resolution MediaResolution (選填) 媒體的解析度。

可能的值：

- `low`
- `medium`
- `high`
- `ultra_high`

<br />

ThoughtSignatureDelta <br />

type object (必填) 未提供說明。

一律設為 `"thought_signature"`。
signature string（選用）簽章，用來比對後端來源，以成為生成內容的一部分。
TextAnnotationDelta <br />

type object (必填) 未提供說明。

一律設為 `"text_annotation_delta"`。
annotations Annotation（選用）模型生成內容的引用資訊。
模型生成內容的引用資訊。

#### 可能的類型

多型判別器：`type`
UrlCitation 一個 URL 引用註解。
type object (必填) 未提供說明。

一律設為 `"url_citation"`。
url string (選用) URL。
title string (選用) URL 的標題。
start_index integer (選用) 回應中歸因於此來源的區段起點。

Index 表示區段的開頭，以位元組為單位。
end_index integer (optional) 歸屬區段的結尾（不含）。
FileCitation 檔案引用標註。
type object (required) 未提供說明。

一律設為 `"file_citation"`。
document_uri string (optional) 檔案的 URI。
file_name string (optional) 檔案的名稱。
source string (optional) 文字某部分所歸屬的來源。
custom_metadata object (optional) 使用者提供關於所擷取上下文的中繼資料。
page_number integer (optional) 所引用文件的頁碼（如適用）。
media_id string (optional) 若是圖片引用，則為 Media ID（如適用）。
start_index integer (optional) 回應中歸屬於此來源的區段開頭。

Index 表示區段的開頭，以位元組為單位。
end_index integer (optional) 歸屬區段的結尾（不含）。
PlaceCitation 地點引用標註。
type object (required) 未提供說明。

一律設為 `"place_citation"`。
place_id string (optional) 地點的 ID，格式為 \`places/{place_id}\`。
name string (optional) 地點的標題。
url string (optional) 地點的 URI 參照。
review_snippets ReviewSnippet (optional) 用來產生關於
Google Maps 中指定地點功能的答案的評論摘要。
封裝一段使用者評論摘要，該摘要會回答有關
Google Maps 中特定地點功能的問題。

#### 欄位

title string (optional) 評論的標題。
url string (optional) 對應到 Google Maps 上使用者評論的連結。
review_id string (optional) 評論摘要的 ID。
start_index integer (optional) 回應中歸屬於此來源的區段開頭。

Index 表示區段的開頭，以位元組為單位。
end_index integer（選用）所屬區段的結尾（不含）。
ArgumentsDelta <br />

type object (必填) 未提供說明。

一律設為 `"arguments_delta"`。
partial_arguments string（選用）未提供說明。
event_id string（選用）要用來從
此事件繼續互動串流的 event_id token。
StepStop <br />

event_type object（必填） 未提供說明。

一律設為 `"step.stop"`。
index integer (必填) 未提供說明。
event_id string (選填) 要用來恢復互動串流的 event_id token，
從此事件。

### 範例

### 互動已建立

```json
{
  "event_type": "interaction.created",
  "interaction": {
    "id": "v1_ChdXS0l4YWZXTk9xbk0xZThQczhEcmlROBIXV0tJeGFmV05PcW5NMWU4UHM4RHJpUTg",
    "agent": "deep-research-preview-04-2026",
    "status": "in_progress",
    "created": "2025-12-04T15:01:45Z",
    "updated": "2025-12-04T15:01:45Z"
  },
  "event_id": "evt_123"
}
```

### 互動已完成

```json
{
  "event_type": "interaction.completed",
  "interaction": {
    "id": "v1_ChdXS0l4YWZXTk9xbk0xZThQczhEcmlROBIXV0tJeGFmV05PcW5NMWU4UHM4RHJpUTg",
    "agent": "deep-research-preview-04-2026",
    "status": "completed",
    "created": "2025-12-04T15:01:45Z",
    "updated": "2025-12-04T15:01:45Z"
  },
  "event_id": "evt_123"
}
```

### 互動狀態更新

```json
{
  "event_type": "interaction.status_update",
  "interaction_id": "v1_ChdTMjQ0YWJ5TUF1TzcxZThQdjRpcnFRcxIXUzI0NGFieU1BdU83MWU4UHY0aXJxUXM",
  "status": "in_progress"
}
```

### 錯誤事件

```json
{
  "event_type": "error",
  "error": {
    "message": "Failed to get completed interaction: Result not found.",
    "code": "not_found"
  }
}
```

### 步驟開始

```json
{
  "event_type": "step.start",
  "index": 0,
  "step": {
    "type": "model_output"
  }
}
```

### Step Delta

```json
{
  "event_type": "step.delta",
  "index": 0,
  "delta": {
    "type": "text",
    "text": "Hello"
  }
}
```

### Step Stop

```json
{
  "event_type": "step.stop",
  "index": 0
}
```

### ResponseFormat

<br />

### 可能的類型

VideoResponseFormat 影片輸出格式的設定。
aspect_ratio enum (string) (選用) 影片輸出的長寬比。

可能的值：

- `16:9`

  16:9 長寬比。
- `9:16`

  9:16 長寬比。
delivery enum (string) (optional) 影片輸出的傳送模式。

可能的值：

- `inline`

  影片資料會以內嵌方式在回應中傳回。
- `uri`

  影片資料會以 URI 形式傳回。
duration string (optional) 影片輸出的持續時間。
gcs_uri string (optional) 用來儲存影片輸出的 Cloud Storage URI。Vertex 需要此欄位，若
傳送模式為 URI。
resolution enum (string) (optional) 影片輸出解析度。預設為 720p。

可能的值：

- `360p`

  360p 解析度。
- `720p`

  720p 解析度。
- `1080p`

  1080p 解析度。
- `4k`

  4K 解析度。
type object (required) 未提供說明。

一律設為 `"video"`。

### 範例

### 影片輸出

```json
{
  "type": "video",
  "aspect_ratio": "16:9",
  "delivery": "inline",
  "duration": "8s"
}
```