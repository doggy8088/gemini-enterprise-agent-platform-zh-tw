---
title: "開始與管理工作階段"
original_title: "Start manage session"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session"
lastmod: "2026-12-04T00:47:20+00:00"
---

Gemini Live API 透過處理稱為*工作階段*的連續音訊或文字串流，實現低延遲的語音與文字互動，並提供即時、擬人化的語音回應。工作階段生命週期的管理，從初始交握到正常結束，皆由開發人員控制。

本頁說明如何使用 Gemini Live API 與 Gemini 模型開始對話工作階段。您可以使用 Agent Studio、Google Gen AI SDK 或 WebSockets 開始工作階段。

本頁也會說明如何進行下列事項：

- 將工作階段延長至預設時間上限之外
- 恢復先前的工作階段
- 在工作階段期間更新系統指令
- 使用 Gemini 3.8 Live 在工作階段期間更新系統指令與工具
- 設定工作階段的上下文視窗
- 為工作階段啟用轉錄
- 使用客戶管理的加密金鑰（CMEK）加密工作階段資料

## 工作階段存續時間

在未啟用上下文視窗壓縮的情況下，僅音訊的工作階段上限為 15 分鐘，音訊加視訊的工作階段上限為 2 分鐘，這是受到 token 上限的限制。超過這些上限將導致工作階段終止，但您可以使用上下文視窗壓縮，將工作階段延長至無限時間。

受 WebSocket 連線限制，單一連線的存續時間上限約為 10 分鐘。連線終止時，工作階段也會隨之終止。在這種情況下，您可以透過工作階段恢復，將單一工作階段設定為跨多個連線保持作用中。在連線結束之前，您也會收到一則 `GoAway` 訊息，讓您可以採取進一步行動。

## 同時進行的工作階段數量上限

同時進行的工作階段配額會在工作階段開始時檢查，無論您使用 [Standard pay-as-you-go
(Standard PayGo)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo) 或
[Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt)，皆適用：

- 對於 `gemini-3.8-live`，同時進行的工作階段配額同時適用於 Gemini Live API 工作階段與 Live Avatar 工作階段。如需查看您專案的具體上限，請前往 Google Cloud 控制台的 [**Quotas and System Limits**](https://console.cloud.google.com/iam-admin/quotas) 頁面，並以 `gemini-3.8-live` 篩選。詳情請參閱 [Gemini 3.8 Live 同時進行的工作階段
  配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live#concurrent-session-quotas)。
- 對於 `gemini-live-2.5-flash-native-audio`，每個專案預設最多可有 1,000 個同時進行的工作階段。

## 開始工作階段

下列分頁示範如何使用 Agent Studio、Google Gen AI SDK 或 WebSockets 開始即時對話工作階段：

### Console

1. 開啟 [**Agent Studio \> Stream realtime**](https://console.cloud.google.com/agent-platform/studio/multimodal-live)。
2. 按一下 **Start session** 開始對話。

如需結束工作階段，請按一下 **Stop session**。

### Python


開始之前，您必須使用 API 金鑰或應用程式預設憑證（ADC）向 Gemini Enterprise Agent Platform 進行驗證：

```bash
gcloud auth application-default login
      
```


如需設定驗證的詳細資訊，請參閱我們的[快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start.md.txt?usertype=adc)。

```python
import asyncio
from google import genai

# Replace the PROJECT_ID and LOCATION with your Project ID and location.
client = genai.Client(vertexai=True, project="PROJECT_ID", location="LOCATION")

# Configuration
MODEL = "gemini-3.8-live"
config = {
   "response_modalities": ["AUDIO"],
}

async def main():
   # Establish WebSocket session
   async with client.aio.live.connect(model=MODEL, config=config) as session:
       print("Session established. Sending audio...")

if __name__ == "__main__":
    asyncio.run(main())
      
```

### Python


使用 WebSockets 時，連線會以標準 WebSocket 交握建立。端點為區域端點，並使用 OAuth 2.0 bearer token 進行驗證。在此情境下，驗證 token 通常會在 WebSocket 標頭中傳遞（例如 `Authorization: Bearer [TOKEN]`）。

```python
import asyncio
import json
import websockets

# Replace the PROJECT_ID and LOCATION with your Project ID and location.
PROJECT_ID = "PROJECT_ID"
LOCATION = "LOCATION"

# Authentication
token_list = !gcloud auth application-default print-access-token
ACCESS_TOKEN = token_list[0]

# Configuration
MODEL_ID = "gemini-3.8-live"
MODEL = f"projects/{PROJECT_ID}/locations/{LOCATION}/publishers/google/models/{MODEL_ID}"
config = {
   "response_modalities": ["AUDIO"],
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
               "generation_config": config
           }
       }))
    # Send audio/video ...

if __name__ == "__main__":
    asyncio.run(main())
      
```

> [!NOTE]
> **注意：** 雖然包括系統指令在內的部分參數可以在工作階段中途調整，但模型與其他參數在設定訊息處理完成後，通常即無法變更。

## 延長工作階段

> [!NOTE]
> **注意：** 工作階段延長僅在使用 Google Gen AI SDK 時可用，Agent Studio 不支援。

對話工作階段的預設長度上限為 10 分鐘，您可以使用 goAway 通知加以延長。`goAway` 通知
（[`BidiGenerateContentServerMessage.goAway`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/live-api.md.txt#server-messages)）
會在工作階段結束前 60 秒傳送至用戶端。

若要將工作階段延長至 10 分鐘的連線上限之外，您必須使用工作階段恢復重新連線。當您收到 `goAway` 通知，或連線因其他原因終止時，您可以使用在工作階段期間取得的工作階段 handle 開始新的連線。這會在新連線上恢復您的工作階段，並保留其上下文。此操作次數沒有限制。如需恢復工作階段的範例，請參閱
[恢復先前的工作階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session.md.txt#session-resumption)。

下列範例示範如何透過監聽 `goAway` 通知，偵測工作階段即將終止：

### Python

```python
async for response in session.receive():
    if response.go_away is not None:
        # The connection will soon be terminated
        print(response.go_away.time_left)
      
```

## 恢復先前的工作階段

> [!IMPORTANT]
> **重要：** 如果您的應用程式需要確保零資料保留，請勿啟用工作階段恢復。

Gemini Live API 支援工作階段恢復，可避免使用者在短暫中斷連線時（例如從 Wifi 切換到 5G）遺失對話上下文。您可以在 24 小時內恢復先前的工作階段。工作階段恢復是透過儲存快取資料來達成，包括文字、視訊、音訊提示詞與模型輸出。此快取資料會強制執行專案層級的隱私保護。

工作階段恢復預設為停用。若要啟用工作階段恢復，請設定
[`BidiGenerateContentSetup`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/live-api.md.txt#bidigeneratecontentsetup)
訊息的 `sessionResumption` 欄位。啟用後，伺服器會定期傳送 `SessionResumptionUpdate` 訊息，其中包含 `session_id` 與恢復 token。如果 WebSocket 中斷連線，用戶端可以重新連線，並在新的設定訊息中附上這些憑證。伺服器隨後會還原先前的上下文，讓對話無縫繼續。

恢復視窗的時間有限（通常約 10 分鐘）。如果用戶端未在此時間內重新連線，工作階段狀態將被捨棄，以釋放伺服器資源。

下列範例會連線至服務、取得工作階段恢復 handle、模擬中斷連線，然後使用該 handle 重新連線以恢復工作階段：

### Python

```python
import asyncio
from google import genai
from google.genai import types
import websockets

# Replace the PROJECT_ID and LOCATION with your Project ID and location.
client = genai.Client(vertexai=True, project="PROJECT_ID", location="LOCATION")

# Configuration
MODEL = "gemini-3.8-live"

async def resumable_session_example():
    """Demonstrates session resumption by connecting, disconnecting, and reconnecting."""
    session_handle = None

    print("Starting a new session...")
    try:
        async with client.aio.live.connect(
            model=MODEL,
            config=types.LiveConnectConfig(
                response_modalities=["AUDIO"],
                session_resumption=types.SessionResumptionConfig(handle=None),
            ),
        ) as session:
            await session.send_client_content(
                turns=types.Content(role="user", parts=[types.Part(text="Hello!")])
            )
            async for message in session.receive():
                if message.session_resumption_update:
                    update = message.session_resumption_update
                    if update.resumable and update.new_handle:
                        session_handle = update.new_handle
                        print(f"Received session handle: {session_handle}")
                        # For demonstration, we break to simulate a disconnect
                        # after receiving a handle.
                        break
                if message.server_content and message.server_content.turn_complete:
                    break
    except websockets.exceptions.WebSocketException as e:
        print(f"Initial connection failed: {e}")
        return

    if not session_handle:
        print("Did not receive a session handle. Cannot demonstrate resumption.")
        return

    print(f"\nSimulating disconnect and reconnecting with handle {session_handle}...")

    try:
        async with client.aio.live.connect(
            model=MODEL,
            config=types.LiveConnectConfig(
                response_modalities=["AUDIO"],
                session_resumption=types.SessionResumptionConfig(handle=session_handle),
            ),
        ) as session:
            print("Successfully resumed session.")
            await session.send_client_content(
                turns=types.Content(role="user", parts=[types.Part(text="I am back!")])
            )
            async for message in session.receive():
                if message.session_resumption_update:
                    update = message.session_resumption_update
                    if update.resumable and update.new_handle:
                        session_handle = update.new_handle
                        print(f"Received updated session handle: {session_handle}")
                if message.server_content:
                    print(f"Received server content: {message.server_content}")
                    if message.server_content.turn_complete:
                        break
            print("Resumed session finished.")
    except websockets.exceptions.WebSocketException as e:
        print(f"Failed to resume session: {e}")

if __name__ == "__main__":
    asyncio.run(resumable_session_example())
      
```

### 以透明模式啟用無縫工作階段恢復

啟用工作階段恢復時，您也可以啟用*透明模式*，讓恢復流程對使用者更加無縫。啟用透明模式後，系統會明確傳回與上下文快照相對應的用戶端訊息索引。這有助於辨識當您從恢復 handle 恢復工作階段時，需要再次傳送哪一則用戶端訊息。

若要啟用透明模式：

### Python

```python
config = {
   "response_modalities": ["AUDIO"],
   "session_resumption": {
       "transparent": True,
   }
}
      
```

## 使用 CMEK 加密工作階段資料

工作階段恢復會將快取的工作階段資料以靜態形式儲存最多 24 小時。若要使用您自己的金鑰（而非 Google 擁有並管理的加密金鑰）保護這些資料，請使用*服務設定檔*。服務設定檔會將 Cloud Key Management Service 金鑰連結至專案、位置與 API 範圍。只要服務設定檔存在，Agent Platform 就會自動加密資料，您的工作階段設定與請求格式都不會改變。

Gemini Live API 的服務設定檔 CMEK 支援 `us` 與 `eu` 多區域。不支援全球區域。

若要為 Gemini Live API 設定 CMEK，請進行下列事項：

1. 在您的專案上啟用 Cloud KMS API 與 Agent Platform API。請參閱[事前準備](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt#before_you_begin)。
2. 在 `us` 或 `eu` 多區域建立 Cloud KMS 金鑰。請參閱[建立金鑰環與金鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt#creating-key-ring-and-key)。
3. 將 `roles/cloudkms.cryptoKeyEncrypterDecrypter` 角色授予 Gemini Enterprise Agent Platform 服務代理程式，使其可存取該金鑰。請參閱[授予 Agent Platform 權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt#grant-permissions)。
4. 建立服務設定檔，將 `scope` 設定為 `GEMINI_LIVE`，並將 `cmekConfig.encryptionSpec.kmsKeyName` 設定為您的金鑰。請參閱[建立服務設定檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt#serving-profile-create)。

> [!NOTE]
> **注意：** 在您建立服務設定檔之前儲存的資料，不會以您的金鑰追溯重新加密。

## 在工作階段期間更新系統指令

Gemini Live API 可讓您在進行中的工作階段期間更新系統指令。您可以用此功能調整模型的回應，例如變更回應語言或修改語氣。

下列方法適用於 Gemini 2.5 Flash Live API Native Audio。對於 Gemini 3.8 Live，請參閱
[使用 Gemini 3.8 Live 更新系統指令與工具](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session.md.txt#update-context-3-8-live)。

若要在工作階段中途更新系統指令，您可以傳送角色為 `system` 的文字內容。更新後的系統指令將在工作階段的剩餘時間內持續生效。

### Python

```python
await session.send_client_content(
    turns=types.Content(
        role="system", parts=[types.Part(text="new system instruction")]
    ),
    turn_complete=False,
)
      
```

## 使用 Gemini 3.8 Live 更新系統指令與工具

使用 Gemini 3.8 Live 時，您可以傳送
[`BidiGenerateContentContextUpdate`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/live-api.md.txt#google.cloud.aiplatform.v1.BidiGenerateContentContextUpdate)
訊息，更新進行中工作階段的系統指令與工具。例如，您可以變更回應語言或語氣，或在對話進入新任務時，為模型提供一組不同的函式。使用 Google Gen AI SDK 時，請呼叫 `send_context_update`。使用 WebSockets 時，請設定用戶端訊息的 `context_update` 欄位。請勿向 Gemini 3.8 Live 傳送角色為 `system` 的用戶端內容。

設定您想要變更的欄位：

- `system_instruction`：取代設定訊息中的系統指令，並在工作階段的剩餘時間內生效。
- `tools`：取代工作階段的完整工具清單。請包含模型仍應能使用的每一個工具。若要移除所有工具，請傳送空清單。

您未設定的欄位會保留目前的值。更新會與工作階段的其餘輸入依序處理。

> [!NOTE]
> **注意：** 系統指令與工具是模型提示詞前綴的一部分，因此更新它們會使提示詞快取失效，並可能增加下一次回應的延遲。請僅在需要時更新。

### Python

```python
from google.genai import types

# Replace the system instruction.
await session.send_context_update(
    system_instruction="Respond only in Spanish."
)

# Replace the tool list.
get_current_weather = types.FunctionDeclaration(
    name="get_current_weather",
    description="Get the current weather in a given location",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={"location": types.Schema(type=types.Type.STRING)},
    ),
)
await session.send_context_update(
    tools=[types.Tool(function_declarations=[get_current_weather])]
)

# Remove all tools.
await session.send_context_update(tools=[])
      
```

伺服器端工具是在工作階段開始時設定的，因此當工具更新包含這些工具時，適用下列限制。函式宣告不受影響，可以在任何工具更新中加入。

- 若要在工具更新後使用以 Google 搜尋接地，請同時在設定訊息中宣告 `google_search`。
- Web Grounding for Enterprise、Agent Search 與 RAG Engine 工具只能在設定訊息中宣告。包含這些工具的 `context_update` 會傳回 `INVALID_ARGUMENT` 錯誤。

## 設定工作階段的上下文視窗

Gemini Live API 的上下文視窗用於儲存即時串流資料（音訊為每秒 25 token（TPS），視訊為 258 TPS）以及其他內容，包括文字輸入與模型輸出。所有 Gemini Live API 模型的上下文視窗上限皆為 128k token。

在長時間執行的工作階段中，隨著對話進行，音訊與文字 token 的記錄會不斷累積。如果這段記錄超過模型的上限，模型可能會產生幻覺、速度變慢，或工作階段可能被強制終止。若要啟用更長的工作階段，您可以在工作階段設定中設定 `contextWindowCompression` 欄位，啟用*上下文視窗壓縮*。

啟用上下文視窗壓縮後，系統會使用伺服器端的滑動視窗截斷最早的輪次。當累積的 token 超過定義的長度上限（在 Agent Studio 中使用 **Max content size** 滑桿設定，或在 API 中使用 trigger_tokens）時，伺服器會自動修剪最早的輪次或將其摘要，以將上下文維持在上限之內。在 `ContextWindowCompressionConfig` 中，您可以設定滑動視窗機制，以及在 `target_tokens` 參數中定義觸發壓縮的 token 數量。

從使用者的角度來看，這讓工作階段的持續時間在理論上可以無限延長，因為「記憶」會持續受到管理。若未啟用壓縮，僅音訊的工作階段可能會在大約 15 分鐘後達到硬性上限。

上下文長度與目標大小的最小值與最大值如下：

| 設定（API 旗標） | 最小值 | 最大值 |
|---|---|---|
| 上下文長度上限 (`trigger_tokens`) | 5,000 | 128,000 |
| 目標上下文大小 (`target_tokens`) | 0 | 128,000 |

若要設定上下文視窗：

### Console

1. 開啟 [**Agent Studio \> Stream realtime**](https://console.cloud.google.com/agent-platform/studio/multimodal-live)。
2. 按一下開啟 **Advanced** 選單。
3. 在 **Session Context** 區段中，使用 **Max context size** 滑桿將上下文大小設定為 5,000 至 128,000 之間的值。
4. （選用）在同一個區段中，使用 **Target context size** 滑桿將目標大小設定為 0 至 128,000 之間的值。

### Python


在設定訊息中設定 `context_window_compression.trigger_tokens` 與
`context_window_compression.sliding_window.target_tokens`
欄位：

```python
config = {
   "response_modalities": ["AUDIO"],
   # Configures compression
   "context_window_compression" : {
    "trigger_tokens": 10000,
    "sliding_window": {"target_tokens" : 512}
   }
}
      
```

## 為工作階段啟用音訊轉錄

您可以同時啟用輸入與輸出音訊的轉錄。

若要接收轉錄，請將 `input_audio_transcription` 與 `output_audio_transcription` 物件加入工作階段設定。對話式 Gemini Live API 模型（`gemini-3.8-live` 與 `gemini-live-2.5-flash-native-audio`）在 `response_modalities` 中僅接受 `AUDIO`。對於即時虛擬化身，`gemini-3.8-live` 也接受 `VIDEO`。要求 `TEXT` 會傳回 `INVALID_ARGUMENT` 錯誤。

若要提升多語言自動語音辨識（ASR）的轉錄品質，您可以在 `input_audio_transcription` 或 `output_audio_transcription` 中使用 `language_codes` 欄位提供語言提示。語言提示可降低語言偵測錯誤的風險，特別是對於簡短的提示詞。`language_codes` 欄位接受 [BCP-47 語言代碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-language-voice.md.txt#languages-supported)清單（例如 `"en-US"`、`"es-US"`）。

```python
config = {
    "response_modalities": ["AUDIO"],
    "input_audio_transcription": {
        "language_codes": ["en-US"]
    },
    "output_audio_transcription": {},
}
```

### 處理回應

下列程式碼範例示範如何使用已設定的工作階段連線，並在音訊資料之外擷取輸入與輸出轉錄內容。

```python
# Receive Output Loop
async for message in session.receive():
    server_content = message.server_content
    if server_content:
        # Handle input and output audio transcriptions
        if (
            server_content.input_transcription
            and server_content.input_transcription.text
        ):
            input_text = server_content.input_transcription.text
            print(f"Input transcription: {input_text}")
        if (
            server_content.output_transcription
            and server_content.output_transcription.text
        ):
            output_text = server_content.output_transcription.text
            print(f"Output transcription: {output_text}")

        # Handle model turns (audio)
        model_turn = server_content.model_turn
        if model_turn and model_turn.parts:
            for part in model_turn.parts:
                if part.inline_data:
                    audio_data = part.inline_data.data
                    # Process audio bytes...
                    pass

        # Check for turn completion
        if server_content.turn_complete:
            print("Turn complete.")
```

## 後續步驟

- [傳送音訊與視訊串流](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/send-audio-video-streams.md.txt)
- [Gemini Live API 最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/best-practices.md.txt)
- [設計多模態提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/design-multimodal-prompts.md.txt)
- [函式呼叫簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt)
