---
title: "Gemini 3.8 Flash-Lite TTS"
original_title: "Gemini 3.8 Flash-Lite TTS"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts"
lastmod: "2026-12-04T20:25:38+00:00"
---

Gemini 3.8 Flash-Lite TTS（`gemini-3.8-flash-lite-tts`）是 Google 快速、
具成本效益的文字轉語音模型，專為高處理量的正式環境工作負載設計，
可透過 Gemini Enterprise 使用。

## 功能

- **高處理量效率**：專為大量生產、對話式語音代理串連、朗讀功能，以及 103 種語言的日常單一講者語音而打造。
- **與 Gemini 3.8 Flash TTS 相同的結構定義**：使用與 `gemini-3.8-flash-tts` 相同的請求結構定義與提示詞格式，因此只需變更模型 ID 即可切換模型。
- **語音選項**：可搭配 30 種預建語音、Extended Voice Library 中超過 2,000 種精選語音、您以 [Voice design](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt) 或 [Voice remixing](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-remixing.md.txt) 建立的語音，以及您以 [Voice replication](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-replication.md.txt) 複製的語音。

功能、程式碼範例與提示詞指引請參閱
[使用 Gemini TTS 生成語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt)。

## 該使用哪個 TTS 模型

兩個 Gemini 3.8 TTS 模型共用相同的請求結構定義與提示詞格式。
請依您的工作負載選擇合適的模型：

| 功能或工作負載 | Gemini 3.8 Flash-Lite TTS（`gemini-3.8-flash-lite-tts`） | [Gemini 3.8 Flash TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts.md.txt)（`gemini-3.8-flash-tts`） |
|---|---|---|
| **主要優勢** | 高處理量、低延遲與成本效益 | 語音逼真度、演繹細膩度與方言涵蓋範圍 |
| **最佳使用案例** | 大量生產、即時語音代理串連、朗讀功能、語音複製、日常單一講者語音 | 有聲書、錄音室旁白、複雜的多講者對話、頻繁的發聲標籤、困難發音、地區方言 |
| **支援的語言** | 103 種語言 | 132 種語言 |


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3.8-flash-lite-tts)
[在 Model Garden 中查看](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemini-3.8-flash-lite-tts)

[開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt)
[定價](https://cloud.google.com/model-garden/pricing)

| 模型 ID | `gemini-3.8-flash-lite-tts` ||
| 模態 | 文字 僅輸入 圖片 不支援 音訊 僅供輸出 影片 不支援 ||
| Token 限制 | 輸入 token 限制 | 8,192 |
| Token 限制 | 輸出 token 限制 | 16,384 |
| 功能 | - [單一講者語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#single-speaker) 支援 - [多講者語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#multi-speaker) 支援 - [串流](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#streaming) 支援 - [Voice design](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt) Preview 功能 支援 - [Voice remixing](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-remixing.md.txt) Preview 功能 支援 - [Voice replication](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-replication.md.txt) Preview 功能 支援 ||
| 使用選項 | - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) 支援 ||
| 支援的區域 | **[模型可用性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)** | - 全球：`global` - 多區域：`us`、`eu` |
| 支援的區域 |
| 支援的區域 |
| 支援的區域 |
|---|---|---|
| **[ML 處理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt)** | - 多區域：`us`、`eu` |
| **[Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)** | - 全球：`global` - 多區域：`us`、`eu` |
| **Voices API（Preview）** | - 全球：`global` |

## 開始使用

以下範例會生成單一講者語音，並將其儲存為 WAV
檔案：

### 主控台

1. 在 Agent Studio 中開啟 [Gemini 3.8 Flash-Lite TTS](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3.8-flash-lite-tts)。
2. 在設定面板中，選擇**語音**、**語言**（或保留**自動偵測**），以及選填的 **Style** 說明（例如 `cheerful and friendly`）。
3. 在提示詞框中輸入要朗讀的文字稿並提交，即可生成、播放或下載 WAV 音訊。按一下**取得程式碼**，即可將請求匯出為 Python、JavaScript 或 curl。

### Python

```python
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

response = client.models.generate_content(
    model="gemini-3.8-flash-lite-tts",
    contents=[{
        "role": "user",
        "parts": [{
            "text": "Have a wonderful day!",
            "speech_metadata": {"style": "cheerful and friendly"},
        }],
    }],
    config={
        "response_modalities": ["AUDIO"],
        "speech_config": {"voice_config": {"voice": "Kore"}},
    },
)

# The SDK has already decoded the base64 audio, so inline_data.data is a
# complete WAV file by default.
with open("out.wav", "wb") as f:
    f.write(response.candidates[0].content.parts[0].inline_data.data)
```

### REST

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.8-flash-lite-tts:generateContent \
  -d '{
    "contents": [{
      "role": "user",
      "parts": [{
        "text": "Have a wonderful day!",
        "speechMetadata": {"style": "cheerful and friendly"}
      }]
    }],
    "generationConfig": {
      "responseModalities": ["AUDIO"],
      "speechConfig": {
        "voiceConfig": {"voice": "Kore"}
      }
    }
  }' | jq -r '.candidates[0].content.parts[0].inlineData.data' | base64 --decode > out.wav
```

如果您使用的是 `gemini-3.1-flash-tts-preview` 或其他較早的 Gemini TTS 模型，
請參閱
[遷移指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/migration-guide.md.txt)。
