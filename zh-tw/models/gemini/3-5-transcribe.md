---
title: "Gemini 3.5 Transcribe"
original_title: "Gemini 3.5 Transcribe"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-transcribe"
lastmod: "2026-12-04T20:25:38+00:00"
---

Gemini 3.5 Transcribe 是 Google 用於將多種語言的語音轉換為文字的模型，透過 Agent Platform 提供。奠基於 Gemini 的音訊理解能力，它提供低延遲、準確的轉錄功能，並具備以話語為單位的語言偵測、說話者分離、單字層級時間戳記、[智慧轉錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-transcribe.md.txt#transcription-modes)與自訂詞彙語音偏置。

Gemini 3.5 Transcribe 是主要的音訊轉錄工作主力，在深度推理的多模態模型與高度最佳化的語音轉文字工作流程之間取得平衡。

如需開始使用，請查看 [Gemini 3.5 Transcribe 入門筆記本](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/audio/speech/getting-started/gemini_3_5_transcribe.ipynb)。

它支援兩種主要運作方式：

- **串流（即時）轉錄：** 使用 `gemini-3.5-transcribe-live` 模型串流音訊，並即時逐步接收轉錄結果。
- **同步轉錄：** 使用 `gemini-3.5-transcribe` 模型，在單一請求中轉錄完整的預錄音訊檔案。

## 功能支援與限制

Gemini 3.5 Transcribe 在其兩個端點上支援下列功能：

| 功能 | 即時串流（`gemini-3.5-transcribe-live`） | 音訊檔案處理（`gemini-3.5-transcribe`） | 發布階段 | 備註／限制 |
|---|---|---|---|---|
| **語言自動偵測** | 支援（85 種以上語言） | 支援（85 種以上語言） | 支援 | 包括工作階段中途的語碼混合。 |
| **話語層級時間戳記** | 支援 | 不支援 | 支援 |   |
| **單字層級時間戳記** | 不支援 | 支援 | 實驗性 | 會降低轉錄準確度。 |
| **自訂詞彙偏置** | 支援（最多 1000 個詞彙） | 支援（最多 1000 個詞彙） | 支援 | 使用者通常在最多 100 個詞彙時能獲得最佳結果。 |
| **智慧聽寫與格式設定** | 支援（搭配手動端點偵測） | 支援 | 實驗性 | 包括贅字移除與考量意圖的英數字元格式設定。即時串流請搭配[手動端點偵測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-transcribe.md.txt#smart-live-manual-endpointing)使用。 |
| **端點偵測靈敏度等級** | 支援 | 不支援 | 支援 | 控制自動語音活動偵測（VAD）的[語音開始與語音結束靈敏度](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-transcribe.md.txt#sensitivity_levels)。 |
| **說話者分離** | 不支援 | 支援（最多 8 位說話者） | 實驗性 | 3 位以上說話者的歸屬為實驗性功能。 |
| **音訊長度上限** | 最多 10 分鐘 | 最多 15 分鐘 | 支援 | 啟用說話者分離或時間戳記等功能時，檔案處理限制為 15 分鐘。 |
| **語音編輯（`source_text`）** | 支援（搭配 `SMART` 模式與手動端點偵測） | 支援（搭配 `SMART` 模式） | 實驗性 | 設定 `mode="SMART"` 時預設啟用。最多可接受 64 KB 的現有 `source_text`，以口述指令進行編輯、重寫或重新格式化。與單字層級時間戳記及說話者分離不相容。 |

## 轉錄模式

Gemini 3.5 Transcribe 透過 `AudioTranscriptionConfig` 中的 `mode` 參數支援兩種轉錄模式：

- **`VERBATIM`（預設）：** 傳回所說內容一字不漏的精確轉錄，保留原始贅字（"um"、"uh"、"like"、"you know"）、重複、停頓與說錯重說的部分。
- **`SMART`（智慧轉錄）：** 透過智慧後處理，讓轉錄結果更易於閱讀：
  - **不流暢內容移除：** 去除對話贅字、口吃與說錯重說的部分。
  - **行內自我修正：** 直接解決口語中的修正（例如 *"Let's meet on Tuesday, actually no, Wednesday at two"* 變成 *"Let's meet on Wednesday at 2:00 PM"*）。
  - **自動結構化格式設定：** 自動將口述想法整理成段落、編號清單、項目符號清單，以及格式化的日期、貨幣與數字。
  - **文法清理：** 套用自然的標點符號、句子大小寫與流暢度。

| 口述音訊 | `VERBATIM` 輸出 | `SMART`（智慧轉錄）輸出 |
|---|---|---|
| "Um, so for the meeting, I think we should, uh, invite Alice and, wait no, Bob and Carol." | "Um so for the meeting I think we should uh invite Alice and wait no Bob and Carol." | "For the meeting, I think we should invite Bob and Carol." |
| "First item review budget second item finalize timeline third item send recap" | "first item review budget second item finalize timeline third item send recap" | "1. Review budget 2. Finalize timeline 3. Send recap" |

> [!NOTE]
> **注意：** 智慧轉錄（`SMART`）與 `word_timestamp` 及 `diarization` 不相容。若您需要單字層級時間戳記或說話者分離，請使用 `VERBATIM` 模式。

## 即時串流轉錄

`BidiGenerateContent (Live) API` 在您將小段音訊串流至模型的同時保持連線開啟，並在轉錄結果產生時逐步接收。此方式用於近即時字幕或麥克風輸入的轉錄。

如需在不撰寫任何程式碼的情況下試用串流轉錄，請在 Agent Studio 的 Gemini Live API 頁面開啟
`gemini-3.5-transcribe-live`，接著錄製或上傳音訊，
並觀看轉錄文字即時串流回傳。

[在 Agent Studio 中試用 Gemini 3.5 Transcribe](https://console.cloud.google.com/agent-platform/studio/multimodal-live?model=gemini-3.5-transcribe-live)

如需轉錄串流音訊，請建立一個 `LiveConnectConfig`，並將 `response_modalities` 設為 `["TEXT"]`，同時設定您的 `input_audio_transcription` 組態。

```python
import asyncio
from google import genai
from google.genai import types

client = genai.Client(enterprise=True, project=PROJECT_ID, location=LOCATION)

config = types.LiveConnectConfig(
    response_modalities=["TEXT"],
    input_audio_transcription=types.AudioTranscriptionConfig(
        language_codes=["it-IT", "en-US"],
    ),
)

async def streaming_main(audio_file, config):
    # Connect to the Live API session
    async with client.aio.live.connect(model="gemini-3.5-transcribe-live", config=config) as session:
        # In a complete implementation, you would chunk the audio and send via:
        # await session.send_realtime_input(audio=types.Blob(data=data, mime_type="audio/pcm;rate=16000"))
        # await session.send_realtime_input(audio_stream_end=True)

        async for message in session.receive():
            if message.server_content:
                server_content = message.server_content

                # Track the active interim segment
                interim = server_content.interim_input_transcription
                if interim and interim.text:
                    print(f"Interim: {interim.text}")

                # Save final transcript and clear the interim
                final = server_content.input_transcription
                if final and final.text:
                    print(f"Final: {final.text}")
```

> [!NOTE]
> **注意：** 建立 Gemini Live API 連線時，用戶端必須先等到收到伺服器傳來的 `setup_complete` 訊息，才能開始串流音訊資料。在收到 `setup_complete` 之前就送出音訊請求，可能導致工作階段意外取消，並可能產生空白的轉錄結果，在短音訊片段上尤其如此。

### 調整端點偵測靈敏度

Agent Platform 讓您能針對串流與即時應用程式，使用
`gemini-3.5-transcribe-live` 控制延遲與準確度之間的取捨。依預設，辨識模型使用
自動語音活動偵測（VAD），並在偵測到語音後等待一小段靜默，
才提交最終的 `input_transcription`
片段。這有助於確保使用者已說完完整的句子或
詞組，以略微延遲最終回應為代價，最大化準確度。

對於語音命令或語音機器人等時間敏感的應用程式，您可以調整 `AutomaticActivityDetection` 中的
`start_of_speech_sensitivity`、`end_of_speech_sensitivity`、
`prefix_padding_ms` 與 `silence_duration_ms`，
以偵測語音起始、過濾背景噪音，或更快完成轉錄。
（若您需要由用戶端控制回合邊界而非自動 VAD，請使用
[手動端點偵測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-transcribe.md.txt#smart-live-manual-endpointing)。）靈敏度等級僅適用於
使用自動 VAD 的即時串流轉錄（`gemini-3.5-transcribe-live`），
不支援同步音訊檔案處理（`gemini-3.5-transcribe`）。

> [!NOTE]
> **注意：** 若使用者在說話時短暫停頓，提高語音結束靈敏度或降低 `silence_duration_ms` 以減少延遲，可能導致系統「打斷」使用者並提早提交轉錄結果。

### 靈敏度等級

當您在 `RealtimeInputConfig` 中使用自動 VAD 時，可以依您的使用情境在 `AutomaticActivityDetection` 中設定下列參數：

- **語音開始靈敏度（`start_of_speech_sensitivity`）：** 控制模型偵測語音開始的積極程度。
  - `START_SENSITIVITY_UNSPECIFIED`：使用預設的語音開始靈敏度。
  - `START_SENSITIVITY_HIGH`：更頻繁地偵測語音開始。最佳化目標是盡快捕捉輕聲語音或簡短話語，例如單字命令。此設定可能會增加在嘈雜環境中的誤觸發。
  - `START_SENSITIVITY_LOW`：較不頻繁地偵測語音開始。針對嘈雜環境最佳化，以減少背景聲音造成的誤觸發。
- **語音結束靈敏度（`end_of_speech_sensitivity`）：** 控制模型結束已偵測語音並提交最終轉錄的速度。
  - `END_SENSITIVITY_UNSPECIFIED`：使用預設的語音結束靈敏度。
  - `END_SENSITIVITY_HIGH`：更頻繁地結束已偵測的語音。針對簡短話語最佳化，例如單句或「Remind me to call the dentist tomorrow」這類命令。此設定可減少語音停止後的等待時間，在維持合理的句子層級準確度的同時提供更快的回應。
  - `END_SENSITIVITY_LOW`：較不頻繁地結束已偵測的語音。針對長篇聽寫以及詞組之間停頓較久的說話者最佳化，有助於避免話語被過早截斷，代價是較高的延遲。
- **前置填充（`prefix_padding_ms`）：** 模型提交語音開始之前所需的已偵測語音持續時間（以毫秒為單位）。較低的值能更快捕捉簡短話語，較高的值則有助於過濾點擊聲或爆裂聲等短暫噪音尖峰。
- **靜默持續時間（`silence_duration_ms`）：** 模型提交語音結束之前所需的連續靜默持續時間（以毫秒為單位）。較低的值能在語音停止後更快完成轉錄，較高的值則允許句中較長的自然停頓而不切分話語。

```python
import asyncio
from google import genai
from google.genai import types

client = genai.Client(enterprise=True, project=PROJECT_ID, location=LOCATION)

config = types.LiveConnectConfig(
    response_modalities=["TEXT"],
    realtime_input_config=types.RealtimeInputConfig(
        automatic_activity_detection=types.AutomaticActivityDetection(
            start_of_speech_sensitivity=types.StartSensitivity.START_SENSITIVITY_LOW,
            end_of_speech_sensitivity=types.EndSensitivity.END_SENSITIVITY_HIGH,
            prefix_padding_ms=200,
            silence_duration_ms=500,
        ),
    ),
    input_audio_transcription=types.AudioTranscriptionConfig(
        language_codes=["en-US"],
    ),
)

async def streaming_with_sensitivity(audio_file, config):
    # Connect to the Live API session
    async with client.aio.live.connect(
        model="gemini-3.5-transcribe-live", config=config
    ) as session:
        # In a complete implementation, you would chunk the audio and send via:
        # await session.send_realtime_input(
        #     audio=types.Blob(data=data, mime_type="audio/pcm;rate=16000")
        # )
        # await session.send_realtime_input(audio_stream_end=True)

        async for message in session.receive():
            if message.server_content:
                server_content = message.server_content

                # Track the active interim segment
                interim = server_content.interim_input_transcription
                if interim and interim.text:
                    print(f"Interim: {interim.text}")

                # Save final transcript and clear the interim
                final = server_content.input_transcription
                if final and final.text:
                    print(f"Final: {final.text}")
```

### 使用 `SMART` 模式與手動端點偵測的即時轉錄

將 `SMART` 模式用於即時串流轉錄（`gemini-3.5-transcribe-live`）時，您應使用**手動端點偵測**（手動語音活動偵測）而非自動 VAD。由於 `SMART` 模式會套用話語層級的後處理——例如解決行內自我修正、整理清單或段落結構——自動 VAD 可能會在自然停頓時過早切分使用者的想法。

如需設定手動端點偵測，請在 `RealtimeInputConfig` 中停用 `automatic_activity_detection`，並使用 `activity_start` 與 `activity_end` 明確標示使用者語音回合的開始與結束：

```python
config = types.LiveConnectConfig(
    response_modalities=["TEXT"],
    realtime_input_config=types.RealtimeInputConfig(
        automatic_activity_detection=types.AutomaticActivityDetection(
            disabled=True,
        ),
    ),
    input_audio_transcription=types.AudioTranscriptionConfig(
        mode="SMART",
    ),
)

async with client.aio.live.connect(
    model="gemini-3.5-transcribe-live", config=config
) as session:
    # Signal start of speech turn
    await session.send_realtime_input(activity_start=types.ActivityStart())

    # Stream audio chunks...
    await session.send_realtime_input(
        audio=types.Blob(data=audio_bytes, mime_type="audio/pcm;rate=16000")
    )

    # Signal end of speech turn so SMART mode can process the complete utterance
    await session.send_realtime_input(activity_end=types.ActivityEnd())
```

### 即時語音編輯

在搭配 `mode="SMART"` 與手動端點偵測（`automatic_activity_detection.disabled=True`）使用 `gemini-3.5-transcribe-live` 時，每個工作階段回合都會啟用語音編輯：

- **空白起點**：在 `LiveConnectConfig` 欄位中省略 `source_text`，從空白狀態開始聽寫。後續的口述修正或格式設定指令會自動編輯累積的工作階段轉錄內容。
- **預載起點**：在工作階段設定期間，於 `input_audio_transcription` 中傳入初始 `source_text`（最多 64 KB），讓第一個口述回合立即編輯既有的文字。
- **狀態延續**：與同步請求不同，Live 工作階段會保留最新定稿的 `input_transcription`，作為下一個回合的有效文字上下文——您不需要在回合之間重新傳送 `source_text`。若使用者在語音回合之間用鍵盤手動編輯文字緩衝區，請關閉目前的工作階段，並開啟一個以更新後緩衝區作為 `source_text` 預載的新工作階段。

```python
import asyncio
from google import genai
from google.genai import types

client = genai.Client(enterprise=True, project=PROJECT_ID, location=LOCATION)

config = types.LiveConnectConfig(
    response_modalities=["TEXT"],
    realtime_input_config=types.RealtimeInputConfig(
        automatic_activity_detection=types.AutomaticActivityDetection(
            disabled=True,
        ),
    ),
    input_audio_transcription=types.AudioTranscriptionConfig(
        mode="SMART",
        source_text="Draft agenda: 1. Q3 metrics 2. Hiring plan",
    ),
)

async def live_voice_edit(audio_bytes: bytes):
    async with client.aio.live.connect(
        model="gemini-3.5-transcribe-live",
        config=config,
    ) as session:
        # Signal start of spoken edit command
        await session.send_realtime_input(activity_start=types.ActivityStart())

        # Stream 16kHz mono PCM audio chunks
        await session.send_realtime_input(
            audio=types.Blob(data=audio_bytes, mime_type="audio/pcm;rate=16000")
        )

        # Signal end of utterance so SMART mode finalizes the edited text
        await session.send_realtime_input(activity_end=types.ActivityEnd())

        async for message in session.receive():
            if message.server_content and message.server_content.input_transcription:
                # Contains the full updated text after applying the voice edit
                print(f"Updated text: {message.server_content.input_transcription.text}")
```

## 同步轉錄

您可以使用標準的 `generate_content` 方法，轉錄已錄製完成的完整音訊檔案。透過在 `GenerateContentConfig` 內建立 `AudioTranscriptionConfig` 來設定參數。

### 單字層級時間戳記

設定 `word_timestamp=True` 會傳回單字層級的時間資訊。回應的 `audio_transcription.words` 清單包含每個辨識出的單字，以及其 `start_offset` 與 `end_offset`。

```python
from google import genai
from google.genai import types

# Initialize the client
client = genai.Client(enterprise=True, project=PROJECT_ID, location=LOCATION)

with open("input.wav", "rb") as f:
    audio_bytes = f.read()

response = client.models.generate_content(
    model="gemini-3.5-transcribe",
    contents=[
        types.Part.from_bytes(
            data=audio_bytes,
            mime_type="audio/wav",
        ),
    ],
    config=types.GenerateContentConfig(
        audio_transcription_config=types.AudioTranscriptionConfig(
            word_timestamp=True,
        ),
    ),
)

parts = getattr(response, "parts", []) or []
if parts and (audio_tx := getattr(parts[0], "audio_transcription", None)):
    for w in getattr(audio_tx, "words", []) or []:
        print(f"[{w.start_offset} - {w.end_offset}] {w.word}")

if text := "".join(p.text for p in parts if getattr(p, "text", None)):
    print(f"**{text}**")
```

### 說話者分離與自訂詞彙

設定 `diarization=True` 會要求模型識別並標示個別說話者。您也可以提供 `custom_vocabulary` 欄位，內含一組詞組清單，讓 `Gemini 3.5 Transcribe` 偏向辨識特定詞彙。當同時使用 `language_codes` 指定語言時，模型通常能更可靠地遵循自訂詞彙指示。

```python
response = client.models.generate_content(
    model="gemini-3.5-transcribe",
    contents=[
        types.Part.from_uri(
            file_uri="gs://cloud-samples-data/generative-ai/audio/coffee_order.wav",
            mime_type="audio/wav",
        ),
    ],
    config=types.GenerateContentConfig(
        audio_transcription_config=types.AudioTranscriptionConfig(
            diarization=True,
            language_codes=["en-US"],
            custom_vocabulary=["oatmilk", "oz"],
        ),
    ),
)

parts = getattr(response, "parts", []) or []
for p in parts:
    audio_tx = getattr(p, "audio_transcription", None)
    speaker = getattr(audio_tx, "speaker_label", "UNKNOWN") if audio_tx else "UNKNOWN"
    text = getattr(p, "text", "") or (getattr(audio_tx, "text", "") if audio_tx else "")

    if text:
        print(f"**{speaker}**: {text}")
```

### 使用 `SMART` 模式的同步轉錄

```python
response = client.models.generate_content(
    model="gemini-3.5-transcribe",
    contents=[
        types.Part.from_bytes(
            data=audio_bytes,
            mime_type="audio/wav",
        ),
    ],
    config=types.GenerateContentConfig(
        audio_transcription_config=types.AudioTranscriptionConfig(
            mode="SMART",
        ),
    ),
)
```


### 同步語音編輯

只要設定 `mode="SMART"`，語音編輯預設即為啟用。除了在全新聽寫期間清理口述的不流暢內容與行內自我修正之外，您還可以在 `source_text` 中傳入既有文字（最多 64 KB），讓模型直接對該草稿套用口述的編輯、重寫或格式設定指示。

`gemini-3.5-transcribe` 不會傳回差異內容，而是會在 `response.text` 中傳回完整的更新後文字。由於 `generate_content` 請求是無狀態的，如需實作多輪語音編輯，請在下一個請求中將前一輪的輸出傳回作為 `source_text`：

```python
from google import genai
from google.genai import types

client = genai.Client(enterprise=True, project=PROJECT_ID, location=LOCATION)

current_text = "The project sync is scheduled for Tuesday at 2 PM in Room 4B."

with open("edit_instruction.wav", "rb") as f:
    audio_bytes = f.read()

# Example spoken audio: "Change Tuesday to Wednesday and make it sound more formal."
response = client.models.generate_content(
    model="gemini-3.5-transcribe",
    contents=[
        types.Part.from_bytes(
            data=audio_bytes,
            mime_type="audio/wav",
        ),
    ],
    config=types.GenerateContentConfig(
        audio_transcription_config=types.AudioTranscriptionConfig(
            mode="SMART",
            source_text=current_text,
        ),
    ),
)

updated_text = response.text
print(updated_text)
```

## 語言支援

Gemini 3.5 Transcribe 支援下列語言與 BCP-47 語言代碼：

| 語言 | BCP-47 代碼 | 支援狀態 | 語言 | BCP-47 代碼 | 支援狀態 |
|---|---|---|---|---|---|
| 南非荷蘭語 | `af-ZA` | 實驗性 | 日語 | `ja-JP` | 支援 |
| 阿姆哈拉語 | `am-ET` | 實驗性 | 爪哇語 | `jv-ID` | 實驗性 |
| 阿拉伯語（埃及） | `ar-EG` | 實驗性 | 維德角克里奧爾語 | `kea-CV` | 實驗性 |
| 亞美尼亞語 | `hy-AM` | 實驗性 | 卡納達語 | `kn-IN` | 實驗性 |
| 阿薩姆語 | `as-IN` | 實驗性 | 哈薩克語 | `kk-KZ` | 實驗性 |
| 亞塞拜然語 | `az-AZ` | 實驗性 | 韓語 | `ko-KR` | 支援 |
| 白俄羅斯語 | `be-BY` | 實驗性 | 吉爾吉斯語 | `ky-KG` | 實驗性 |
| 孟加拉語（孟加拉） | `bn-BD` | 實驗性 | 拉脫維亞語 | `lv-LV` | 實驗性 |
| 孟加拉語（印度） | `bn-IN` | 實驗性 | 林加拉語 | `ln-CD` | 實驗性 |
| 波士尼亞語 | `bs-BA` | 實驗性 | 立陶宛語 | `lt-LT` | 實驗性 |
| 保加利亞語 | `bg-BG` | 實驗性 | 馬其頓語 | `mk-MK` | 實驗性 |
| 保加利亞語（阿羅馬尼亞語） | `rup-BG` | 實驗性 | 馬來語 | `ms-MY` | 實驗性 |
| 緬甸語 | `my-MM` | 實驗性 | 馬拉雅拉姆語 | `ml-IN` | 實驗性 |
| 粵語（繁體） | `yue-Hant-HK` | 實驗性 | 馬爾他語 | `mt-MT` | 實驗性 |
| 加泰隆尼亞語 | `ca-ES` | 支援 | 國語中文（簡體） | `cmn-Hans-CN` | 支援 |
| 宿霧語 | `ceb` | 實驗性 | 馬拉地語 | `mr-IN` | 實驗性 |
| 中部高棉語 | `km-KH` | 實驗性 | 蒙古語 | `mn-MN` | 實驗性 |
| 克羅埃西亞語 | `hr-HR` | 支援 | 尼泊爾語 | `ne-NP` | 實驗性 |
| 捷克語 | `cs-CZ` | 實驗性 | 挪威語 | `nb-NO` | 實驗性 |
| 丹麥語 | `da-DK` | 支援 | 奧里亞語 | `or-IN` | 實驗性 |
| 荷蘭語 | `nl-NL` | 支援 | 波蘭語 | `pl-PL` | 支援 |
| 英語（澳洲） | `en-AU` | 支援 | 葡萄牙語（巴西） | `pt-BR` | 支援 |
| 英語（英國） | `en-GB` | 支援 | 葡萄牙語（葡萄牙） | `pt-PT` | 支援 |
| 英語（印度） | `en-IN` | 支援 | 旁遮普語 | `pa-IN` | 實驗性 |
| 英語（美國） | `en-US` | 支援 | 旁遮普語（古木基文字） | `pa-Guru-IN` | 實驗性 |
| 愛沙尼亞語 | `et-EE` | 實驗性 | 羅馬尼亞語 | `ro-RO` | 支援 |
| 法爾西語 | `fa-IR` | 實驗性 | 俄語 | `ru-RU` | 支援 |
| 菲律賓語 | `fil-PH` | 實驗性 | 塞爾維亞語 | `sr-RS` | 實驗性 |
| 芬蘭語 | `fi-FI` | 支援 | 信德語（阿拉伯文字） | `sd-Arab-IN` | 實驗性 |
| 法語 | `fr-FR` | 支援 | 斯洛伐克語 | `sk-SK` | 實驗性 |
| 法語（加拿大） | `fr-CA` | 支援 | 斯洛維尼亞語 | `sl-SI` | 實驗性 |
| 加利西亞語 | `gl-ES` | 實驗性 | 西班牙語（拉丁美洲） | `es-419` | 實驗性 |
| 喬治亞語 | `ka-GE` | 實驗性 | 西班牙語（西班牙） | `es-ES` | 支援 |
| 德語 | `de-DE` | 支援 | 西班牙語（美國） | `es-US` | 支援 |
| 希臘語 | `el-GR` | 支援 | 斯瓦希里語（肯亞） | `sw-KE` | 實驗性 |
| 古吉拉特語 | `gu-IN` | 實驗性 | 瑞典語 | `sv-SE` | 支援 |
| 豪薩語 | `ha-NG` | 實驗性 | 塔吉克語 | `tg-TJ` | 實驗性 |
| 希伯來語 | `he-IL` | 實驗性 | 泰盧固語 | `te-IN` | 實驗性 |
| 印地語 | `hi-IN` | 支援 | 泰語 | `th-TH` | 實驗性 |
| 匈牙利語 | `hu-HU` | 實驗性 | 土耳其語 | `tr-TR` | 支援 |
| 冰島語 | `is-IS` | 實驗性 | 烏克蘭語 | `uk-UA` | 支援 |
| 印尼語 | `id-ID` | 實驗性 | 烏茲別克語 | `uz-UZ` | 實驗性 |
| 義大利語 | `it-IT` | 支援 | 越南語 | `vi-VN` | 支援 |

## 區域可用性

Gemini 3.5 Transcribe 可在下列 Google Cloud 位置使用：

| 端點 | Google Cloud 位置 | 發布就緒狀態 |
|---|---|---|
| `gemini-3.5-transcribe` | `global` | 支援 |
| `gemini-3.5-transcribe` | `us` | 支援 |
| `gemini-3.5-transcribe` | `eu` | 支援 |
| `gemini-3.5-transcribe-live` | `global` | 支援 |
| `gemini-3.5-transcribe-live` | `us` | 支援 |
| `gemini-3.5-transcribe-live` | `eu` | 支援 |

## 最佳做法

- **提供乾淨的音訊：** 確保錄音中的人聲分離清晰，並避免嚴重的削波失真。
- **在已知語言時提供語言提示：** 若您預先知道音訊的語言，請指定 `language_codes` 以最大化準確度。
- **精準鎖定自訂詞彙：** 在 `custom_vocabulary` 中只放入獨特的領域詞彙、品牌名稱或專有名詞，而非日常常見詞語。
- **在即時轉錄中將 `SMART` 模式搭配手動端點偵測使用：** 停用自動 VAD（`automatic_activity_detection`），並明確送出 `activity_start` 與 `activity_end` 訊號，讓模型能對完整話語套用不流暢內容移除、自我修正與格式設定。


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/studio/multimodal-live?model=gemini-3.5-transcribe-live)


[定價](https://cloud.google.com/model-garden/pricing)

| 模型 ID | `['gemini-3.5-transcribe', 'gemini-3.5-transcribe-live']` ||
| 模態 | 文字 僅供輸出 圖片 不支援 音訊 僅輸入 影片 不支援 ||
| 功能 | - [思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) 不支援 - [系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction.md.txt) 不支援 - [結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) 不支援 - [上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) 不支援 - [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt) 不支援 - [微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt) 不支援 - [代理式影片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt#agentic-video-processing) 不支援 ||
| 工具 | - [接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt) 不支援 - [程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt) 不支援 - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) 不支援 - [URL 上下文](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/url-context.md.txt) 不支援 - [電腦使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt) 不支援 ||
| API | - [GenerateContent API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt) 支援 - [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 不支援 - [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) 支援 - [Count Tokens API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count.md.txt) 不支援 - [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt) 不支援 ||
| 使用選項 | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 不支援 - [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) 不支援 - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) 支援 Standard PayGo - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) 不支援 - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) 不支援 ||
| 支援的區域 | **[模型可用性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)** | - 全球：`global` - 多區域：`us`、`eu` |
| 支援的區域 |
|---|---|---|
| **[ML 處理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt)** | - 美國：`Multi-region` - 歐洲：`Multi-region` |
| 詳情請參閱 [Security controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt)。 ||
