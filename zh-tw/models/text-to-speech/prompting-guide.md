---
title: "提示詞指南"
original_title: "Prompting Guide"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/prompting-guide"
lastmod: "2026-11-20T00:25:09+00:00"
---

本頁說明使用 [Gemini 3.8 Flash TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts.md.txt) 與 [Gemini 3.8 Flash-Lite TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts.md.txt) 時撰寫提示詞的最佳做法。

如需請求語法與程式碼範例，請參閱 [Gemini TTS 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt)。

Gemini 3.8 TTS 模型會將 `text` 欄位視為逐字稿。持續性的回合層級指示放在 `speech_metadata` 中，特定時間點的語音事件則行內寫入逐字稿。下列請求結合了回合層級的 `style` 與行內語音標籤和停頓：

```json
{
  "contents": [{
    "role": "user",
    "parts": [{
      "text": "Wait... <short pause> did you hear that? <gasp> Someone's at the door.",
      "speechMetadata": {"style": "whispered, nervous"}
    }]
  }],
  "generationConfig": {
    "responseModalities": ["AUDIO"],
    "speechConfig": {"voiceConfig": {"voice": "Kore"}}
  }
}
```

## style 欄位與行內標籤的區別

請依範圍拆分您的演繹指示：

- **回合層級的表達方式（`speech_metadata.style`）**：將持續性的表達屬性（例如情緒、韻律、整體節奏或表達風格，如 `"whispering"`、`"out of breath"`、`"muttering"` 或 `"sarcastic"`）放在 `speech_metadata` 的 `style` 欄位中。若要在各回合間建立穩定的角色與演繹，請預先在[語音設計](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt)中設計角色形象，`style` 僅用於選用的回合層級微調。
- **特定時間點的事件（行內標籤）**：將瞬間的非語音發聲、呼吸或停頓，以角括號行內寫入逐字稿中（`<cough>`、`<breath>`、`<sigh>`、`<short pause>`）。使用角括號（`<...>`）可獲得最高的音訊品質，且應以人類發聲為主，而非非人聲的音效。

| 範圍 | 放置位置 | 範例 |
|---|---|---|
| **回合層級**（在整個回合中持續） | `speech_metadata.style` | `"angry tone"`、`"speaking rapidly"`、`"out of breath"`、`"whispers"`、`"sarcastic"` |
| **特定時間點**（在特定詞語處發生） | 行內寫入 `text`（`<...>`） | `"<cough> Thank you all for coming tonight! <throat-clearing> As I was saying..."` |

## 節奏與停頓

您可以從三個層級控制節奏與靜默：

- **標點符號與省略號**：使用逗號、破折號（`--`）與省略號（`...`）營造自然的遲疑。
- **行內停頓標籤**：在講者應停頓處插入 `<short pause>` 或 `<long pause>`。例如：`"Hold on, let me think... <short pause> Alright, I've got it."`
- **回合層級的節奏**：在 `speech_metadata` 中設定 `"style": "speaking rapidly"` 或 `"style": "speaking slowly"`，以控制整個回合的說話速度。

## 韻律與音高

使用 `speech_metadata.style` 控制整個回合的韻律、音高與語調。例如 `"style": "high pitch, cheerful and excited inflection"` 或 `"style": "monotone and flat"`。如果情緒在對話中途轉變，請將腳本拆分為獨立的回合，每個回合各自設定 `style`。

## 強調

在逐字稿中將詞語大寫，並搭配標點符號與行內標籤，即可加以強調。例如：`"This is a VERY important point!"` 或 `"It was a VERY long day <sigh> ... nobody listens anymore."`

## 發聲爆發音與非語音聲音

將非語音的人類發聲以角括號（`<...>`）行內放在聲音應出現的位置。請使用人類發聲，而非掌聲等非人聲音效。建議的語音標籤包括：

| 標籤 | 標籤 | 標籤 | 標籤 |
|---|---|---|---|
| `<argh>` | `<breath>` | `<heavy breath>` | `<exhales>` |
| `<cackle>` | `<cheer>` | `<chuckle>` / `<chuckles>` | `<cough>` |
| `<cry>` | `<gasp>` | `<giggle>` | `<groan>` |
| `<growl>` | `<grunt>` | `<grr>` | `<hiss>` |
| `<laugh>` / `<laughter>` | `<moan>` | `<pant>` | `<pff>` / `<phew>` |
| `<scream>` | `<shout>` | `<shriek>` | `<sigh>` / `<sighs>` |
| `<sneeze>` | `<snicker>` | `<snort>` | `<sob>` |
| `<throat-clearing>` | `<tsk>` | `<whimper>` | `<whispers>` / `<whispering>` |
| `<yawn>` | `<short pause>` | `<long pause>` |   |

> [!NOTE]
> **注意：** 如果您的逐字稿不是英文，請將行內標籤保持英文，以獲得最佳效果。

## 附和聲與重疊語音

在多講者對話中，將聽者的反應以直線符號（`|reaction|`）包覆，寫入正在說話的講者回合中。這樣可以營造自然的附和聲或重疊語音，不必為每個反應另設回合。

- **簡短附和聲**：將簡短的聽者反應疊加在正在說話的講者回合中：
  - **回合 1（講者 A）**：`"So the launch is Thursday |oh hmm| Are we actually ready?"`
  - **回合 2（講者 B）**：`"Ready enough |oh really?| The last blocker cleared this morning."`
  - **回合 3（講者 A）**：`"Then let's ship it |absolutely| and watch the dashboards."`
- **重疊與交錯語音**：使用多個直線符號區段來模擬同時說話。此做法以 `gemini-3.8-flash-tts` 效果最佳：
  - **倒數或齊聲**：`"Let's surprise him on three |ok| ready?"`，接著 `"one. two. three. |happy| happy |birthday| birthday!"`
  - **完全重疊**：`"Hello |oh| there |my| it |goodness| must |gracious| be |would| almost |you| time |look| for |at that| dinner"`

## 跨生成的一致性與應避免事項

請遵循下列指引，讓語音身分在各回合間保持穩定：

- **預先在語音設計中設計角色形象，而非使用冗長的 style 區塊**：從早期模型沿用而來的長篇 `"Audio Profile"` 段落與多條列的 `"Director's Notes"`，是造成語音漂移最常見的原因。請將同樣的創意直覺預先運用在[語音設計](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt)中，生成持久的自訂 `voice_...` 角色形象，然後在您的 TTS 呼叫中沿用該語音 ID。
- **仰賴語音參考維持穩定（省略後設指示）**：Gemini 3.8 TTS 模型經過訓練，會優先以音訊參考為錨點。請勿加入要求模型保持語音穩定的指示（例如 `"do not switch speaker identity"` 或 `"maintain identical timbre"`）。額外的提示詞文字會增加漂移。請捨棄不必要的 style 指示，讓模型圍繞語音參考提供的穩定點自然變化。
- **不要試圖在 `style` 中改變不可變的講者特徵**：避免在 `speech_metadata.style` 中放入年齡、性別、姓名或永久性的口音變更。請改為從[擴充語音庫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#voice-library)中挑選地區語音，或以[語音設計](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt)建立語音。

## 建議工作流程

1. **一次建立好角色**：在[語音設計](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt)中建立您的角色，或從[擴充語音庫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#voice-library)中挑選符合目標語言與角色形象的地區語音。
2. **撰寫帶有語流不順的自然口語逐字稿**：為了達到最自然的效果，請將 `text` 寫成真實的口語逐字稿，包含自然的對話語流不順與遲疑（例如 `"Oh uh yeah I think... hm, so that's interesting"`）。
3. **先測試純 TTS**：先以空白的 `style` 欄位合成您的逐字稿（例如在 [Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3.8-flash-tts) 中）。大多數請求根本不需要任何 `style` 指示。
4. **僅在微調時加入簡短的 `style` 提示詞**：僅針對需要特定表達調整的回合，加入簡潔的 `style` 字串（例如 `"casual, friendly"` 或 `"muttering, then reassuring"`），若想維持一致的基準，請在各回合間重複使用完全相同的簡短字串。

## 多回合對話與語音代理程式

當您建構對話式語音代理程式或其他多回合應用程式時：

- 隨著 LLM 文字送達，為每個回合各發出一次 TTS 請求。
- 讓設定好的 `voice` 在各回合間承載講者的身分。不要在每個回合重送冗長的角色形象描述。
- 將 `style` 留空，或為整段對話傳送一個簡短的固定字串。
- 將冗長的代理程式回應拆分為較短的回合，而非加強 `style` 提示詞。

## 後續步驟

- 以[語音設計](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt)建立一致的角色。
- 以[遷移指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/migration-guide.md.txt)更新為早期模型撰寫的提示詞。
