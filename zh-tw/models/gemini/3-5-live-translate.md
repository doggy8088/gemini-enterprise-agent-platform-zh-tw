---
title: "Gemini 3.5 Live Translate"
original_title: "Gemini 3.5 Live Translate"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-live-translate"
lastmod: "2026-12-04T20:25:38+00:00"
---

Gemini 3.5 Live Translate 透過 Gemini Enterprise Agent Platform 提供的 `gemini-3.5-live-translate-preview` 模型，支援 70 多種語言之間低延遲、即時的語音對語音翻譯。只要在 Gemini Live API 中設定翻譯選項，您就能串流輸入一種語言的音訊，並接收另一種語言的翻譯音訊輸出，實現流暢的即時語音對語音翻譯。

如需開始使用，請查看 [Gemini 3.5 Live Translate 入門筆記本](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/audio/speech/getting-started/gemini_3_5_live_translate.ipynb)

## 即時串流翻譯

`BidiGenerateContent`（Live）API 維持一個持續性的雙向 WebSocket 連線。您將原始音訊區塊串流至工作階段，並即時接收翻譯後的音訊區塊與選用的轉錄文字。

```python
import asyncio
from google import genai
from google.genai import types

# Initialize the client
client = genai.Client(enterprise=True, project=PROJECT_ID, location=LOCATION)

model = "gemini-3.5-live-translate-preview"
config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    input_audio_transcription=types.AudioTranscriptionConfig(),
    output_audio_transcription=types.AudioTranscriptionConfig(),
    translation_config=types.TranslationConfig(
        target_language_code="pl",
        echo_target_language=True,
    ),
)

async def streaming_translation(audio_stream_generator):
    async with client.aio.live.connect(model=model, config=config) as session:
        # In a complete implementation, stream audio chunks concurrently:
        # async for chunk in audio_stream_generator:
        #     await session.send_realtime_input(
        #         audio=types.Blob(data=chunk, mime_type="audio/pcm;rate=16000")
        #     )

        async for response in session.receive():
            if response.server_content:
                server_content = response.server_content

                if server_content.input_transcription:
                    print(f"Input transcript: {server_content.input_transcription.text}")

                if server_content.output_transcription:
                    print(f"Output transcript: {server_content.output_transcription.text}")

                if server_content.model_turn:
                    for part in server_content.model_turn.parts:
                        if part.inline_data:
                            translated_audio_chunk = part.inline_data.data
                            # Process or stream translated audio (24kHz PCM)
                            print(f"Received translated audio: {len(translated_audio_chunk)} bytes")
```

## 音訊規格

音訊串流格式為原始、小端序、16 位元線性 PCM：

- 輸入格式：16kHz 的 16 位元線性 PCM（單聲道、小端序）。

- 輸出格式：24kHz 的 16 位元線性 PCM（單聲道、小端序）。

- 串流區塊大小：建議使用 100ms 長度的區塊，以在吞吐量與延遲之間取得最佳平衡。

```python
# Streaming an audio chunk to an active session
await session.send_realtime_input(
    audio=types.Blob(
        data=pcm_bytes,
        mime_type="audio/pcm;rate=16000",
    )
)
```

## 設定

即時翻譯是透過將 `TranslationConfig` 附加至您的 `LiveConnectConfig` 來設定。

### 設定參數

- **`target_language_code`** *（string）*：所需輸出語言的 [BCP-47 語言代碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-live-translate.md.txt#supported-languages)（例如 `"pl"`、`"es"`、`"ja"`）。預設為 `"en"`。
- **`echo_target_language`** *（boolean）*：控制口語輸入已是目標語言時的行為：
  - `True`：模型會在輸出串流中重現並回放輸入語音。
  - `False`：當輸入與目標語言相同時，模型保持靜默。預設為 `False`。
- **`input_audio_transcription`** *（AudioTranscriptionConfig）*：選用。為傳入的來源音訊啟用同步文字轉錄。
- **`output_audio_transcription`** *（AudioTranscriptionConfig）*：選用。為傳出的翻譯音訊啟用同步文字轉錄。

### 系統指令

您可以在初始工作階段設定期間，使用 `system_instruction` 欄位（原始 WebSocket 設定訊息中為 `systemInstruction`）來引導模型翻譯語音的方式。使用系統指令指定下列事項：

- **領域詞彙與術語表**：定義專業術語、縮寫或專有名詞應如何翻譯或保留不譯。
- **正式程度與語域**：指定目標語氣、代名詞形式或受眾設定（例如在簡報中使用正式的單數或複數稱呼）。
- **說話者與聽眾脈絡**：提供有關場景與參與者的脈絡，讓模型準確保留直接稱呼。

```python
config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    system_instruction=(
        "You are translating a live conference presentation into Spanish. "
        "Use formal Spanish (usted/ustedes). Always translate 'deployment pipeline' "
        "as 'canalización de despliegue' and keep product names like 'Cloud Run' untranslated."
    ),
    translation_config=types.TranslationConfig(
        target_language_code="es",
    ),
)
```

## 限制

- **輸入模態**：翻譯僅支援音訊輸入，不支援文字輸入。
- **系統指令**：系統指令只能在初始 `setup` 訊息中設定。工作階段中途無法更新系統指令（包括透過 `clientContent` 或 `realtimeInput` 文字訊息），如要變更指令，請開始新的工作階段。僅支援用於引導翻譯行為且與 `target_language_code` 相符的指令；與 `target_language_code` 衝突、變更輸出格式或要求非翻譯工作的指令不受支援，可能會被忽略或降低翻譯輸出品質。
- **聲音複製**：聲音複製可能不一致。聲音可能在長時間停頓後轉變、根據語音開頭判斷錯誤的性別，或在快速的多人對話中固定在同一種聲音上。

> [!NOTE]
> **注意：** **開發人員責任**：開發人員有責任在需要時取得所有相關方的同意，且不得以違反適用法律、法規或第三方權利的方式使用 API。

- **語言偵測**：語言偵測在口音濃重、語言相近（例如西班牙語與葡萄牙語）或快速切換語言時可能有困難。
  - **注意**：這只會影響輸入轉錄；語言代碼與最終翻譯仍保持準確。
- **背景音訊**：模型會過濾噪音與音樂以產生清晰的語音，但並非所有背景音訊都能被忽略。
- **回放目標語言**：當 `echo_target_language` 設為 `True`（`echoTargetLanguage: true`）時，若輸入音訊已是目標語言，背景噪音或音樂可能會在翻譯音訊中造成瑕疵。

## 語言支援

Gemini 3.5 Live Translate 支援下列語言與 BCP-47 語言代碼：

| 語言 | BCP-47 代碼 | 語言 | BCP-47 代碼 |
|---|---|---|---|
| 南非荷蘭語 | `af` | 哈薩克語 | `kk` |
| 阿坎語 | `ak` | 高棉語 | `km` |
| 阿爾巴尼亞語 | `sq` | 盧安達語 | `rw` |
| 阿姆哈拉語 | `am` | 韓語 | `ko` |
| 阿拉伯語 | `ar` | 寮語 | `lo` |
| 亞美尼亞語 | `hy` | 拉脫維亞語 | `lv` |
| 亞塞拜然語 | `az` | 立陶宛語 | `lt` |
| 巴斯克語 | `eu` | 馬其頓語 | `mk` |
| 白俄羅斯語 | `be` | 馬來語 | `ms` |
| 孟加拉語 | `bn` | 馬拉雅拉姆語 | `ml` |
| 保加利亞語 | `bg` | 馬拉地語 | `mr` |
| 緬甸語 | `my` | 蒙古語 | `mn` |
| 加泰隆尼亞語 | `ca` | 尼泊爾語 | `ne` |
| 中文（簡體） | `zh-Hans` | 挪威語 | `no`, `nb` |
| 中文（繁體） | `zh-Hant` | 波斯語 | `fa` |
| 克羅埃西亞語 | `hr` | 波蘭語 | `pl` |
| 捷克語 | `cs` | 葡萄牙語（巴西） | `pt-BR` |
| 丹麥語 | `da` | 葡萄牙語（葡萄牙） | `pt-PT` |
| 荷蘭語 | `nl` | 旁遮普語 | `pa` |
| 英語 | `en` | 羅馬尼亞語 | `ro` |
| 愛沙尼亞語 | `et` | 俄語 | `ru` |
| 菲律賓語 | `fil` | 塞爾維亞語 | `sr` |
| 芬蘭語 | `fi` | 信德語 | `sd` |
| 法語 | `fr` | 僧伽羅語 | `si` |
| 加利西亞語 | `gl` | 斯洛伐克語 | `sk` |
| 喬治亞語 | `ka` | 斯洛維尼亞語 | `sl` |
| 德語 | `de` | 西班牙語 | `es` |
| 希臘語 | `el` | 巽他語 | `su` |
| 古吉拉特語 | `gu` | 斯瓦希里語 | `sw` |
| 豪薩語 | `ha` | 瑞典語 | `sv` |
| 希伯來語 | `he` | 坦米爾語 | `ta` |
| 印地語 | `hi` | 泰盧固語 | `te` |
| 匈牙利語 | `hu` | 泰語 | `th` |
| 冰島語 | `is` | 土耳其語 | `tr` |
| 印尼語 | `id` | 烏克蘭語 | `uk` |
| 義大利語 | `it` | 烏爾都語 | `ur` |
| 日語 | `ja` | 烏茲別克語 | `uz` |
| 爪哇語 | `jv` | 越南語 | `vi` |
| 卡納達語 | `kn` | 祖魯語 | `zu` |

## Live Agent 與 Live Translation

雖然兩者都使用 Gemini Live API，但 Live Translation 的心智模型與對話式即時代理程式互動不同：

| Live Agent | Live Translation |
|---|---|
| **扮演助理**：聆聽、推理並代表您採取行動。 | **扮演口譯員**：如同即時翻譯管線般運作。 |
| **輪流互動**：依賴停頓、意圖偵測與打斷處理。 | **連續串流處理**：在說話者說話時即時翻譯，無需等待輪次。 |
| **支援工具與代理程式**：原生支援函式呼叫、接地與一般指令。 | **僅支援翻譯**：針對低延遲翻譯進行最佳化；支援系統指令來引導翻譯，但不支援工具。 |
| **多模態輸入**：支援文字、音訊、影片與圖片輸入。 | **僅限音訊輸入**：輸入僅限音訊，以維持嚴格的即時延遲門檻。 |
| **精細設定**：設定生成、語音、工具與系統指令。 | **簡化設定**：設定 `target_language_code`、`echo_target_language` 與選用的 `system_instruction`。 |

## 最佳做法

- 維持一致的取樣：確保音訊輸入嚴格遵循 16kHz 單聲道 PCM，以避免音調偏移與音訊瑕疵。

- 處理聲學環境：雖然模型能過濾中等程度的環境噪音，但強烈的背景人聲或重疊的說話者可能會造成翻譯歧義。

- 依使用情境評估回放模式：在單向口譯設定中，將 `echo_target_language=False` 可在說話者已使用目標語言時，抑制不必要的重播。


[定價](https://cloud.google.com/model-garden/pricing)

| 模型 ID | `['gemini-3.5-live-translate-preview']` ||
| 模態 | 文字 僅供輸出 圖片 不支援 音訊 輸入與輸出 影片 不支援 ||
| 功能 | - [思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) 不支援 - [系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction.md.txt) 不支援 - [結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) 不支援 - [上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) 不支援 - [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt) 不支援 - [微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt) 不支援 - [代理式影片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt#agentic-video-processing) 不支援 ||
| 工具 | - [接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt) 不支援 - [程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt) 不支援 - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) 不支援 - [URL 上下文](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/url-context.md.txt) 不支援 - [電腦使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt) 不支援 ||
| API | - [GenerateContent API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt) 支援 - [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 不支援 - [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) 支援 - [Count Tokens API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count.md.txt) 不支援 - [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt) 不支援 ||
| 使用選項 | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 不支援 - [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) 不支援 - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) 支援 Standard PayGo - [Deferred 層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) 不支援 - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) 不支援 ||
| 支援的區域 | **[模型可用性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)** | - 全球：`global` |
| 版本 | - `gemini-3.5-live-translate-preview` - 發布階段：Preview - 發布日期：2026 年 8 月 ||
|---|---|---|
