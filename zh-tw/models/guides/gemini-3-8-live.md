---
title: "Gemini 3.8 Live"
original_title: "Gemini 3.8 Live"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-3-8-live"
lastmod: "2026-12-04T03:07:48+00:00"
---

**Gemini 3.8 Live** 是專為低延遲雙向語音與影片互動，以及面對面 Live Avatar 合成所打造的即時對話模型。3.8 Live 專為連續對話工作流程設計，提供預設啟用的情感對話、主動音訊篩選、自動取消的阻擋工具，以及動態多語言切換。

本文件涵蓋下列主題：

- 3.8 Live 在 Gemini 模型系列中的定位。
- 3.8 Live 的主要功能。
- 與 Google Gen AI SDK 的整合。
- 必要的 API 規則與慣例。
- 從先前的 Gemini Live API 模型遷移。

## 在 Gemini 系列中的角色

3.8 Live 專為**即時串流互動**設計。它透過雙向 WebSocket 運作，以低於一秒的延遲處理語音、即時攝影機畫面與螢幕廣播，同時產生 24 kHz 音訊與同步的 24 FPS 影片虛擬人偶。

### 模型規格與比較

下表比較 3.8 Live 與先前 Gemini Live API 模型的規格：

| 屬性 | Gemini 3.8 Live | Gemini 2.5 Flash Live API Native Audio（GA 基準） |
|---|---|---|
| **Model ID** | `gemini-3.8-live` | `gemini-live-2.5-flash-native-audio` |
| **推出階段** | 正式推出（GA） | 正式推出（GA） |
| **輸入模態** | 音訊（16 kHz PCM）、影片（1 FPS JPEG）、文字 | 音訊（16 kHz PCM）、影片（1 FPS JPEG）、文字 |
| **輸出模態** | 音訊（24 kHz PCM）與影片（24 FPS MP4 Live Avatar）。如要取得文字轉錄稿，請在工作階段設定中加入 `output_audio_transcription`。`response_modalities` 不接受 `TEXT`。 | 音訊（24 kHz PCM）。如要取得文字轉錄稿，請在工作階段設定中加入 `output_audio_transcription`。`response_modalities` 不接受 `TEXT`。 |
| **Live Avatar 合成** | 24 FPS 同步影片輸出 | 不支援 |
| **情感對話** | 預設啟用 | 需要明確設定 |
| **主動音訊** | 預設啟用 | 需要明確設定 |
| **函式呼叫執行** | 非同步非阻擋，以及自動取消的阻擋（`behavior="BLOCKING"`） | 非同步與同步 |
| **插話處理** | 禮貌插話降級（使用者說話時等待） | 立即插話（可能與使用者音訊重疊） |
| **語言支援** | 在支援的語言之間動態進行串流中切換 | 支援的語言 |
| **領域偏置** | 在 `AudioTranscriptionConfig` 中支援 `custom_vocabulary` | 標準基準轉錄 |
| **視覺 token 控制** | 可設定的 `media_resolution`（`LOW`、`MEDIUM`、`HIGH`） | 固定的每畫格 token 預算 |

### 何時使用 Gemini 3.8 Live

在下列情境中使用 3.8 Live：

- 您需要低對話延遲、自然的輪流發言，以及使用者插話（barge-in）時快速恢復。
- 您的應用程式會呼叫外部工具，且需要非阻擋執行，讓音訊輸出在後端系統處理請求時持續進行。
- 您想要呈現會說話的數位虛擬人偶，具備同步的臉部動畫與 24 FPS 的唇形同步，且無需外部呈現管線。
- 您的使用者以多種語言交談，需要在支援的語言之間進行串流中的語言偵測與切換。
- 您需要針對技術術語、SKU 或品牌名稱進行領域特定的詞彙偏置。

如需完整規格與配額限制，請參閱 [3.8 Live 模型頁面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live)。

## Gemini 3.8 Live 的主要功能

3.8 Live 引入下列功能：

- **24 FPS Live Avatar 影片合成**：3.8 Live 直接從模型輸出產生同步的 24 FPS MP4 影片串流（`response_modalities=["VIDEO"]`）。產生的臉部表情與嘴唇動作會即時與合成語音對齊。

  您可以使用預建的現成虛擬人偶，或提供自訂參照圖片，來建立數位禮賓人員、客戶服務代理、虛擬家教或互動角色。設定詳情請參閱[設定即時虛擬人偶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-live-avatars)。
- **預設啟用的情感對話與主動音訊**：

  - **情感對話**：在 3.8 Live 中預設啟用。模型會處理使用者音訊輸入中的聲音韻律、聲音線索、停頓與語音語調，以調整聲音語氣與對話節奏。
  - **主動音訊**：在 3.8 Live 中預設啟用。模型會篩選環境噪音與背景語音，僅在使用者對其說話時才產生音訊回應。
- **非同步與自動取消的阻擋函式呼叫**：3.8 Live 提供專為即時語音設計的工具呼叫行為：

  - **非阻擋的非同步執行**：當模型產生工具呼叫時，音訊工作階段會保持作用中，讓代理可以串流對話確認訊息（*「讓我為您查詢您的帳戶詳情……」*），並在您的用戶端應用程式呼叫後端 API 時處理後續輸入。
  - **自動取消的阻擋呼叫（`behavior="BLOCKING"`）**：當函式宣告設定 `behavior="BLOCKING"` 時，產生會暫停，直到工具回應到達為止。如果阻擋呼叫執行期間有新的使用者輸入到達，Gemini Live API 伺服器會取消待處理的呼叫。
  - **禮貌插話處理**：在先前的模型中，當使用者正在說話時傳回排程為 `scheduling="INTERRUPT"` 的工具回應，會與使用者音訊重疊。在 3.8 Live 中，伺服器會在使用者語音進行中時，將排程降級為 `WHEN_IDLE`，並在使用者說完話後播放回應。
- **動態多語言切換與自訂詞彙**：

  - **多語言支援**：在工作階段中途偵測並在支援的語言之間切換，無需重新啟動或重新設定連線。
  - **自訂詞彙偏置**：在 `AudioTranscriptionConfig` 中（透過 `input_audio_transcription`）使用 `custom_vocabulary`，接受領域特定的關鍵字、專有名詞、醫學術語與產品代碼，以提升轉錄準確度。
- **透過 `media_resolution` 控制的多模態視覺接地**：接受即時影片串流（1 FPS JPEG 畫格，建議解析度 `768x768`），並讓您設定 `media_resolution`（`MEDIA_RESOLUTION_LOW`、`MEDIA_RESOLUTION_MEDIUM`、`MEDIA_RESOLUTION_HIGH`），以平衡每畫格的 token 使用量與視覺細節。

## 快速入門

開始之前，請使用應用程式預設憑證（ADC）向 Google Cloud 進行驗證。

在下列程式碼範例中，請將 `PROJECT_ID` 替換為您的 Google Cloud 專案 ID。

### 安裝 SDK

安裝或更新 Google Gen AI SDK 與音訊相依性：

```bash
pip install --upgrade google-genai websockets numpy
```

### 以非同步工具呼叫啟動雙向工作階段

下列範例使用 `gemini-3.8-live` 建立即時工作階段，選取[預建語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-language-voice#voices-supported)（`Aoede`），設定自訂詞彙偏置，並執行非阻擋的非同步函式呼叫：

```python
import asyncio
from google import genai
from google.genai import types

PROJECT_ID = "PROJECT_ID"
LOCATION = "us-central1"
MODEL_ID = "gemini-3.8-live"

# Initialize the Gen AI client for enterprise.
client = genai.Client(enterprise=True, project=PROJECT_ID, location=LOCATION)

# Define a tool for asynchronous execution.
order_lookup_tool = types.FunctionDeclaration(
    name="lookup_order_status",
    description="Fetches real-time shipping status for a customer order ID.",
    parameters=types.Schema(
        type="OBJECT",
        properties={
            "order_id": types.Schema(
                type="STRING",
                description="The order ID, for example, ORD-8472",
            ),
        },
        required=["order_id"],
    ),
)

# Configure the live connection.
config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    system_instruction=types.Content(
        parts=[
            types.Part.from_text(
                text=(
                    "You are an enterprise concierge. When you call a tool, "
                    "briefly acknowledge the request and tell the user what you're doing. "
                    "If a tool returns no results, inform the user before trying again. "
                    "Never issue more than two consecutive tool calls without speaking."
                )
            )
        ]
    ),
    speech_config=types.SpeechConfig(
        voice_config=types.VoiceConfig(
            prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name="Aoede")
        ),
    ),
    input_audio_transcription=types.AudioTranscriptionConfig(
        custom_vocabulary=["ORD-8472", "Gemini Live", "Express Shipping"]
    ),
    output_audio_transcription=types.AudioTranscriptionConfig(),
    tools=[types.Tool(function_declarations=[order_lookup_tool])],
)

async def handle_tool_call(session, function_call):
    """Executes backend calls asynchronously without blocking incoming audio."""
    order_id = function_call.args.get("order_id", "")
    await asyncio.sleep(2.0)  # Simulate backend API latency.

    if not order_id.startswith("ORD-"):
        result = {
            "status": "invalid_argument",
            "retryable": False,
            "message": f"Order ID '{order_id}' is invalid. Ask the user to verify.",
        }
    else:
        result = {
            "status": "ok",
            "retryable": False,
            "order_id": order_id,
            "shipping_status": "Out for delivery by 4:00 PM",
        }

    # Send tool response matching the call ID.
    await session.send_tool_response(
        function_responses=[
            types.FunctionResponse(
                id=function_call.id,
                name=function_call.name,
                response=result,
            )
        ]
    )

async def main():
    async with client.aio.live.connect(model=MODEL_ID, config=config) as session:
        print(f"Connected to {MODEL_ID}")

        # Send initial text or stream 16 kHz PCM audio chunks.
        await session.send_realtime_input(
            text="Hi! Can you check the status of order ORD-8472?"
        )

        async for message in session.receive():
            # Handle asynchronous tool calls.
            if message.tool_call:
                for call in message.tool_call.function_calls:
                    asyncio.create_task(handle_tool_call(session, call))

            # Process audio output chunks and transcriptions.
            if message.server_content:
                if (
                    message.server_content.output_transcription
                    and message.server_content.output_transcription.text
                ):
                    print(
                        f"Agent: {message.server_content.output_transcription.text}",
                        end="",
                        flush=True,
                    )

if __name__ == "__main__":
    asyncio.run(main())
```

## 必要的 API 規則與慣例

使用 3.8 Live 建置時，請遵循下列 API 慣例：

- **資訊豐富的函式回應**：不要從工具處理常式傳回空字典（`{}`）或 `None`。當工具傳回錯誤或空酬載時，3.8 Live 可能會以修改過的引數產生重複的函式呼叫，除非回應包含狀態欄位。請在每個工具回應中傳回結構化欄位：
  - `status`：機器可讀的狀態字串，例如 `"ok"`、`"no_results"` 或 `"invalid_argument"`。
  - `retryable`：當重複呼叫會傳回相同結果時，設為 `false`。
  - `message` 或 `guidance`：指定要向使用者回報之狀態的文字。
- **提示詞層級的工具重試限制**：在您的 `system_instruction` 中包含重試限制。例如：*「如果工具呼叫沒有傳回結果，請通知使用者，而不是以參數變化反覆搜尋。絕對不要在不與使用者說話的情況下，連續進行超過兩次的工具呼叫。」*
- **嚴格的 `FunctionResponse` 比對**：
  - 每個 `FunctionResponse` 輪次都必須提供前一個 `FunctionCall` 的確切 `id`。
  - 直接在 `FunctionResponse.response` 中傳入回應物件。
- **串流音訊格式**：
  - 輸入音訊：16 kHz、16 位元、小端序、單聲道 PCM（`audio/pcm;rate=16000`），以 20 ms 至 100 ms 的區塊串流。
  - 輸出音訊：24 kHz 單聲道 PCM。
- **已移除的舊版參數**：不要在您的設定中傳入 `enable_affective_dialog` 或 `proactivity`；這些功能在 3.8 Live 中預設啟用。
- **植入對話記錄**：如果您使用 `send_client_content` 植入多輪記錄，請等到用戶端應用程式收到 `setup_complete` 伺服器畫格，並設定 `HistoryConfig(initial_history_in_client_content=True)`。

## 遷移至 Gemini 3.8 Live

如需從 `gemini-live-2.5-flash-native-audio` 遷移至 `gemini-3.8-live` 的詳細資訊，請參閱[從 Gemini 2.5 Flash Live API Native Audio 遷移至 Gemini 3.8 Live](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/migrate-from-gemini-2-5-to-gemini-3-8-live)。

## 開發人員檢查清單

部署您的應用程式之前，請驗證下列項目：目標模型 ID：`gemini-3.8-live` 傳回包含 `status`、`retryable` 與 `message` 欄位的結構化工具回應。在 `system_instruction` 中包含明確的重試政策，將連續工具呼叫上限設為兩次。移除舊版 `enable_affective_dialog` 與 `proactivity` 設定欄位。驗證音訊串流：16 kHz 單聲道 PCM 輸入與 24 kHz 輸出。使用 `AudioTranscriptionConfig` 中的 `custom_vocabulary` 加入領域特定的關鍵字與 SKU。

## 其他資源

如需詳細資訊，請參閱下列資源：

- [Gemini 3.8 Live 模型頁面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt)
- [設定語言與語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-language-voice.md.txt)
- [設定即時虛擬人偶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-live-avatars.md.txt)
- [Gemini Live API 最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/best-practices.md.txt)
- [從 Gemini 2.5 Flash Live API Native Audio 遷移至 Gemini 3.8 Live](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/migrate-from-gemini-2-5-to-gemini-3-8-live)
- [Gemini Live API Python 教學課程](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/multimodal-live-api/intro_multimodal_live_api.ipynb)
- [Live Avatar 簡介筆記本](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/multimodal-live-api/intro_live_avatar.ipynb)
- [Gemini Live API Service Skill](https://github.com/google/skills/blob/main/skills/cloud/gemini-live-api/SKILL.md)
