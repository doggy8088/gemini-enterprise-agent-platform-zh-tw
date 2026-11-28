---
title: "設定即時虛擬頭像"
original_title: "Configure Live Avatars"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-live-avatars"
lastmod: "2026-11-20T00:24:58+00:00"
---

本文件說明如何在 Gemini Live API 中設定即時虛擬頭像。即時虛擬頭像讓您能即時生成說話中的虛擬頭像視訊，並與 `gemini-3.8-live` 模型的合成語音回應同步。
您可以在 Google Cloud 控制台與 Gemini Live API 中，從多種內建虛擬頭像中挑選，並搭配支援的預建語音。
[影片](https://www.youtube.com/watch?v=oVG-5BF-dWo)

## 在 Google Cloud 控制台中設定即時虛擬頭像

請執行下列步驟：

1. 在 Google Cloud 控制台中，前往 **[Agent Platform \> Studio
   \> Stream
   realtime](https://console.cloud.google.com/agent-platform/studio/multimodal-live)** 頁面。

   [前往 Stream realtime](https://console.cloud.google.com/agent-platform/studio/multimodal-live)
2. 按一下 **Switch model**。

3. 從模型清單中選取 `gemini-3.8-live`。

4. 在主面板中選取 **Live Avatar**。

5. 從 **Avatar** 清單中選取一個虛擬頭像。

6. 從 **Voice** 清單中選取一個語音。

7. 選用：加入系統指令，引導模型的行為與輸出。

8. 選用：啟用相機輸入，與 Gemini Live API 分享視訊。

9. 在主面板中按一下 **Start Session**。

## 使用 API 設定即時虛擬頭像

請執行下列步驟：

1. 在 `generation_config` 中設定 `"response_modalities": ["VIDEO"]`。

2. 在 `avatar_config` 物件中，指定預建虛擬頭像的名稱。

3. 在 `speech_config` 物件中，指定預建語音。

### WebSocket 設定

WebSocket 連線是以標準 WebSocket 交握建立的。端點為區域端點，並使用 OAuth 2.0 bearer token 進行驗證。驗證 token 通常會放在 WebSocket 標頭中傳遞，例如
`Authorization: Bearer [TOKEN]`。

以下是一份 WebSocket 設定範例：

```python
import asyncio
import json
import websockets

# Replace PROJECT_ID and LOCATION with your Project ID and location.
PROJECT_ID = "PROJECT_ID"
LOCATION = "LOCATION"

# Authentication
token_list = !gcloud auth application-default print-access-token
ACCESS_TOKEN = token_list[0]

# Configuration
MODEL_ID = "gemini-3.8-live"
MODEL = f"projects/{PROJECT_ID}/locations/{LOCATION}/publishers/google/models/{MODEL_ID}"

config = {
    "response_modalities": ["VIDEO"],
    "speech_config": {
        "voice_config": {
            "prebuilt_voice_config": {
                "voice_name": "Puck",
            }
        }
    },
}

avatar_config = {
    "avatar_name": "Ben",
}

# Construct the WSS URL
HOST = f"{LOCATION}-aiplatform.googleapis.com"
URI = f"wss://{HOST}/ws/google.cloud.aiplatform.v1.LlmBidiService/BidiGenerateContent"

async def main():
    headers = {"Authorization": f"Bearer {ACCESS_TOKEN}"}

    async with websockets.connect(URI, additional_headers=headers) as ws:
        print("Session established.")

        # Send Setup (Handshake)
        await ws.send(json.dumps({
            "setup": {
                "model": MODEL,
                "generation_config": config,
                "avatar_config": avatar_config,
            }
        }))
        # Send and receive audio/video streams...

if __name__ == "__main__":
    asyncio.run(main())
```

### Python SDK 設定

下列範例示範如何使用 Google Gen AI SDK 設定即時虛擬頭像：

```python
from google import genai
from google.genai import types

client = genai.Client()

config = types.LiveConnectConfig(
    response_modalities=["VIDEO"],
    speech_config=types.SpeechConfig(
        voice_config=types.VoiceConfig(
            prebuilt_voice_config=types.PrebuiltVoiceConfig(
                voice_name="Puck",
            )
        )
    ),
    avatar_config=types.AvatarConfig(
        avatar_name="Ben",
    ),
    system_instruction=types.Content(
        parts=[types.Part.from_text(text="You are a helpful customer service assistant.")]
    ),
)

async with client.aio.live.connect(model="gemini-3.8-live", config=config) as session:
    # Interact with the live session...
    pass
```

## 使用自訂虛擬頭像

除了挑選預建虛擬頭像之外，您也可以提供一張臉部的參考圖片，Gemini Live API 會依據該肖像生成虛擬頭像視訊。
自訂虛擬頭像依每個工作階段，在 `avatar_config` 的 `customized_avatar` 欄位中設定。


> [!NOTE]
> 自訂虛擬頭像僅開放給特定客戶。如需申請存取權，請聯絡您的 Google Cloud 客戶團隊。您必須負責取得處理臉部及／或語音樣本所需的一切同意與權利。使用這項功能時，您必須遵守 [GenAI
> Prohibited Use Policy](https://policies.google.com/terms/generative-ai/use-policy)、[Google
> Cloud Acceptable Use Policy](https://cloud.google.com/terms/aup?e=48754805)，以及您存取及使用 Google Cloud 服務所依據的協議，包括 [Service Specific
> Terms](https://cloud.google.com/terms/service-terms) 第 32 條。

<br />

### 參考圖片需求

參考圖片必須符合下列規格：

- **圖片格式**：建議使用 PNG。PNG 採用無損壓縮，且 alpha 透明度可避免虛擬頭像在淺色與深色模式下出現明顯的方框邊緣。
- **色彩模式**：RGB。
- **圖片尺寸**：最小 704 x 1280 像素（直向）、最小 1280 x 704 像素（橫向）。
- **解析度**：720p 或更高。
- **長寬比**：標準為 9:16（直向）與 16:9（橫向）。
- **檔案大小**：小於 5 MB
- **品質**：不得有模糊或壓縮瑕疵。

為了獲得最佳效果，也請遵循下列構圖準則：

- **取景：** 使用半身照，讓頭部與肩膀佔畫面 60% 以上。裁掉下半身、手臂、雙手，以及任何手持物品，例如麥克風或手機。

- **背景：** 使用簡單、不雜亂的背景，不要有其他人或醒目的物品。

- **角度：** 正面面對相機，頭部保持水平，雙眼注視鏡頭。

- **表情：** 保持中性、放鬆的表情，不要微笑、眯眼或露出牙齒。

- **安全：** 不要使用未成年人、名人或冒犯性內容的圖片。

### 在 Google Cloud 控制台中設定自訂虛擬頭像

請執行下列步驟：

1. 在 Google Cloud 控制台中，前往 **[Agent Platform \> Studio
   \> Stream
   realtime](https://console.cloud.google.com/agent-platform/studio/multimodal-live)** 頁面。

   [Stream realtime](https://console.cloud.google.com/agent-platform/studio/multimodal-live)
2. 從模型清單中選取 `gemini-3.8-live`。

3. 在主面板中按一下 **Live Avatar**。

4. 在虛擬頭像選項下選取 Upload，上傳一張虛擬頭像圖片。

5. 按一下 **Start Session**，然後按一下 **Start conversation**。

### 使用 API 設定自訂虛擬頭像

在您透過 WebSocket 連線傳送的初始 `setup` 酬載中設定自訂虛擬頭像：

```python
import base64
import json
import websockets

# Load custom avatar image (PNG format, 704x1280 min)
with open("/path/to/your/sample_avatar.png", "rb") as f:
    avatar_b64 = base64.b64encode(f.read()).decode("utf-8")

GENERATION_CONFIG = {
    "response_modalities": ["VIDEO"],
}

# Setup avatar config with custom face image
AVATAR_CONFIG = {
    "customized_avatar": {
        "image_data": avatar_b64,
        "image_mime_type": "png",
    }
}

# Session setup message
SETUP_MESSAGE = {
    "setup": {
        "model": "gemini-3.8-live",
        "generation_config": GENERATION_CONFIG,
        "avatar_config": AVATAR_CONFIG,
        "system_instruction": {
            "parts": [{"text": "Your system instruction here"}]
        },
        "input_audio_transcription": {},
        "output_audio_transcription": {},
    }
}
```

前面的範例使用下列欄位：

| Field path | Type | Description |
|---|---|---|
| `generation_config.response_modalities` | `list[string]` | 必須設定為 `["VIDEO"]`，才能啟用虛擬頭像視訊輸出。 |
| `avatar_config.customized_avatar.image_data` | `string` | 以 Base64 編碼的圖片字串。 |
| `avatar_config.customized_avatar.image_mime_type` | `string` | 圖片 MIME 格式（`"png"`）。 |

您可以將自訂虛擬頭像與預建語音或[自訂
語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-language-voice#custom-voice)搭配使用。

## 可用的預建語音

您可以將預建虛擬頭像與 Gemini Live API 的 30 種預建 HD 語音任一種搭配使用。如需支援語音的詳細資訊，請參閱
[支援的語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-language-voice.md.txt#voices-supported)。

## 後續步驟

- [設定語言與語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-language-voice.md.txt)
- [啟動及管理即時工作階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session.md.txt)
- [傳送音訊與視訊串流](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/send-audio-video-streams.md.txt)
- [Gemini Live API 最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/best-practices.md.txt)
