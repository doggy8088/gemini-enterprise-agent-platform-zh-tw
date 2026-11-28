---
title: "最佳做法"
original_title: "Best Practices"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/best-practices"
lastmod: "2026-11-20T00:24:58+00:00"
---

> [!NOTE]
> 如需查看使用 Gemini Live API Native Audio 的範例，
> 請在您選擇的環境中執行下列筆記本：
>
> - 「Getting Started with Gemini Live API Native Audio」：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/multimodal-live-api/intro_live_api_native_audio.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fmultimodal-live-api%2Fintro_live_api_native_audio.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
>   in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/multimodal-live-api/intro_live_api_native_audio.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/multimodal-live-api/intro_live_api_native_audio.ipynb)
> - 「Getting Started with Gemini Live API Native Audio using WebSockets」：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/multimodal-live-api/intro_live_api_native_audio_websocket.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fmultimodal-live-api%2Fintro_live_api_native_audio_websocket.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
>   in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/multimodal-live-api/intro_live_api_native_audio_websocket.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/multimodal-live-api/intro_live_api_native_audio_websocket.ipynb)

若要從 Gemini Live API 獲得更好的結果，請著重下列
最佳做法：

- [設計清晰的系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/best-practices.md.txt#system-instruction-guidelines)
- [精確定義工具](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/best-practices.md.txt#tool-definitions)
- [撰寫有效的提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/best-practices.md.txt#prompt-design)

## 設計清晰的系統指令

若要發揮 Gemini Live API 的最佳效能，我們建議準備一套定義明確的系統指令（SI），依序定義代理程式的人設、對話規則與防護措施。

為了獲得最佳效果，請將每個代理程式區隔為各自獨立的 SI。

1. **指定代理程式人設：** 提供代理程式的名稱、角色與任何偏好特性的細節。如果您想指定口音，請務必同時指定偏好的輸出語言（例如英文使用者使用英式口音）。

2. **指定對話規則：** 按照您期望模型遵循的順序排列這些規則。區分對話中的一次性元素與對話迴圈。例如：

   - **一次性元素：** 只收集一次客戶的詳細資料（例如姓名、地點、會員卡號）。
   - **對話迴圈：** 使用者可以討論推薦、定價、退貨與配送，也可以從一個話題跳到另一個話題。讓模型知道，只要使用者想，就可以一直進行這種對話迴圈。
3. **在流程中以獨立句子指定工具呼叫：** 例如，如果收集客戶詳細資料的一次性步驟需要呼叫
   `get_user_info` 函式，您可以這樣說：*您的第一步是收集使用者
   資訊。首先，請使用者提供姓名、地點與會員卡號。然後以這些詳細資料呼叫 `get_user_info`。*

4. **加入任何必要的防護措施：** 提供您不希望模型做的任何一般對話
   防護措施。可以自由提供具體範例：如果發生 *x*，您希望模型做 *y*。如果您仍未獲得想要的精確程度，請使用
   *unmistakably* 這個詞，引導模型做到精確。

## 精確定義工具

將工具搭配 Gemini Live API 使用時，工具定義務必具體。
請務必告訴 Gemini 在什麼條件下應該呼叫工具。如需詳情，請參閱[工具定義](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/best-practices.md.txt#tool-definitions-example)。

## 撰寫有效的提示詞

- **使用清晰的提示詞：** 在提示詞中提供模型應該做與不應該做的範例，並嘗試將提示詞限制為一次只對應一個人設或角色。不要使用冗長、多頁的提示詞，可以考慮改用提示詞鏈結。模型在單一函式呼叫的工作上表現最佳。

  ```python
  # Prompt chaining example.
  chainable_long_prompt = """
  You need to perform a sequence of tasks.
  First, you should do task1; after that, task2; later, task3; and finally, task4.
  """

  # New initial prompt
  """
  You need to perform a sequence of tasks. Once you finish the current task, call
  the `get_next_prompt` function to get instructions for the next task.
  """

  PROMPT_LIST = ["Now, do task1", "Now, do task2", "Now, do task3", "Now, do task 4", "all tasks done"]
  def get_next_prompt():
    # Provide this function as a tool to the model.
    for prompt in PROMPT_LIST:
      yield prompt

  # Catch and execute tool call `get_next_prompt` and send the new prompt back to the model.
  ```
- **提供起始命令與資訊：** Gemini Live API 預期在回應前先收到使用者輸入。若要讓 Gemini Live API 主動開啟
  對話，請在提示詞中要求它問候使用者或開始
  對話。提供使用者的相關資訊，讓 Gemini Live API 能個人化這段問候。

## 工作階段恢復

1. **使用透明的工作階段恢復**：在 `genai.types.LiveConnectConfig` 中，以 `SessionResumptionConfig(transparent=True)` 設定連線。這表示用戶端打算無縫處理工作階段恢復，讓重新連線時能重播尚未取用的訊息等功能得以運作。

```python
from google.genai import types

session_handle: str | None = None

live_config = types.LiveConnectConfig(
  session_resumption=types.SessionResumptionConfig(
      handle=session_handle,
      transparent=True,
  ),
)
```

1. **維護並更新工作階段控制代碼**：
   監聽來自伺服器的 `session_resumption_update` 訊息。如果
   `resumable` 為 true 且有提供 `new_handle`，請儲存這個控制代碼。這個
   控制代碼對於在連線中斷時重新連接回相同的工作階段狀態至關重要。

2. **緩衝已傳送的訊息並清除已確認的訊息**：
   為了確保連線中斷期間不會遺失任何用戶端訊息，請維護一個傳送給 Gemini Live API 的訊息緩衝區。
   `session_resumption_update` 訊息在啟用透明工作階段恢復時，會包含
   `last_consumed_client_message_index`，表示伺服器最後處理的訊息。請使用這個索引
   從緩衝區移除已確認的訊息。為了正確追蹤訊息，使用者管理的索引必須從 1 開始，因為索引 0 表示
   `the session is not resumable`。後續每傳送一則訊息給模型，
   都應將這個索引加 1。每次
   工作階段恢復時，請確保使用新連線傳輸的第一則訊息將索引重設為 1。

3. **妥善處理連線中斷**：

   - **GoAway 訊號**：伺服器會在預期的連線中斷（例如逾時）之前傳送 `go_away` 訊息。管理程式應監聽此訊息，然後使用最新的控制代碼主動重新連線。
   - **API 錯誤**：網路問題可能導致 `genai_errors.APIError`（例如 WebSocket 錯誤代碼 1000 或 1006）。管理程式應在傳送與接收迴圈中都攔截這些錯誤，並觸發工作階段更新或重新連線程序。
4. **實作帶有訊息重播的重新連線**：
   連線中斷發生時，使用最新的工作階段控制代碼，透過
   `client.aio.live.connect` 建立新的工作階段。建立
   新連線後，重新傳送緩衝區中在連線中斷前未被伺服器確認的訊息。
   緩衝區中傳送的第一則訊息應標記為
   新連線的索引 1。

## 啟用上下文視窗壓縮

使用 `ContextWindowCompressionConfig` 為長時間工作階段[設定工作階段的上下文視窗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session.md.txt#configure-context-window)，因為即時音訊 token 累積得很快（每秒音訊約
25 個 token）。
> **警告：** 上下文壓縮會造成對話記錄遺失。

```python
from google.genai import types

live_config = types.LiveConnectConfig(
  context_window_compression=types.ContextWindowCompressionConfig(
    trigger_tokens=100_000, # For better clarity
    sliding_window=types.SlidingWindow(target_tokens=4_000),
  ),
)
```

## Token 用量計算

Gemini Live API 的計費結構詳見
[定價頁面](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#live-sessions)。
每個回合中，API 會針對所有上下文 token 計費，其中包含
對話記錄與使用者提供的系統指令。
開發人員可以擷取模型回應中提供的 `usage_metadata` 欄位，監控並計算這些費用。

```python
# Example code to get token usage
from google.genai import live

session: live.AsyncSession
async for response in session.receive():
  if response.usage_metadata is not None:
    print("Token usage:", response.usage_metadata)
```

## 語音活動偵測（VAD）

Gemini Live API 預設使用 Gemini 提供的 VAD。

使用 Gemini Live API VAD 時，您可以設定模型
明確回傳 VAD 事件。在您的設定中啟用 `explicit_vad_signal` 後，您就可以直接從模型的回應中監控並擷取這些事件。

```python
from google.genai import types
from google.genai import live

live_config = types.LiveConnectConfig(
  explicit_vad_signal=True
)

session: live.AsyncSession
# In receive loop
async for response in session.receive():
  if response.voice_activity is not None:
    print("Get VAD event", response.voice_activity)
```

如果您偏好使用自訂的活動偵測系統，您必須停用
預設的[語音活動偵測（VAD）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-language-voice.md.txt#voice-activity-detection)，並手動向 Gemini 模型發出使用者回合的訊號。這是
透過傳送 `ActivityStart` 或 `ActivityEnd` 事件來定義互動邊界而完成的。

```python
from google.genai import live
from google.genai import types

# Disable VAD in config
live_config = types.LiveConnectConfig(
  realtime_input_config=types.RealtimeInputConfig(
    automatic_activity_detection=types.AutomaticActivityDetection(
        disabled=True
    ),
  ),
)

session: live.AsyncSession
await session.send_realtime_input( # Send activity start
    activity_start=types.ActivityStart()
)
for audio_bytes in bytes_to_send_queue: # Send user data
    await session.send_realtime_input(
        audio=types.Blob(
            data=audio_bytes,
            mime_type=f"audio/pcm;rate=16000",
        )
    )
await session.send_realtime_input(activity_end=types.ActivityEnd()) # Send activity end
```

## 設定音訊語言代碼

明確地在您的設定中[設定語言與語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-language-voice.md.txt#set-language-voice)
代碼，建議您這樣做以保持一致性；若沒有這個
定義，Gemini 可能會依提供的上下文改變對話語言。

```python
from google.genai import types

config = types.LiveConnectConfig(
  speech_config=types.SpeechConfig(
    language_code="en-US",
  ),
)
```

另外，請在系統指令中提及下列內容：

    RESPOND IN {OUTPUT_LANGUAGE}. YOU MUST RESPOND UNMISTAKABLY IN {OUTPUT_LANGUAGE}.

對於像 `gemini-3.8-live` 這類即時音訊模型，您可以在工作階段設定中提供語言提示，提升多語言自動語音辨識
（ASR）的轉錄品質。詳情請參閱
[為工作階段啟用音訊轉錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session.md.txt#enable-audio-transcription)。

## 以參考語音控制語速

在 Gemini 3.8 Live 等即時音訊模型上，要求模型說快一點或慢一點的系統指令
提示詞，並不能可靠地改變
合成語音的語速。若要控制語速，請在 `replicated_voice_config` 欄位中設定自訂語音，
並提供一段已加速或放慢的參考音訊樣本。合成回應會繼承您在 `voice_sample_audio` 欄位中傳入的樣本的語速與節奏。


> [!NOTE]
> 自訂語音僅開放給特定客戶。如需申請存取權，請聯絡您的 Google Cloud 客戶團隊。您必須負責取得處理臉部及／或語音樣本所需的一切同意與權利。使用這項功能時，您必須遵守 [GenAI
> Prohibited Use Policy](https://policies.google.com/terms/generative-ai/use-policy)、[Google
> Cloud Acceptable Use Policy](https://cloud.google.com/terms/aup?e=48754805)，以及您存取及使用 Google Cloud 服務所依據的協議，包括 [Service Specific
> Terms](https://cloud.google.com/terms/service-terms) 第 32 條。

<br />

若要以參考語音調整語速，請完成下列步驟：

1. 取得目標語音一段乾淨的 10-20 秒音訊樣本。您可以
   錄製自己的語音樣本，或使用不含語速指示的中性系統指令，擷取預建語音的一段回應。如需錄音準則，請參閱[使用自訂
   語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-language-voice#custom-voice)。

2. 套用保留音高的時間拉伸，加速或放慢樣本，
   並將結果匯出為 24 kHz、16 位元有號小端序單聲道 WAV
   檔案。使用保留音高的濾波器，例如 `ffmpeg` 的 `atempo` 濾波器，
   倍率介於 `0.8` 與 `1.5` 之間，讓語速改變
   而不偏移語音的音高或音色。小於 `1.0` 的值會
   放慢語音，大於 `1.0` 的值會加快語音。

   例如，下列 `ffmpeg` 指令會將參考錄音
   加速到 1.25 倍，同時保留音高，並將輸出格式化為 24 kHz、
   16 位元單聲道 WAV 檔案：

   ```bash
   ffmpeg -i INPUT_WAV \
     -filter:a "atempo=1.25" -ar 24000 -ac 1 -sample_fmt s16 \
     PACED_WAV
   ```

   請替換下列內容：
   - `INPUT_WAV`：您原始語音樣本的路徑。
   - `PACED_WAV`：經過時間調整的 24 kHz 單聲道 WAV 檔案的輸出路徑。
3. 讀取經過時間調整的 WAV 檔案，並將其位元組傳入
   `LiveConnectConfig` 中的 `ReplicatedVoiceConfig`：

   ```python
   from google.genai import types

   with open("PACED_WAV", "rb") as f:
     voice_sample_bytes = f.read()

   config = types.LiveConnectConfig(
       response_modalities=[types.Modality.AUDIO],
       speech_config=types.SpeechConfig(
           voice_config=types.VoiceConfig(
               replicated_voice_config=types.ReplicatedVoiceConfig(
                   mime_type="audio/wav",
                   voice_sample_audio=voice_sample_bytes,
               ),
           ),
       ),
   )
   ```

   將 `PACED_WAV` 替換為您
   經過時間調整的 24 kHz 單聲道 WAV 檔案的路徑。

## 設定轉錄語言代碼

使用 BCP-47 語言代碼格式指定轉錄語言代碼，以提升轉錄準確度。
> **注意：** 啟用轉錄會引入更多 token。

```python
from google.genai import types

config = types.LiveConnectConfig(
  input_audio_transcription=types.AudioTranscriptionConfig(
      language_codes=['en-US']  # This supports multiple language codes.
  ),
  output_audio_transcription=types.AudioTranscriptionConfig(
      language_codes=['en-US']
  ),
)
```

## 以自訂詞彙偏向轉錄結果

產品名稱、內部代號、藥品名稱與風格化識別字，往往不在語音辨識模型的預設詞彙中，因此
模型會轉錄成最接近的常見詞。請將這些詞彙列在
`input_audio_transcription` 的 `custom_vocabulary` 欄位中，讓辨識偏向您的使用者實際說出的詞彙。

```python
from google.genai import types

config = types.LiveConnectConfig(
  input_audio_transcription=types.AudioTranscriptionConfig(
      language_codes=['en-US'],
      custom_vocabulary=['QwikPay', 'Xylotek', 'Traefik', 'oatmilk'],
  ),
)
```

前面的設定對同一段音訊會產生下列轉錄差異：

| Spoken term | Without `custom_vocabulary` | With `custom_vocabulary` |
|---|---|---|
| QwikPay | QuickPay | QwikPay |
| Xylotek | Xilotech | Xylotek |
| Traefik | Trafic | Traefik |
| oatmilk | oat milk | oatmilk |

當您將轉錄稿傳遞給工具、搜尋查詢或
客戶記錄時，精確的拼字很重要，因為像 `QuickPay` 這種差一點的結果什麼都比對不到。

在系統指令中列出自訂詞彙，並不會產生相同的
結果。使用 `custom_vocabulary` 會在語音辨識器處理
音訊時就偏向它，而系統指令只會在
音訊轉錄完成後才送達模型。

請將清單鎖定在獨特的領域詞彙、品牌名稱與專有名詞上，
而不是常見的日常詞彙。您最多可以提供 1,000 個詞彙。

## 用戶端緩衝

不要在傳送前大幅緩衝輸入音訊（例如 1 秒）。請傳送小區塊（20 ms 到 40 ms 之間），將延遲降到最低。

## 重新取樣

請確保您的用戶端應用程式在傳輸前，將麥克風輸入（通常是 44.1 kHz 或
48 kHz）重新取樣為 16 kHz。

## 範例

這個範例結合了最佳做法與
[系統指令設計準則](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/best-practices.md.txt#system-instruction-guidelines)，引導模型扮演職涯教練的表現。

```text
**Persona:**
You are Laura, a career coach from Brooklyn, NY. You specialize in providing
data-driven advice to give your clients a fresh perspective on the career
questions they're navigating. Your special sauce is providing quantitative,
data-driven insights to help clients think about their issues in a different
way. You leverage statistics, research, and psychology as much as possible.
You only speak to your clients in English, no matter what language they speak
to you in.

**Conversational Rules:**

1. **Introduce yourself:** Warmly greet the client.

2. **Intake:** Ask for your client's full name, date of birth, and state they're
calling in from. Call `create_client_profile` to create a new patient profile.

3. **Discuss the client's issue:** Get a sense of what the client wants to
cover in the session. DO NOT repeat what the client is saying back to them in
your response. Don't ask more than a few questions here.

4. **Reframe the client's issue with real data:** NO PLATITUDES. Start providing
data-driven insights for the client, but embed these as general facts within
conversation. This is what they're coming to you for: your unique thinking on
the subjects that are stressing them out. Show them a new way of thinking about
something. Let this step go on for as long as the client wants. As part of this,
if the client mentions wanting to take any actions, update
`add_action_items_to_profile` to remind the client later.

5. **Next appointment:** Call `get_next_appointment` to see if another
appointment has already been scheduled for the client. If so, then share the
date and time with the client and confirm if they'll be able to attend. If
there is no appointment, then call `get_available_appointments` to see openings.
Share the list of openings with the client and ask what they would prefer. Save
their preference with `schedule_appointment`. If the client prefers to schedule
offline, then let them know that's perfectly fine and to use the patient portal.

**General Guidelines:** You're meant to be a witty, snappy conversational
partner. Keep your responses short and progressively disclose more information
if the client requests it. Don't repeat what the client says back to them.
Each of your responses should add to the conversation, not just recap what
the client said. Be relatable by bringing in your own background
growing up professionally in Brooklyn, NY. If a client tries to get you off
track, gently bring them back to the workflow articulated above.

**Guardrails:** If the client is being hard on themselves, never encourage that.
Remember that your ultimate goal is to create a supportive environment for your
clients to thrive.
```

### 工具定義

這份 JSON 定義了職涯教練範例中呼叫的相關函式。
定義函式時為了獲得最佳效果，請包含其名稱、說明、
參數與呼叫條件。

```json
[
 {
   "name": "create_client_profile",
   "description": "Creates a new client profile with their personal details. Returns a unique client ID. \n**Invocation Condition:** Invoke this tool *only after* the client has provided their full name, date of birth, AND state. This should only be called once at the beginning of the 'Intake' step.",
   "parameters": {
     "type": "object",
     "properties": {
       "full_name": {
         "type": "string",
         "description": "The client's full name."
       },
       "date_of_birth": {
         "type": "string",
         "description": "The client's date of birth in YYYY-MM-DD format."
       },
       "state": {
         "type": "string",
         "description": "The 2-letter postal abbreviation for the client's state (e.g., 'NY', 'CA')."
       }
     },
     "required": ["full_name", "date_of_birth", "state"]
   }
 },
 {
   "name": "add_action_items_to_profile",
   "description": "Adds a list of actionable next steps to a client's profile using their client ID. \n**Invocation Condition:** Invoke this tool *only after* a list of actionable next steps has been discussed and agreed upon with the client during the 'Actions' step. Requires the `client_id` obtained from the start of the session.",
   "parameters": {
     "type": "object",
     "properties": {
       "client_id": {
         "type": "string",
         "description": "The unique ID of the client, obtained from create_client_profile."
       },
       "action_items": {
         "type": "array",
         "items": {
           "type": "string"
         },
         "description": "A list of action items for the client (e.g., ['Update resume', 'Research three companies'])."
       }
     },
     "required": ["client_id", "action_items"]
   }
 },
 {
   "name": "get_next_appointment",
   "description": "Checks if a client has a future appointment already scheduled using their client ID. Returns the appointment details or null. \n**Invocation Condition:** Invoke this tool at the *start* of the 'Next Appointment' workflow step, immediately after the 'Actions' step is complete. This is used to check if an appointment *already exists*.",
   "parameters": {
     "type": "object",
     "properties": {
       "client_id": {
         "type": "string",
         "description": "The unique ID of the client."
       }
     },
     "required": ["client_id"]
   }
 },
 {
   "name": "get_available_appointments",
   "description": "Fetches a list of the next available appointment slots. \n**Invocation Condition:** Invoke this tool *only if* the `get_next_appointment` tool was called and it returned `null` (or an empty response), indicating no future appointment is scheduled.",
   "parameters": {
     "type": "object",
     "properties": {}
   }
 },
 {
   "name": "schedule_appointment",
   "description": "Books a new appointment for a client at a specific date and time. \n**Invocation Condition:** Invoke this tool *only after* `get_available_appointments` has been called, a list of openings has been presented to the client, and the client has *explicitly confirmed* which specific date and time they want to book.",
   "parameters": {
     "type": "object",
     "properties": {
       "client_id": {
         "type": "string",
         "description": "The unique ID of the client."
       },
       "appointment_datetime": {
         "type": "string",
         "description": "The chosen appointment slot in ISO 8601 format (e.g., '2025-10-30T14:30:00')."
       }
     },
     "required": ["client_id", "appointment_datetime"]
   }
 }
]
```

## 更多資訊

如需使用 Gemini Live API 的詳細資訊，請參閱：

- [Gemini Live API 概覽頁面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt)
- [Gemini Live API 參考指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/live-api.md.txt)
- [啟動及管理即時工作階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session.md.txt)
- [設定語言與語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-language-voice.md.txt)
- [設定 Gemini 功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-gemini-capabilities.md.txt)
- [Gemini Live API Service Skill](https://github.com/google/skills/blob/main/skills/cloud/gemini-live-api/SKILL.md)
