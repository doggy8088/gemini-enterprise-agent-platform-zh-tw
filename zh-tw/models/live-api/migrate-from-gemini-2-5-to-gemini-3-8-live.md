---
title: "從 Gemini 2.5 遷移至 Gemini 3.8 Live"
original_title: "Migrate from Gemini 2.5 to Gemini 3.8 Live"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/migrate-from-gemini-2-5-to-gemini-3-8-live"
lastmod: "2026-11-20T00:25:30+00:00"
---

本文件說明從 Gemini 2.5 Flash Live API Native Audio 遷移至 Gemini 3.8 Live 時所需的變更。

## 函式呼叫變更

Gemini 2.5 Flash Live API Native Audio 伺服器允許非同步工具呼叫。相較之下，Gemini 3.8 Live 支援非同步函式呼叫，並有以下行為變更：

- 當函式宣告在設定中宣告 `behavior=BLOCKING` 時，Gemini 3.8 Live 支援阻斷式函式呼叫。若在阻斷式函式呼叫執行期間收到新的輸入，Gemini Live API 伺服器會取消目前的函式呼叫。

- `FunctionResponse` 的 `scheduling=interrupt` 選項行為有所變更：

  | `FunctionResponse` scheduling | Who is speaking | Gemini 2.5 Flash Live API Native Audio | Gemini 3.8 Live |
  |---|---|---|---|
  | interrupt | model | 立即停止正在回應的模型；播放工具的回應。 | 立即停止正在回應的模型；播放工具的回應。 |
  | interrupt | user | 立即中斷；蓋過使用者播放工具的回應。 | 等待使用者說完後，再播放工具的回應。 |

## 緩解重複掃描與函式呼叫重試

當工具未回傳任何結果時，Gemini 3.8 Live 有時會在單一輪次中連續發出重複的函式呼叫。這可能包括在回應之前，以不同參數重複嘗試、掃描二至五次。這種行為會增加首次音訊延遲（TTFA），並產生不正確的備援語音。

這些重複的連續函式呼叫，是 Gemini 3.8 Live 試圖解析查詢所致。當工具回傳無資訊或空的回應，例如 `{"results": [], "total_available": 0}` 或 `None` 時，模型無法區分「已永久耗盡」、「查詢窗口太窄」或「引數無效」。模型會嘗試放寬或改變查詢以改善結果，於是開始掃描。

請套用以下互補的做法：

- **回傳具資訊的函式回應**：每個工具回應都必須包含錯誤或結果的相關資訊，以引導 Gemini 3.8 Live 模型如何繼續處理。

  下表說明各種情況、模型應如何回應，以及協助模型所需的酬載範例：

  | Case | What the Model Should Do | Required Payload Content |
  |---|---|---|
  | Valid query that returns no results. Retrying won't help. | 停止搜尋，告知使用者，並提供替代方案。 | `status: 'no_results'`、`retryable: false`，以及清楚說明性的自然語言訊息。 |
  | Invalid or non-existent argument (for example, "wrong provider"). | 停止搜尋，並請使用者澄清或確認。 | `status: 'invalid_argument'`、`reason_code`、`retryable: false`，以及 `valid_options` 清單 |
  | Valid query that has an empty window. A wider query genuinely helps. | 執行一次合理的重試。 | `status: 'no_results_in_range'`、`retryable: true`，以及 `retry_hint` |

  以下範例展示一個酬載範例：呼叫了 `search_appointment`，但所有可能的日期都無法預約。使用者預期改試其他供應商，而不是掃描各個日期：

  ```python
  def search_appointment(vendor: str, date: Datetime):

  # BEFORE (Invites Sweeping):
  {
    "results": [],
    "total_available": 0
  }

  # AFTER - Exhausted / Dead End (Stops Sweeping):
  {
    "results": [],
    "status": "no_availability",
    "retryable": false,
    "message": "No appointments are available for this provider for the foreseeable future. Searching other dates will not surface anything; openings only come from cancellations.",
    "suggested_next_step": "offer_waitlist_or_a_different_provider"
  }

  # AFTER - Invalid Argument (Prompts User Clarification):
  {
    "results": [],
    "status": "invalid_argument",
    "reason": "no_such_provider",
    "retryable": false,
    "message": "There is no provider named 'Mr. Johnson'. Ask the caller to confirm the name.",
    "valid_options": ["Dr. Johnson", "Dr. Chen"]
  }
  ```

  以下範例展示當 `check_user_account` 未回傳任何完全相符結果時的處理方式。預期的結果是修改搜尋查詢，或將控制權交回使用者，而不是重試：

  ```python
  def check_user_account(user_name: str, phone_suffix: str):...

  # Checked user account but not existing
  # BEFORE: insufficient error information
  {
   "found": false,
   "matches": []
  }

  # AFTER: providing sufficient information to the LiveAPI to avoid further retries because the retries have been exhausted.
  {
   "status": "EXHAUSTED",
   "retryable": false,
   "search_criteria": {
     "name": "Alex Rivera",
     "phone_suffix": "4921"
   },
   "search_scope": "Checked active orders, archived accounts, and guest checkouts across all regions.",
   "guidance": "Exhaustive search completed with 0 matches. Do NOT retry with parameter substrings or variations. Inform the user that no account was found matching those details, and ask if they have an Order ID or billing email."
  }
  ```
- **系統指令重試政策**：以系統指令中的明確限制，輔助具資訊的回應：

      "When a tool returns no results, tell the user the result before calling the
      tool again. If a call fails for a reason fundamental to the arguments (for
      example, the entity does not exist), do not silently retry with variations;
      ask the user to clarify or confirm. You may broaden a query once when a
      result set is simply empty. Do not run repeated searches with different
      parameters on your own initiative. Hard cap: Never issue more than two
      consecutive function calls without saying something back to the user."

## 工作階段歷史交換

在 Gemini 2.5 Flash Live API Native Audio 中，`send_client_content` 用於在第一個輪次之前設定歷史種子，並在工作階段中途加入額外的歷史。

在 Gemini 3.8 Live 中，若您想使用 `send_client_content` 方法設定歷史種子，請在設定訊息的 `HistoryConfig` 區段中，將 `initial_history_in_client_content=True`。收到 `setup_complete` 之後，您便可以重複呼叫 `send_client_content` 來建立歷史，直到最後一則訊息將 `turn_complete=True` 為止。

## 工作階段中的系統指令與工具更新

在 Gemini 2.5 Flash Live API Native Audio 中，您可以在工作階段期間傳送帶有 `system` 角色的用戶端內容，來更新系統指令。

在 Gemini 3.8 Live 中，請改為在 Google Gen AI SDK 中呼叫 `send_context_update`，或透過 WebSocket 傳送 `context_update` 訊息。它可以取代系統指令、工具清單，或兩者皆取代。詳情請參閱[使用 Gemini 3.8 Live 更新系統指令與工具](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session.md.txt#update-context-3-8-live)。

## 模型行為差異

下表說明 Gemini 2.5 Flash Live API Native Audio 與 Gemini 3.8 Live 在音訊、多模態與輸出方面的模型行為差異：

| Feature | Gemini 2.5 Flash Live API Native Audio | Gemini 3.8 Live |
|---|---|---|
| Affective dialog | 透過 `enable_affective_dialog` 旗標支援。 | 預設一律啟用。 |
| Proactive audio | 透過 `proactivity` 旗標支援。 | 預設一律啟用。 |
| Image or video frame tokens | 每幀預設預算較低。 | 傳遞影像幀時一律支援 `media_resolution`。讓您在成本與準確度之間取得平衡。 |
| Transcription and content | 穩定的基準轉錄。 | 您可以加入 `custom_vocabulary`，為您的領域專用詞彙提供偏置，以提升準確度。 |

以下 Python 程式碼展示如何設定 `media_resolution` 與 `custom_vocabulary`：

```python
# Example: Setting media_resolution for image frames in Gemini 3.8 Live
from google import genai
from google.genai import types

client = genai.Client()

config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    media_resolution=types.MediaResolution.MEDIA_RESOLUTION_LOW,  # or MEDIA_RESOLUTION_LOW or MEDIA_RESOLUTION_MEDIUM
)

async with client.aio.live.connect(
    model="gemini-3.8-live",
    config=config,
) as session:
    # Send image frames with the configured resolution budget
    ...


# Example: Setting custom_vocabulary for domain-specific word biasing in Gemini 3.8 Live
from google import genai
from google.genai import types

client = genai.Client()

config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    input_audio_transcription=types.AudioTranscriptionConfig(
        custom_vocabulary=["Gemini", "MagicWord", "Lagrangian"],
    ),
)

async with client.aio.live.connect(
    model="gemini-3.8-live",
    config=config,
) as session:
    ...

```

## 第三方框架相容性

以下各節說明第三方框架如何與 Gemini 3.8 Live 搭配運作：

### LiveKit

LiveKit 的 Google 外掛程式 RealtimeModel 支援 Gemini 3.8 Live，但 LiveKit 的 Google 外掛程式不支援以下設定：

- `thinking_level`
- `enable_affective_dialog`
- `proactivity`

我們建議您在使用 LiveKit 的 Google 外掛程式時格外謹慎，因為它需要仔細調整才能與 Gemini 3.8 Live 搭配運作。

### Pipecat

Pipecat 支援 Gemini 3.8 Live，並有以下變更：

- Thinking Configuration：移除 thinking level，因為 Gemini 3.8 Live 不支援。

- Pipecat 使用 `GeminiLiveLLMService` 連接器之上的 `GoogleVertexLLMService`，來連線至 Agent Platform 端點。

## 線路層級的 token 使用量遙測

每個伺服器輪次都會回傳一個 `usage_metadata` 幀。這在 Gemini 2.5 Flash Live API Native Audio 與 Gemini 3.8 Live 之間是一致的。使用量中繼資料的分類更為細緻，例如快取的 token、工具使用的 token、不同模態中的 tokens 等等。

## 已知的模型限制與緩解措施

如需開發 Gemini 3.8 Live 應用程式時已知限制與緩解措施的相關資訊，請參閱[已知限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/troubleshooting#known-limitations)。

## 遷移檢查清單

以下是一份用戶端遷移檢查清單，供您從 Gemini 2.5 Flash Live API Native Audio 遷移至 Gemini 3.8 Live 時使用：

- 函式呼叫：

  - **Informative tool responses**：重構所有工具處理常式，使其回傳明確的狀態碼、可重試旗標與自然語言說明。切勿回傳裸的 `None` 或空的 `{}`。

  - **System instruction policy**：加入明確限制，禁止無聲的工具重試、在引數失敗時要求使用者確認，並限制連續工具呼叫的次數。

  - **Tool call ID matching**：確保 `FunctionResponse` 在每個工具回覆中都傳遞 `id=fc.id`。

  - **Function scheduling behavior change**：當使用者正在說話時，`scheduling=interrupt` 會降級為 `scheduling=when_idle`，以提供更流暢的使用者體驗。

- **Session: restrict `send_client_content`**：使用 `send_client_content`，並提供合理的 `HistoryConfig` 來設定初始歷史。

- **Session: update context with `context_update`**：將工作階段中使用 `system` 角色的系統指令更新，改為在 Google Gen AI SDK 中呼叫 `send_context_update`，或透過 WebSocket 傳送 `context_update` 訊息。

- **Thinking: purge prompt-level thinking hacks**：為避免音訊遺失，請移除所有試圖強制逐步思考結構或 token 限制的提示詞文字。
