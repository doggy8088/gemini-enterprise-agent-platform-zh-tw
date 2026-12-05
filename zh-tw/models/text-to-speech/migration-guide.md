---
title: "遷移指南"
original_title: "Migration Guide"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/migration-guide"
lastmod: "2026-12-04T00:47:20+00:00"
---

本頁說明如何從早期的 Gemini TTS 模型（例如 `gemini-3.1-flash-tts-preview`、`gemini-2.5-flash-tts`、`gemini-2.5-pro-tts` 與 `gemini-2.5-flash-lite-preview-tts`）遷移至 [Gemini 3.8 Flash TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts.md.txt)（`gemini-3.8-flash-tts`）與 [Gemini 3.8 Flash-Lite TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts.md.txt)（`gemini-3.8-flash-lite-tts`）。早期模型記載於 Google Cloud Text-to-Speech 文件的 [Gemini-TTS](https://docs.cloud.google.com/text-to-speech/docs/gemini-tts.md.txt) 中。

## 選擇替代模型

- **Gemini 3.8 Flash-Lite TTS** 是 `gemini-3.1-flash-tts-preview` 的建議替代模型。適合高流量正式環境、語音代理程式、朗讀功能與日常單一講者語音，請選擇此模型。
- **Gemini 3.8 Flash TTS** 是旗艦模型。當語音逼真度、演繹細膩度、多講者對話或方言涵蓋範圍最為重要時（例如有聲書與錄音室旁白），請選擇此模型。

兩個模型使用相同的請求結構定義，因此只需變更模型 ID 即可在兩者之間切換。如需比較，請參閱[何時使用哪個模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#when-to-use-which-model)。

## 變更摘要

| 領域 | 早期 Gemini TTS 模型 | Gemini 3.8 TTS 模型 |
|---|---|---|
| API | Cloud Text-to-Speech API 或 Gemini Enterprise API | 僅 Gemini Enterprise API（`generateContent` 與 `streamGenerateContent`） |
| 位置 | `global` 與區域端點 | `global`、`us` 與 `eu`（自訂語音：僅 `global`） |
| 風格指示 | 寫入文字中（`"Say the following in a curious way: ..."`）或 Cloud Text-to-Speech 的 `prompt` 欄位 | 每個 part 上的 `speech_metadata.style` |
| 多講者對話 | 在單一文字區塊中使用講者前綴，或 Cloud Text-to-Speech 的 `multiSpeakerMarkup` | 每個回合一個 part，並加上 `speech_metadata.speaker` |
| 行內語音標籤 | 方括號，例如 `[sigh]` | 角括號，例如 `<sigh>` |
| 語音選取 | `prebuiltVoiceConfig.voiceName` | `voiceConfig.voice`，也接受設計與重混語音 ID 與語音複製金鑰。`prebuiltVoiceConfig.voiceName` 對預建語音仍然有效。 |
| 自訂語音 | 在 `replicatedVoiceConfig` 中行內提供參考音訊 | 透過 Voices API 進行[語音設計](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt)、[語音混音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-remixing.md.txt)與[語音複製](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-replication.md.txt) |
| 預設輸出（Gemini Enterprise API） | 原始 16 位元 PCM、24 kHz、單聲道 | 一元請求：完整的 WAV 檔案（16 位元 PCM、24 kHz、單聲道）。串流請求：原始 16 位元 PCM，不變。您可以使用 `responseFormat` 請求其他編碼。 |
| `temperature`、`topP`、`topK` | 忽略 | 以 `INVALID_ARGUMENT` 錯誤拒絕 |

## 更新您的請求

1. **將風格指示移至 `speech_metadata.style`**：Gemini 3.8 TTS 模型會將 `text` 視為逐字稿，因此寫入文字中的指示可能會被朗讀出來。請將持續性的演繹、語氣、韻律與節奏指示放在 `speech_metadata.style` 中。
2. **每個對話回合使用一個 part**：對於多講者對話，請將每個回合以獨立的 `part` 傳遞，並在每個回合上將 `speech_metadata.speaker` 設為 `multiSpeakerVoiceConfig` 中的其中一位講者。
3. **以角括號標籤取代方括號標籤**：角括號（例如 `<sigh>`、`<laugh>` 或 `<short pause>`）僅用於特定時間點的語音事件。語流不順的詞語（例如 "uhm"）請直接寫入逐字稿中。
4. **預先設計角色形象**：以在[語音設計](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt)中建立的語音，取代冗長的 "Audio Profile" 或 "Director's Notes" 提示詞，並讓 `style` 保持簡短或留空。
5. **移除不支援的參數**：從您的請求中移除 `temperature`、`topP`、`topK`、`candidateCount` 與 `systemInstruction`。
6. **處理一元請求的 WAV 輸出**：一元請求現在會傳回完整的 WAV 檔案，而非原始 PCM。如果您的程式碼會加入 WAV 標頭或串接音訊片段，請移除加入標頭的步驟，或將 `generationConfig.responseFormat` 設為 `AUDIO_L16` 以保留原始 PCM 輸出。
7. **以 Voices API 重新建立複製語音**：不支援在 `replicatedVoiceConfig` 中行內提供參考音訊。請使用 Voices API 建立已儲存的語音或語音複製金鑰，並在 `voiceConfig.voice` 中傳遞。如需詳細資訊，請參閱[語音複製](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-replication.md.txt)。

如需更多撰寫提示詞的指引，請參閱[提示詞指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/prompting-guide.md.txt)。

### 範例

下列範例顯示一個 `gemini-3.1-flash-tts-preview` 請求，以及與之等效的 Gemini 3.8 TTS 請求。

### Gemini 3.8 之前

```python
from google import genai
from google.genai import types

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

response = client.models.generate_content(
    model="gemini-3.1-flash-tts-preview",
    contents="Say the following in a curious way: OK, so... tell me about this [uhm] AI thing.",
    config=types.GenerateContentConfig(
        response_modalities=["AUDIO"],
        speech_config=types.SpeechConfig(
            language_code="en-US",
            voice_config=types.VoiceConfig(
                prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name="Kore")
            ),
        ),
    ),
)
```

### Gemini 3.8 或更新版本

```python
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

response = client.models.generate_content(
    model="gemini-3.8-flash-lite-tts",
    contents=[{
        "role": "user",
        "parts": [{
            "text": "OK, so... uhm, tell me about this AI thing.",
            "speech_metadata": {"style": "curious"},
        }],
    }],
    config={
        "response_modalities": ["AUDIO"],
        "speech_config": {
            "language_code": "en-US",
            "voice_config": {"voice": "Kore"},
        },
    },
)
```

兩個回應都將音訊傳回於 `response.candidates[0].content.parts[0].inline_data.data`。早期模型傳回原始 16 位元 PCM 音訊（24 kHz、單聲道），Gemini 3.8 TTS 模型則傳回完整的 WAV 檔案。

## 從 Cloud Text-to-Speech API 遷移

如果您透過 Cloud Text-to-Speech API（`texttospeech.googleapis.com`）呼叫 Gemini TTS，請改為將請求傳送至 `aiplatform.googleapis.com` 上的 `generateContent` 方法。下表將 Cloud Text-to-Speech 請求欄位對應至 Gemini Enterprise API 請求欄位：

| Cloud Text-to-Speech API (`text:synthesize`) | Gemini Enterprise API (`generateContent`) |
|---|---|
| `input.text` | `contents[].parts[].text` |
| `input.prompt` | `contents[].parts[].speechMetadata.style` |
| `input.multiSpeakerMarkup.turns[]` (`speaker`, `text`) | 每個回合一個 part，包含 `text` 與 `speechMetadata.speaker` |
| `voice.modelName` | 請求 URL 中的模型 ID |
| `voice.name` | `generationConfig.speechConfig.voiceConfig.voice` |
| `voice.languageCode` | `generationConfig.speechConfig.languageCode` |
| `voice.multiSpeakerVoiceConfig.speakerVoiceConfigs[]` (`speakerAlias`, `speakerId`) | `generationConfig.speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs[]` (`speaker`, `voiceConfig.voice`) |
| `audioConfig.audioEncoding`: `LINEAR16` | `generationConfig.responseFormat[].audio.mimeType`: `AUDIO_WAV`（一元請求的預設值） |
| `audioConfig.audioEncoding`: `PCM` | `AUDIO_L16`（串流請求的預設值） |
| `audioConfig.audioEncoding`: `MULAW` or `ALAW` | `AUDIO_MULAW` or `AUDIO_ALAW` |
| `audioConfig.audioEncoding`: `MP3` or `OGG_OPUS` | 不支援。請在您的應用程式端編碼音訊。 |
| `audioConfig.sampleRateHertz` | 不支援。如需輸出取樣率，請參閱[音訊輸出格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#audio-output-formats)。 |

Cloud Text-to-Speech API 會在 `audioContent` 中傳回 base64 編碼的音訊。Gemini Enterprise API 則在 `candidates[0].content.parts[0].inlineData.data` 中傳回。

## 後續步驟

- 試用 [Gemini TTS 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt) 中的範例。
- 在[提示詞指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/prompting-guide.md.txt)中瞭解如何指示風格與語音聲音。
