---
title: "總覽"
original_title: "Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview"
lastmod: "2026-12-04T00:47:42+00:00"
---

> [!NOTE]
> 如需進一步瞭解，
> 請在下列任一環境中執行
> "Gemini 3.8 Flash TTS" 筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/audio/speech/getting-started/gemini_3_8_flash_tts.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Faudio%2Fspeech%2Fgetting-started%2Fgemini_3_8_flash_tts.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/audio/speech/getting-started/gemini_3_8_flash_tts.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/audio/speech/getting-started/gemini_3_8_flash_tts.ipynb)

Gemini 文字轉語音 (TTS) 模型可將文字轉換為單一講者或多講者音訊。您可以透過結構化的回合中繼資料（`speech_metadata`）與行內語音標籤，控制音訊的*風格*、*口音*、*節奏*與*語氣*。

本頁說明如何使用 Gemini Enterprise API 的 `generateContent` 與 `streamGenerateContent` 方法，透過下列模型生成語音：

- [Gemini 3.8 Flash TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts.md.txt)（`gemini-3.8-flash-tts`）
- [Gemini 3.8 Flash-Lite TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts.md.txt)（`gemini-3.8-flash-lite-tts`）

TTS 模型專為精確朗讀文字而設計，並能細緻控制風格與聲音，適用於旁白、有聲書與語音代理程式回應等情境。若是具備音訊輸入與輸出的互動式即時對話，請改用 [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt)。

如果您使用的是早期的 Gemini TTS 模型（例如 `gemini-3.1-flash-tts-preview`），請參閱[遷移指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/migration-guide.md.txt)。

如需在不撰寫程式碼的情況下試用單一講者語音生成，請在 Agent Studio 中開啟 Gemini 3.8 Flash TTS：

[在 Agent Studio 中試用 Gemini 3.8 TTS](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3.8-flash-tts)

## 支援的模型

| 模型 | 單一講者 | 多講者 | 串流 | [語音設計](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt)（預覽版） | [語音重混](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-remixing.md.txt)（預覽版） | [語音複製](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-replication.md.txt)（預覽版） |
|---|---|---|---|---|---|---|
| [Gemini 3.8 Flash TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts.md.txt)（`gemini-3.8-flash-tts`） | 是 | 是 | 是 | 是 | 是 | 是 |
| [Gemini 3.8 Flash-Lite TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts.md.txt)（`gemini-3.8-flash-lite-tts`） | 是 | 是 | 是 | 是 | 是 | 是 |
| [Gemini 3.1 Flash TTS Preview](https://docs.cloud.google.com/text-to-speech/docs/gemini-tts.md.txt#gemini-3-1-flash-tts-preview)（`gemini-3.1-flash-tts-preview`） | 是 | 是 | 是 | 否 | 否 | 否 |
| [Gemini 2.5 Pro TTS](https://docs.cloud.google.com/text-to-speech/docs/gemini-tts.md.txt#gemini-2-5-pro-tts)（`gemini-2.5-pro-tts`） | 是 | 是 | 是 | 否 | 否 | 否 |
| [Gemini 2.5 Flash TTS](https://docs.cloud.google.com/text-to-speech/docs/gemini-tts.md.txt#gemini-2-5-flash-tts)（`gemini-2.5-flash-tts`） | 是 | 是 | 是 | 否 | 否 | 否 |

本頁的範例與功能適用於 Gemini 3.8 TTS 模型。如需早期模型的資訊，請參閱 Google Cloud Text-to-Speech 文件中的 [Gemini-TTS](https://docs.cloud.google.com/text-to-speech/docs/gemini-tts.md.txt)。

### 何時使用哪個模型

兩個 Gemini 3.8 TTS 模型共用相同的請求結構定義與提示詞格式，因此只需變更模型 ID 即可在兩者之間切換：

- **使用 [Gemini 3.8 Flash TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts.md.txt)（`gemini-3.8-flash-tts`）**：當音響逼真度、細膩的演繹與表現力控制是首要考量時。此模型適合錄音室等級的創意工作、複雜的多講者對話、頻繁的發聲爆發音標籤、困難的發音、地區或少數方言，以及需要穩定語音與環境音的長篇旁白。
- **使用 [Gemini 3.8 Flash-Lite TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts.md.txt)（`gemini-3.8-flash-lite-tts`）**：適合快速、具成本效益的正式環境工作負載。它是 `gemini-3.1-flash-tts-preview` 的建議替代模型，適用於高流量批次生產、對話式語音代理程式管線、朗讀功能、語音複製，以及主要語言的日常單一講者語音。

## 開始之前

1. [設定專案並啟用 Gemini Enterprise API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start.md.txt)。
2. 為您的開發環境[設定應用程式預設憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/gcp-auth.md.txt)。
3. 若要使用 Python 範例，請安裝 2.33.0 以上版本的 [Google Gen AI SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/libraries.md.txt)：

   ```bash
   pip install --upgrade "google-genai>=2.33.0"
   ```

### 可用位置與區域端點

Gemini 3.8 TTS 模型可在 `global` 位置，以及 `us` 與 `eu` 多區域位置使用：

| 位置 | 位置參數 | 端點 |
|---|---|---|
| 全球 | `global` | `https://aiplatform.googleapis.com` |
| 美國（多區域） | `us` | `https://aiplatform.us.rep.googleapis.com` |
| 歐盟（多區域） | `eu` | `https://aiplatform.eu.rep.googleapis.com` |

若要縮短串流請求的首段音訊延遲 (TTFA)，請使用 `us` 或 `eu` 多區域端點，而非 `global` 端點。`global` 端點會將請求路由至全球各區域，可能增加第一個音訊區塊送達前的網路延遲。

> [!NOTE]
> **注意：** 使用者自有的自訂語音（以語音設計、語音重混或語音複製建立的語音）僅可在 `global` 位置使用。

若要將請求導向區域端點，請在 SDK 中初始化用戶端時設定 `location="us"`（或 `location="eu"`），或將請求傳送至對應的多區域主機名稱（`https://aiplatform.us.rep.googleapis.com` 或 `https://aiplatform.eu.rep.googleapis.com`），並在 REST URL 中使用相符的位置路徑：

### Python

```python
from google import genai

# Set location to 'us' or 'eu' for multi-region routing (or 'global' for global)
client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="us",
)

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

with open("out.wav", "wb") as f:
    f.write(response.candidates[0].content.parts[0].inline_data.data)
```

### REST

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://aiplatform.us.rep.googleapis.com/v1/projects/PROJECT_ID/locations/us/publishers/google/models/gemini-3.8-flash-tts:generateContent \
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

## 單一講者 TTS

若要將文字轉換為單一講者音訊，請在 `parts[].text` 中傳遞逐字稿，在 `parts[].speech_metadata` 中加入選用的回合層級風格，並在 `speechConfig.voiceConfig.voice` 中設定語音。`voice` 欄位接受[預建語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#prebuilt-voices)名稱、[擴充語音庫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#voice-library)語音 ID、[設計](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt)、[重混](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-remixing.md.txt)，或[複製](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-replication.md.txt)語音的 ID（`voice_...`），或選用的無狀態 `voicekey_...` 金鑰。

依預設，一元請求會傳回完整的 WAV 檔案（16 位元 PCM、24 kHz、單聲道），因此您可以將音訊位元組直接寫入 `.wav` 檔案。串流請求則傳回原始 PCM 區塊。如需詳細資訊與其他編碼，請參閱[音訊輸出格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#audio-output-formats)。

### 主控台

1. 在 Agent Studio 中開啟 [Gemini 3.8 Flash TTS](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3.8-flash-tts) 或 [Gemini 3.8 Flash-Lite TTS](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3.8-flash-lite-tts)。
2. 在設定面板中，選擇預建的**語音**、**語言**（或保留**自動偵測**），以及選用的**風格**描述（例如 `cheerful and friendly`）。
3. 在提示詞框中輸入要朗讀的逐字稿並提交，即可生成、播放或下載 WAV 音訊。按一下**取得程式碼**，即可將請求匯出為 Python、JavaScript 或 curl。

> [!NOTE]
> **注意：** 多講者對話、串流音訊區塊與自訂語音（`voice_...` 與 `voicekey_...`）需透過 API 或 SDK 設定。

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

## 單一講者串流 TTS

若要在模型仍在合成音訊時就接收音訊，請使用 `streamGenerateContent` 方法。串流回應會傳回無標頭的原始 16 位元 PCM 區塊（24 kHz、單聲道），因此您可以將每個區塊在送達時傳遞給播放器、socket 或其他音訊管線。在下列 Python 範例中，`emit_audio` 函式即代表該目的地。

若要降低 TTFA，請將串流請求傳送至 `us` 或 `eu` [多區域端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#regional-endpoints)，而非 `global` 端點（除非您的請求使用自訂語音，這種情況必須使用 `global`）。

### Python

```python
from google import genai

# Use 'us' or 'eu' for lower TTFA on streaming requests (or 'global' for custom voices)
client = genai.Client(enterprise=True, project="PROJECT_ID", location="us")

def emit_audio(pcm: bytes) -> None:
    """Sends a chunk of raw 16-bit PCM audio (24 kHz, mono) downstream."""
    # Replace with your audio destination, such as a player, a WebSocket,
    # or a telephony stream.
    print(f"Received {len(pcm)} bytes of audio")

response_stream = client.models.generate_content_stream(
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

for chunk in response_stream:
    if not chunk.candidates or not chunk.candidates[0].content:
        continue
    for part in chunk.candidates[0].content.parts or []:
        if part.inline_data and part.inline_data.data:
            emit_audio(part.inline_data.data)
```

### REST

```bash
curl -N -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.us.rep.googleapis.com/v1/projects/PROJECT_ID/locations/us/publishers/google/models/gemini-3.8-flash-lite-tts:streamGenerateContent?alt=sse" \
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
  }' | sed -n 's/^data: //p' \
    | jq -r '.candidates[0].content.parts[0].inlineData.data // empty' \
    | while read -r chunk; do echo "$chunk" | base64 --decode; done > streamed.pcm
```

`streamed.pcm` 檔案包含 24 kHz、單聲道的原始 16 位元 PCM 音訊。

## 多講者 TTS

若是兩位講者之間的對話，請在 `speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs` 中設定兩位講者。接著將每個回合以獨立的 `part` 傳遞，在每個回合上將 `speech_metadata.speaker` 設為已設定的講者名稱之一，並加入選用的回合層級 `style`。

多講者請求必須正好有兩位講者。

### Python

```python
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

response = client.models.generate_content(
    model="gemini-3.8-flash-tts",
    contents=[{
        "role": "user",
        "parts": [
            {
                "text": "How's it going today, Jane?",
                "speech_metadata": {"speaker": "Joe", "style": "cheerful and friendly"},
            },
            {
                "text": "Not too bad, how about you? Ready to test these new voices?",
                "speech_metadata": {"speaker": "Jane", "style": "calm and relaxed"},
            },
        ],
    }],
    config={
        "response_modalities": ["AUDIO"],
        "speech_config": {
            "multi_speaker_voice_config": {
                "speaker_voice_configs": [
                    {"speaker": "Joe", "voice_config": {"voice": "Puck"}},
                    {"speaker": "Jane", "voice_config": {"voice": "Kore"}},
                ]
            }
        },
    },
)

with open("dialogue.wav", "wb") as f:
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
      "parts": [
        {
          "text": "How'\''s it going today, Jane?",
          "speechMetadata": {"speaker": "Joe", "style": "cheerful and friendly"}
        },
        {
          "text": "Not too bad, how about you? Ready to test these new voices?",
          "speechMetadata": {"speaker": "Jane", "style": "calm and relaxed"}
        }
      ]
    }],
    "generationConfig": {
      "responseModalities": ["AUDIO"],
      "speechConfig": {
        "multiSpeakerVoiceConfig": {
          "speakerVoiceConfigs": [
            {"speaker": "Joe", "voiceConfig": {"voice": "Puck"}},
            {"speaker": "Jane", "voiceConfig": {"voice": "Kore"}}
          ]
        }
      }
    }
  }' | jq -r '.candidates[0].content.parts[0].inlineData.data' | base64 --decode > dialogue.wav
```

## 多講者串流 TTS

多講者請求也支援串流。請使用與[多講者 TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#multi-speaker)相同的請求搭配 `streamGenerateContent` 方法，並使用 `us` 或 `eu` [多區域端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#regional-endpoints)以降低 TTFA。

### Python

```python
from google import genai

# Use 'us' or 'eu' for lower TTFA on streaming requests
client = genai.Client(enterprise=True, project="PROJECT_ID", location="us")

def emit_audio(pcm: bytes) -> None:
    """Sends a chunk of raw 16-bit PCM audio (24 kHz, mono) downstream."""
    # Replace with your audio destination, such as a player, a WebSocket,
    # or a telephony stream.
    print(f"Received {len(pcm)} bytes of audio")

response_stream = client.models.generate_content_stream(
    model="gemini-3.8-flash-tts",
    contents=[{
        "role": "user",
        "parts": [
            {
                "text": "How's it going today, Jane?",
                "speech_metadata": {"speaker": "Joe", "style": "cheerful and friendly"},
            },
            {
                "text": "Not too bad, how about you? Ready to test these new voices?",
                "speech_metadata": {"speaker": "Jane", "style": "calm and relaxed"},
            },
        ],
    }],
    config={
        "response_modalities": ["AUDIO"],
        "speech_config": {
            "multi_speaker_voice_config": {
                "speaker_voice_configs": [
                    {"speaker": "Joe", "voice_config": {"voice": "Puck"}},
                    {"speaker": "Jane", "voice_config": {"voice": "Kore"}},
                ]
            }
        },
    },
)

for chunk in response_stream:
    if not chunk.candidates or not chunk.candidates[0].content:
        continue
    for part in chunk.candidates[0].content.parts or []:
        if part.inline_data and part.inline_data.data:
            emit_audio(part.inline_data.data)
```

### REST

```bash
curl -N -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.us.rep.googleapis.com/v1/projects/PROJECT_ID/locations/us/publishers/google/models/gemini-3.8-flash-tts:streamGenerateContent?alt=sse" \
  -d '{
    "contents": [{
      "role": "user",
      "parts": [
        {
          "text": "How'\''s it going today, Jane?",
          "speechMetadata": {"speaker": "Joe", "style": "cheerful and friendly"}
        },
        {
          "text": "Not too bad, how about you? Ready to test these new voices?",
          "speechMetadata": {"speaker": "Jane", "style": "calm and relaxed"}
        }
      ]
    }],
    "generationConfig": {
      "responseModalities": ["AUDIO"],
      "speechConfig": {
        "multiSpeakerVoiceConfig": {
          "speakerVoiceConfigs": [
            {"speaker": "Joe", "voiceConfig": {"voice": "Puck"}},
            {"speaker": "Jane", "voiceConfig": {"voice": "Kore"}}
          ]
        }
      }
    }
  }' | sed -n 's/^data: //p' \
    | jq -r '.candidates[0].content.parts[0].inlineData.data // empty' \
    | while read -r chunk; do echo "$chunk" | base64 --decode; done > dialogue_streamed.pcm
```

`dialogue_streamed.pcm` 檔案包含 24 kHz、單聲道的原始 16 位元 PCM 音訊。

## 以中繼資料與標籤控制語音風格

Gemini 3.8 TTS 模型會將 `text` 欄位視為逐字稿。寫入文字中的指示（例如 `"Say cheerfully: Hello!"` 或 `"Speaker 1: Hello!"`）可能會被朗讀出來。若要控制表達方式，請依範圍拆分您的指示：

- **持續性的回合層級表達方式（`speech_metadata.style`）**：將適用於整個回合的情緒、表達風格、韻律、節奏與音量放在 `speech_metadata.style` 中。例如 `"style": "whispered urgently"`、`"style": "out of breath"` 或 `"style": "warm and enthusiastic"`。
- **特定時間點的事件（行內標籤）**：將瞬間的非語音發聲與停頓以角括號寫入逐字稿中。例如 `"Wait... <short pause> did you hear that? <sigh>"` 或 `"Excuse me <cough> as I was saying..."`。

如需更多指引，請參閱[提示詞指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/prompting-guide.md.txt)。

## 語音選項

Gemini 3.8 TTS 模型支援五種選取或建立語音的方式：

1. **[預建語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#prebuilt-voices)**：30 個精心挑選的語音。
2. **[擴充語音庫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#voice-library)**：超過 2,000 個精心挑選的預設語音，涵蓋多種語言、地區口音與角色形象。
3. **[語音設計](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt)**（預覽版）：透過 Voices API 的 `create` 方法（Google Gen AI SDK 中的 `client.voices.create()`，或 `POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/voices`），以自然語言描述建立自訂語音。將 `type` 設為 `VOICE_TYPE_PROMPTED`，並將 `store` 設為 `true`。回應會傳回已儲存的 `voice_...` ID 與該語音的範例。
4. **[語音重混](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-remixing.md.txt)**（預覽版）：使用相同的 `create` 方法，編輯現有語音以建立新的自訂語音。將 `type` 設為 `VOICE_TYPE_PROMPTED`、`store` 設為 `true`、`prompted.base_voice` 設為預建語音、擴充語音庫語音、設計語音或重混語音，並將 `prompted.input` 設為變更內容的描述。回應會傳回新的已儲存 `voice_...` ID 與該語音的範例。
5. **[語音複製](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-replication.md.txt)**（預覽版）：使用相同的 `create` 方法，根據參考音訊與同意音訊複製講者的語音。將 `type` 設為 `VOICE_TYPE_REPLICATED`。當 `store: true` 時，回應會傳回已儲存的 `voice_...` ID；當 `store: false` 時，則傳回無狀態的 `voicekey_...` 金鑰。

### 自訂語音的限制與 TTL

| 語音類型 | 儲存模式 | 管理方式 | 到期 |
|---|---|---|---|
| **已儲存語音**（`voice_...`，設計、重混或複製） | `store: true` | Voices API 的 `list`、`get` 與 `delete` 方法 | **最後使用後 1 年** |
| **語音複製金鑰**（`voicekey_...`） | `store: false` | 由您的應用程式管理。Google 不會保留該金鑰。 | **建立後 7 天** |

使用已儲存語音生成語音，或將其作為重混的基礎語音，會重新起算其一年保留期，因此經常使用的語音不會到期。語音建立請求受每專案每分鐘配額限制。若超過限制，`create` 方法會傳回 `RESOURCE_EXHAUSTED` 錯誤。如需更多資訊，請參閱[配額與系統限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt)。

### 資料儲存與保留

Google 會將您在建立已儲存語音時提供的輸入，連同由其衍生的語音成品，儲存並關聯至建立該語音的 Google Cloud 專案。

當您根據講者的錄音建立*複製語音*時，會儲存下列內容：

- **參考音訊**：被複製語音之講者的聲音範例。
- **同意音訊**：講者朗讀必要同意聲明的錄音。

當您使用提示詞中的文字描述建立*設計語音*時，會儲存下列內容：

- 您撰寫來描述語音的文字提示詞。
- 模型根據該提示詞生成的語音音訊，作為該語音的參考。

當您根據基礎語音與文字提示詞建立*重混語音*時，會儲存下列內容：

- 您撰寫來描述變更內容的文字提示詞。
- 模型根據基礎語音與該提示詞生成的語音音訊，作為該語音的參考。

設計或重混語音沒有同意音訊，因為它是根據描述生成，而非根據真人的錄音。

儲存語音輸入是為了讓您的語音在模型更新後仍能持續運作。當底層模型更新時，語音成品會根據已儲存的輸入重新生成。如果某個語音找不到已儲存的輸入，其成品便無法重新生成，該語音將在模型更新後停止運作。屆時您必須重新建立該語音。

已儲存的輸入僅用於在模型更新時重新生成語音。這些輸入在靜態儲存時會加密，並與建立該語音的專案隔離。

#### 保留期

語音及所有相關的已儲存資料，自您最後一次使用該語音合成語音起，最多保留一年（365 天）。保留期自您建立語音時開始起算，並在您每次傳送使用該語音的合成請求，或將該語音作為重混的基礎語音時重新起算。如果某個語音 365 天未使用，該語音、其已儲存的輸入與其衍生成品將被刪除。

#### 由客戶刪除

您可以隨時使用 Voices API 的 [`delete` 方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt#manage)刪除語音。刪除語音會一併刪除其已儲存的輸入與衍生成品。刪除擁有該語音的 Google Cloud 專案也會將其刪除，並遵循標準的專案刪除程序。

### 預建語音

下列清單顯示每個預建語音的名稱與其特色：

- **Achernar**：柔和
- **Achird**：友善
- **Algenib**：粗礪
- **Algieba**：平滑
- **Alnilam**：堅定
- **Aoede**：輕快
- **Autonoe**：明亮
- **Callirrhoe**：隨和
- **Charon**：資訊豐富
- **Despina**：平滑
- **Enceladus**：氣聲
- **Erinome**：清晰
- **Fenrir**：易激動
- **Gacrux**：成熟
- **Iapetus**：清晰
- **Kore**：堅定
- **Laomedeia**：歡快
- **Leda**：年輕
- **Orus**：堅定
- **Puck**：歡快
- **Pulcherrima**：直接
- **Rasalgethi**：資訊豐富
- **Sadachbia**：活潑
- **Sadaltager**：博學
- **Schedar**：平穩
- **Sulafat**：溫暖
- **Umbriel**：隨和
- **Vindemiatrix**：溫柔
- **Zephyr**：明亮
- **Zubenelgenubi**：隨性

### 擴充語音庫

除了 30 個預建語音之外，擴充語音庫還提供超過 2,000 個精心挑選的預設語音，涵蓋多種語言、地區口音、角色形象與使用情境，例如有聲書、對話式代理程式與新聞。若要使用語音庫中的語音，請將其 ID 傳遞至 `speechConfig.voiceConfig.voice`，方式與傳遞預建語音名稱相同。

若要瀏覽語音庫，請呼叫 Voices API 的 `list` 方法（`ListVoices`）。它會先傳回儲存在您專案中的自訂語音，接著是預建語音與擴充語音庫語音。每個語音庫語音都包含其 `id` 以及中繼資料，例如 `language_code`、`accent`、`gender`、`pitch`、`persona` 與 `description`。若要縮小結果範圍，請使用下列篩選條件：

- `type`：語音來源：預建與語音庫語音為 `prebuilt`，設計與重混語音為 `prompted`，複製語音為 `replicated`。如果您傳遞多個值，該方法會傳回符合其中任一值的語音。
- `search`：要比對的文字，不區分大小寫，會與每個語音的顯示名稱與描述比對。

下列範例在語音庫中搜尋旁白語音：

### Python

```python
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

response = client.voices.list(type_=["prebuilt"], search="narrator", page_size=50)
for voice in response.voices or []:
    print(voice.id, voice.language_code, voice.gender, voice.description)
```

### REST

```bash
curl -G \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/voices \
  --data-urlencode "type=prebuilt" \
  --data-urlencode "search=narrator" \
  --data-urlencode "pageSize=50"
```

`list` 方法每頁最多傳回 50 個語音。若要取得下一頁，請將回應中的 `next_page_token` 值作為 `page_token` 參數傳遞。

> [!NOTE]
> **注意：** `list` 方法不支援依其他語音中繼資料（例如 `language_code` 或 `gender`）篩選。設定這些篩選條件的請求會以 `INVALID_ARGUMENT` 錯誤失敗。

## 音訊輸出格式

預設的音訊編碼取決於所使用的方法：

- **一元請求（`generateContent`）**會傳回帶有 RIFF 標頭的完整 WAV 檔案（`audio/wav`）：16 位元 PCM、24 kHz、單聲道。
- **串流請求（`streamGenerateContent`）**會傳回無標頭的原始 16 位元有符號小端序 PCM 區塊（`audio/l16`），24 kHz、單聲道。

若要請求不同的編碼，請將 `generationConfig.responseFormat` 設為某個音訊格式。Gemini 3.8 TTS 模型支援下列 `mimeType` 值：

| `mimeType` 值 | 格式 | 說明 |
|---|---|---|
| `AUDIO_WAV`（*一元請求預設*） | WAV（`audio/wav`） | 帶有 RIFF 標頭的完整 WAV 檔案（16 位元 PCM、24 kHz、單聲道）。 |
| `AUDIO_L16`（*串流請求預設*） | 線性 PCM（`audio/l16`） | 無標頭的原始 16 位元有符號小端序 PCM。適用於串流、自訂音訊管線，或串接多回合音訊片段。 |
| `AUDIO_MULAW` | μ-law（`audio/mulaw`） | G.711 μ-law 壓擴音訊（8 kHz、單聲道），常用於北美與日本的電話系統。 |
| `AUDIO_ALAW` | A-law（`audio/alaw`） | G.711 A-law 壓擴音訊（8 kHz、單聲道），常用於歐洲與國際電話系統。 |

模型會忽略 `sampleRate` 欄位。無論回應 `mimeType` 中指定的速率為何，線性 PCM 與 WAV 輸出皆為 24 kHz，μ-law 與 A-law 輸出皆為 8 kHz。如果您的管線需要不同的取樣率，請在用戶端重新取樣輸出。

下列範例為電話管線請求 μ-law 輸出。Google Gen AI SDK for Python 未在 `GenerateContentConfig` 中公開 `responseFormat`，因此 Python 範例透過 `http_options.extra_body` 在請求主體中傳遞它。

### Python

```python
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

response = client.models.generate_content(
    model="gemini-3.8-flash-tts",
    contents=[{"role": "user", "parts": [{"text": "Have a wonderful day!"}]}],
    config={
        "response_modalities": ["AUDIO"],
        "speech_config": {"voice_config": {"voice": "Kore"}},
        "http_options": {
            "extra_body": {
                "generationConfig": {
                    "responseFormat": [{"audio": {"mimeType": "AUDIO_MULAW"}}]
                }
            }
        },
    },
)

# The response is headerless μ-law audio at 8 kHz, mono.
with open("out.mulaw", "wb") as f:
    f.write(response.candidates[0].content.parts[0].inline_data.data)
```

### REST

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.8-flash-tts:generateContent \
  -d '{
    "contents": [{"role": "user", "parts": [{"text": "Have a wonderful day!"}]}],
    "generationConfig": {
      "responseModalities": ["AUDIO"],
      "responseFormat": [{"audio": {"mimeType": "AUDIO_MULAW"}}],
      "speechConfig": {
        "voiceConfig": {"voice": "Kore"}
      }
    }
  }' | jq -r '.candidates[0].content.parts[0].inlineData.data' | base64 --decode > out.mulaw
```

## 支援的語言

Gemini 3.8 TTS 模型會自動偵測輸入語言。Gemini 3.8 Flash TTS 支援 132 種語言，Gemini 3.8 Flash-Lite TTS 支援 103 種語言：

| 語言 | Gemini 3.8 Flash TTS | Gemini 3.8 Flash-Lite TTS |
|---|---|---|
| Acehnese (Arab script) | 是 | Yes |
| Afrikaans | 是 | Yes |
| Akan | 是 | Yes |
| Amharic | 是 | Yes |
| Armenian | 是 | Yes |
| Assamese | 是 | Yes |
| Awadhi | 是 | Yes |
| Balinese | 是 | Yes |
| Bangla | 是 | Yes |
| Banjar (Arab script) | 是 | 否 |
| Banjar (Latn script) | 是 | Yes |
| Bashkir | 是 | 否 |
| Basque | 是 | Yes |
| Belarusian | 是 | Yes |
| Bemba | 是 | 否 |
| Bhojpuri | 是 | Yes |
| Bosnian | 是 | Yes |
| Buginese | 是 | Yes |
| Bulgarian | 是 | Yes |
| Burmese | 是 | 否 |
| Cantonese | 是 | Yes |
| Catalan | 是 | Yes |
| Cebuano | 是 | Yes |
| Central Kurdish | 是 | Yes |
| Chhattisgarhi | 是 | Yes |
| Chinese (Hans script) | 是 | Yes |
| Chinese (Hant script) | 是 | Yes |
| Crimean Tatar | 是 | 否 |
| Croatian | 是 | Yes |
| Czech | 是 | Yes |
| Danish | 是 | Yes |
| Dutch | 是 | Yes |
| Dyula | 是 | 否 |
| Dzongkha | 是 | 否 |
| Egyptian Arabic | 是 | Yes |
| English | 是 | Yes |
| Estonian | 是 | Yes |
| Filipino | 是 | Yes |
| Finnish | 是 | 否 |
| French | 是 | Yes |
| Galician | 是 | Yes |
| Ganda | 是 | Yes |
| Georgian | 是 | Yes |
| German | 是 | Yes |
| Greek | 是 | Yes |
| Guarani | 是 | 否 |
| Gujarati | 是 | Yes |
| Haitian Creole | 是 | Yes |
| Halh Mongolian | 是 | Yes |
| Hausa | 是 | Yes |
| Hebrew | 是 | Yes |
| Hindi | 是 | Yes |
| Hungarian | 是 | Yes |
| Icelandic | 是 | Yes |
| Igbo | 是 | 否 |
| Iloko | 是 | Yes |
| Indonesian | 是 | Yes |
| Iranian Persian | 是 | Yes |
| Italian | 是 | Yes |
| Japanese | 是 | Yes |
| Javanese | 是 | Yes |
| Kabyle | 是 | 否 |
| Kamba | 是 | Yes |
| Kannada | 是 | Yes |
| Kashmiri (Arab script) | 是 | Yes |
| Kashmiri (Deva script) | 是 | Yes |
| Kazakh | 是 | Yes |
| Khmer | 是 | Yes |
| Kikuyu | 是 | Yes |
| Kinyarwanda | 是 | Yes |
| Kongo | 是 | Yes |
| Korean | 是 | Yes |
| Kyrgyz | 是 | Yes |
| Lao | 是 | Yes |
| Latgalian | 是 | 否 |
| Lingala | 是 | Yes |
| Lithuanian | 是 | 否 |
| Luxembourgish | 是 | 否 |
| Macedonian | 是 | Yes |
| Magahi | 是 | Yes |
| Maithili | 是 | Yes |
| Malayalam | 是 | Yes |
| Maltese | 是 | Yes |
| Manipuri | 是 | Yes |
| Marathi | 是 | Yes |
| Minangkabau (Arab script) | 是 | Yes |
| Minangkabau (Latn script) | 是 | 否 |
| Mizo | 是 | Yes |
| Nepali (individual language) | 是 | Yes |
| Nigerian Fulfulde | 是 | Yes |
| North Azerbaijani | 是 | Yes |
| Northern Sotho | 是 | Yes |
| Northern Uzbek | 是 | Yes |
| Norwegian Bokmål | 是 | Yes |
| Norwegian Nynorsk | 是 | Yes |
| Nyanja | 是 | Yes |
| Occitan | 是 | 否 |
| Odia (individual language) | 是 | Yes |
| Pangasinan | 是 | 否 |
| Persian (Afghanistan) | 是 | Yes |
| Polish | 是 | Yes |
| Portuguese | 是 | Yes |
| Punjabi | 是 | Yes |
| Romanian | 是 | Yes |
| Russian | 是 | Yes |
| Santali | 是 | Yes |
| Serbian | 是 | Yes |
| Sindhi | 是 | 否 |
| Sinhala | 是 | Yes |
| Slovak | 是 | Yes |
| Slovenian | 是 | 否 |
| Somali | 是 | 否 |
| South Azerbaijani | 是 | Yes |
| Southern Pashto | 是 | Yes |
| Southern Sotho | 是 | 否 |
| Spanish | 是 | Yes |
| Standard Arabic (Arab script) | 是 | Yes |
| Standard Arabic (Latn script) | 是 | Yes |
| Standard Latvian | 是 | Yes |
| Standard Malay | 是 | Yes |
| Swahili (individual language) | 是 | 否 |
| Swati | 是 | 否 |
| Swedish | 是 | 否 |
| Tajik | 是 | 否 |
| Tamil | 是 | Yes |
| Telugu | 是 | Yes |
| Thai | 是 | 否 |
| Tigrinya | 是 | 否 |
| Tosk Albanian | 是 | 否 |
| Turkish | 是 | Yes |
| Uyghur | 是 | 否 |
| Vietnamese | 是 | Yes |

## 限制

- TTS 模型僅接受文字輸入，並僅傳回音訊輸出。
- 多講者請求必須正好有兩位講者。若要在多角色對話中結合設計（`voice_...`）或複製（`voice_...` 或 `voicekey_...`）語音，或使用兩位以上的講者，請逐一合成每位講者的回合，再將音訊串接起來。請為每個回合請求 `AUDIO_L16` 輸出，或在串接片段前，先從每個片段移除 WAV 標頭。
- 這些模型可在 `global`、`us` 與 `eu` 位置使用。
- 使用者自有的自訂語音（以語音設計或語音複製建立的語音）僅可在 `global` 位置使用。
- 不支援系統指令。
- 您無法設定輸出取樣率。不支援 MP3 與 Ogg Opus 輸出。

## 後續步驟

- 在[提示詞指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/prompting-guide.md.txt)中瞭解如何指示風格、節奏與語音聲音。
- 以[語音設計](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt)（預覽版）根據文字描述建立自訂語音。
- 以[語音複製](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-replication.md.txt)（預覽版）複製講者的語音。
- 在 [Gemini 3.8 Flash TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts.md.txt) 與 [Gemini 3.8 Flash-Lite TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts.md.txt) 模型頁面查看模型規格。
