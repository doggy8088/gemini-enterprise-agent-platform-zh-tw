---
title: "Gemini 3.8 Flash TTS"
original_title: "Gemini 3.8 Flash TTS"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts"
lastmod: "2026-12-04T20:25:38+00:00"
---

Gemini 3.8 Flash TTS（`gemini-3.8-flash-tts`）是 Google 的旗艦
文字轉語音模型，可透過 Gemini Enterprise 使用。它專為
錄音室等級的語音逼真度、富有表現力的演繹、道地的地區口音，以及
穩定的長篇、多回合音訊而打造。

## 功能

- **聲音逼真度與演繹細膩度**：提供寬廣的情感幅度、自然的韻律，並密切遵循回合層級的 `style` 指示與行內發聲事件，例如 `<laugh>`、`<sigh>` 與 `<short pause>`。
- **長篇、多回合穩定性**：在冗長的對話與數分鐘的旁白中，維持一致的語音身分、音色、音量與環境音調。
- **地區口音與發音**：支援 132 種語言的地區口音與少數方言。
- **語音選項**：可搭配 30 種預建語音、Extended Voice Library 中超過 2,000 種精選語音、您以 [Voice design](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt) 或 [Voice remixing](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-remixing.md.txt) 建立的語音，以及您以 [Voice replication](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-replication.md.txt) 複製的語音。

功能、程式碼範例與提示詞指引請參閱
[使用 Gemini TTS 生成語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt)。

## 該使用哪個 TTS 模型

兩個 Gemini 3.8 TTS 模型共用相同的請求結構定義與提示詞格式。
請依您的工作負載選擇合適的模型：

| 功能或工作負載 | Gemini 3.8 Flash TTS（`gemini-3.8-flash-tts`） | [Gemini 3.8 Flash-Lite TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts.md.txt)（`gemini-3.8-flash-lite-tts`） |
|---|---|---|
| **主要優勢** | 語音逼真度、演繹細膩度與方言涵蓋範圍 | 高處理量、低延遲與成本效益 |
| **最佳使用案例** | 有聲書、錄音室旁白、複雜的多講者對話、頻繁的發聲標籤、困難發音、地區方言 | 大量生產、即時語音代理串連、朗讀功能、語音複製、日常單一講者語音 |
| **支援的語言** | 132 種語言 | 103 種語言 |


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3.8-flash-tts)
[在 Model Garden 中查看](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemini-3.8-flash-tts)

[開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt)
[定價](https://cloud.google.com/model-garden/pricing)

| 模型 ID | `gemini-3.8-flash-tts` ||
| 模態 | 文字 僅輸入 圖片 不支援 音訊 僅供輸出 影片 不支援 ||
| Token 限制 | 輸入 token 限制 | 8,192 |
| Token 限制 | 輸出 token 限制 | 16,384 |
| 功能 | - [單一講者語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#single-speaker) 支援 - [多講者語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#multi-speaker) 支援 - [串流](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#streaming) 支援 - [Voice design](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt) Preview 功能 支援 - [Voice remixing](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-remixing.md.txt) Preview 功能 支援 - [Voice replication](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-replication.md.txt) Preview 功能 支援 ||
| API | - [GenerateContent API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt) 支援 - [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 不支援 - [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) 不支援 - [Count Tokens API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count.md.txt) 不支援 - [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt) 不支援 ||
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

1. 在 Agent Studio 中開啟 [Gemini 3.8 Flash TTS](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3.8-flash-tts)。
2. 在設定面板中，選擇**語音**、**語言**（或保留**自動偵測**），以及選填的 **Style** 說明（例如 `cheerful and friendly`）。
3. 在提示詞框中輸入要朗讀的文字稿並提交，即可生成、播放或下載 WAV 音訊。按一下**取得程式碼**，即可將請求匯出為 Python、JavaScript 或 curl。

### Python

```python
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

response = client.models.generate_content(
    model="gemini-3.8-flash-tts",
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
  https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.8-flash-tts:generateContent \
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

如果您使用的是較早的 Gemini TTS 模型，請參閱
[遷移指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/migration-guide.md.txt)。
