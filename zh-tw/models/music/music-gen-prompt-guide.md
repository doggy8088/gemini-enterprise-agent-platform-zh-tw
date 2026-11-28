---
title: "音樂生成提示詞指南"
original_title: "Music Gen Prompt Guide"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/music/music-gen-prompt-guide"
lastmod: "2026-11-20T00:24:58+00:00"
---

本指南提供可使用 Lyria 建立的音樂與音景類型範例，並說明如何修改提示詞的特定部分，以產生不同的結果。

## 提示詞指南總覽

如要使用 Lyria，你必須提供提示詞，說明你希望 Lyria 生成的內容。

Lyria 支援下列功能：

- 多模態提示詞，包括圖片與文字輸入支援
- 歌曲的人聲生成
- 音訊生成

## 安全篩選器

Lyria 在 Agent Platform 全面套用安全篩選器，協助確保生成的音訊不含冒犯性內容，也不違反使用指南。舉例來說，違反[負責任 AI 指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)的提示詞會遭到封鎖。Lyria 也包含重述檢查與藝術家意圖檢查。

如果你懷疑有人濫用 Lyria，或任何生成輸出含有不當素材或不正確資訊，請使用[回報 Google Cloud 疑似濫用行為表單](https://support.google.com/code/contact/cloud_platform_report)。

## 撰寫提示詞的基礎

好的提示詞要具描述性且清楚。雖然一串關鍵字清單也能生成很棒的歌曲，但若要精確控制模型，請使用這個結構化架構來建立提示詞：

```text
[Genre & style] + [Mood] + [Instrumentation] + [Tempo & rhythm] + [Vocal style & language] + [Lyrics]
```

- **曲風與風格：** 定義主要的音樂類別（例如 `"cinematic orchestral fantasy"`、`"electronic dance"`、`"classical"`、`"jazz"`、`"ambient"`）與風格特徵（例如 `"8-bit"`、`"cinematic"`、`"lo-fi"`）。
- **氛圍與情緒：** 描述音樂應喚起的感受（例如 `"energetic"`、`"melancholy"`、`"peaceful"`、`"tense and suspenseful"`）。
- **配器：** 指出你想聽到的主要樂器（例如 `"piano"`、`"synthesizer"`、`"acoustic guitar"`、`"string orchestra"`、`"electronic drums"`）。
- **速度與節奏：** 設定速度（例如 `"fast tempo"`、`"slow ballad"`、`"120 BPM"`）與節奏特質（例如 `"driving beat"`、`"syncopated rhythm"`、`"gentle waltz"`）。
- **人聲風格與語言：** 指定性別、音域（例如 `"smooth baritone"`、`"breathy soprano"`）、演唱方式（例如 `"rapping"`）與語言。
- **歌詞：** 可以提供主題讓 Lyria 生成歌詞（例如 `"song about a cross-cultural connection"`），或在引號中提供你確切的歌詞供其演唱。
- （選用）**編曲／結構：** 描述音樂如何推進或堆疊（例如 `"starts with a solo piano, then strings enter"`、`"crescendo into a powerful chorus"`）。在提示詞中指定 `"instrumental"` 可完全排除人聲。
- （選用）**音景／氛圍：** 背景聲音或整體聲音環境（例如 `"rain falling"`、`"city nightlife"`、`"spacious reverb"`、`"underwater feel"`）。
- （選用）**製作品質：** 期望的音訊保真度或錄音風格（例如 `"high-quality production"`、`"clean mix"`、`"vintage recording"`、`"raw demo feel"`）。

## 提示詞與生成輸出範例

本節呈現多個提示詞，以及詳細程度如何影響音樂。

### 英語與法語融合二重唱

這個範例示範在提示詞中使用多個元素。這裡結合了古典 Bossa Nova 與現代 R\&B 風格，並使用詳細的配器、速度描述與人聲二重唱。

| Prompt | Generated output |
|---|---|
| A romantic fusion of classic Bossa Nova and modern R\&B. The mood is intimate, warm, and deeply affectionate. Features a gentle acoustic nylon-string guitar, warm electric piano chords, and a crisp, laid-back modern hip-hop drum beat. A slow, swaying tempo. Featuring a vocal duet: a smooth male vocalist singing in English, and a soft, breathy female vocalist singing in French. The lyrics are a beautiful love song about an undeniable, cross-cultural connection. | *說明：一段 2 分 50 秒的歌曲片段，結合古典 Bossa Nova 與現代 R\&B 風格，由浪漫的男女二重唱以英語和法語演唱，伴奏為溫暖的鋼琴和弦與輕鬆的嘻哈節拍。* [Video](https://www.youtube.com/watch?v=WZcD6JNP2cg) |

## 管理人聲與歌詞

Lyria 3 模型可讓你執行下列操作：

- **使用你自己的歌詞：** 在你希望模型演唱的歌詞行之前輸入 `"Lyrics:"`。
- **加入和聲：** 如果你希望和聲歌手呼應主人聲，請在提示詞中提及你希望和聲出現的位置。
- **請模型撰寫歌詞：** 若要請模型為你撰寫歌詞，請在提示詞中清楚描述主題（例如要求 `"a love song"` 或 `"new happy birthday song"`）。

| Prompt | Generated output |
|---|---|
| A smooth, moody jazz ballad featuring piano and upright bass. The vocals should be a female singer with a breathy, soulful soprano range. The vocal pattern should start out confident but get calmer and quieter as the track progresses. Song lyrics about meeting the love of her life in New York. | [Video](https://www.youtube.com/watch?v=4Vy1PtBla1A) |

## 控制聲音

詳細定義你想要的人聲風格，才能得到你想要的演唱效果：

- **歌手特徵與音域：** 指定你想要男歌手還是女歌手，並指定其音域。舉例來說，你可以要求 `"commanding baritone vocals"` 或 `"clear and high soprano range"`。
- **聲音質地（音色）：** 描述聲音的質地，你可以要求人聲為 `"gravelly,"`、`"soulful,"` 或 `"breathy."`
- **人聲模式與風格：** 描述你想聽到的具體人聲模式，例如 `"fast-paced"` 或 `"laid-back"` 的律動。你也可以嘗試堆疊不同的人聲風格，或讓人聲動態變化，例如 `"calmer and quieter as the track progresses."`
- **語言：** 你可以指定人聲演唱所用的語言。本模型支援八種語言的多人聲生成：英語、德語、西班牙語、法語、印地語、日語、韓語與葡萄牙語。

| Prompt | Generated output |
|---|---|
| An upbeat, high-energy J-pop track with bright, sparkling synths, electric guitar, and a driving bassline. Featuring a clear, expressive male tenor vocal singing in Japanese. The vocal style should be fast-paced and melodic, with a sweet and highly polished texture. | [Video](https://www.youtube.com/watch?v=3f672vKu2-w) |

## 進階創意工作流程

下列各節展示進階工作流程，示範如何使用結構化提示技巧，精確主導生成音訊的作曲與演進。

### 工作流程 1：時間戳記提示

時間戳記提示非常適合建立動態的曲風轉換，或為影片內容配樂，方法是將特定動作指派給歌曲結構中帶有時間的片段。

#### 時間軸序列提示（Pro 模型）

你可以使用 `[mm:ss]` 指示符格式化帶有時間的片段，設計多場景的音樂結構。

| Prompt | Generated output |
|---|---|
| `[00:00]` Begin immediately with a massive gospel choir singing a powerful, uplifting harmony about being kind to yourself. `[00:15]` A heavy, modern hip-hop drum beat and a deep 808 bassline drop in, matching the energy of the choir. `[00:30]` A male lead vocalist begins rapping a confident verse about overcoming life's challenges, while the large choir punctuates his lines in the background. `[01:10]` Transition into a huge, triumphant chorus celebrating victory and winning. The gospel choir sings at full volume, layering rich, soulful harmonies over the driving hip-hop beat and triumphant brass horns. `[01:50]` The beat strips back to just a gentle Hammond B3 organ. The rapper delivers a quiet, emotional bridge about giving yourself grace, supported by soft, warm hums from the massive choir. `[02:10]` The full hip-hop beat and the giant choir return at maximum energy for an uplifting final chorus, before ending on a resonant, sustained choir chord at `[03:00]`. | [Video](https://www.youtube.com/watch?v=HcrSjLdX5Eg) |

### 工作流程 2：多模態生成

Lyria 模型可讓你上傳最多 10 張參考圖片或 PDF，為生成的曲目建立情感基調與視覺敘事基調。

| Prompt | Generated output |
|---|---|
| A deeply emotional, modern Bollywood song in English. The lyrics and mood should match the story in the images attached. | [Video](https://www.youtube.com/watch?v=hvnZwS9f6G0) |

## 負面提示詞

負面提示詞有助於指定要從音樂中排除的元素。描述你希望模型避免生成的內容。

- API 參數為 `negative_prompt`。

- 列出要排除的元素，例如 `negative_prompt: "vocals, excessive
  cymbal crashes, distorted guitar"`。

| Prompt Scenario | Generated output |
|---|---|
| Prompt: "A warm, modern lofi hip-hop beat for studying, featuring a muffled drum break and dusty jazz piano samples. Instrumental." *（未使用負面提示詞）* | *說明：這段嘻哈純音樂整體平靜，但可能包含一些出乎意料的較大動態或複雜樂句，可能干擾學習。* |
| Prompt: "A warm, modern lofi hip-hop beat for studying, featuring a muffled drum break and dusty jazz piano samples. Instrumental." Negative Prompt: "complex melodies, loud dynamics, sudden changes, drums, vocals" | *說明：產生的嘻哈純音樂始終平靜而簡單。氛圍更均勻，適合作為背景專注音樂。* [Video](https://www.youtube.com/watch?v=2L9hL8jG7Qs) |

## 撰寫提示詞的更多技巧

下列技巧可協助你為 Lyria 撰寫有效的提示詞：

- **具描述性且具體：** 使用形容詞與副詞描繪清楚的聲音畫面。細節越多，Lyria 越能理解你的意圖。

- **參照曲風、氛圍與風格：** 清楚說明音樂類別、你想喚起的感受，以及任何風格特徵。

- **指定主要樂器與節奏：** 提及重要樂器，並描述你想要的速度與節奏感。

- **反覆調整與實驗：** 如果第一次的結果不完美，可以新增、移除或變更關鍵字來修改提示詞。一般策略請參閱[提示設計簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/introduction-prompt-design)。

## 詳細結構

你可以提供描述歌曲結構的詳細提示詞，引導音樂跨越多個段落。

以下是可用來生成詳細音樂結構的參數：

- **Timestamps**：以 `[mm:ss - mm:ss]` 格式提供時間戳記，指定樂曲中的事件。

- **Song key**：描述歌曲某片段所用的調。例如 **A major**。

- **Beat rate**：描述期望的每分鐘拍數。例如 **150
  BPM**。

- **Intensity**：描述歌曲片段的強度。例如
  **Intensity: 1/10 (Very low)**。

以下是一個帶有詳細結構的提示詞範例，用來建立多段落的歌曲：

```text
Create a 60-second instrumental track at 80 BPM. The feeling is nostalgic,
introspective, and atmospheric - a warm, comforting melancholy with a soft,
minor-key feel. The sound should be centered around a warm, slightly overdriven
Fender Rhodes and soft, ethereal synth pads. The rhythm is a minimalist,
laid-back drum beat with a relaxed, human feel. Weave subtle atmospheric
textures, like soft static or room tone, through the entire track for texture.

[0:00 - 0:12] Intro: Begin atmospherically with just the Fender Rhodes
playing soft, hazy chords. Drench it in warm reverb and introduce a light
atmospheric texture. The mood is like a memory coming into focus. Intensity:
1/10 (Very Low)

[0:12 - 0:24] Verse 1: The laid-back drum beat enters with a simple kick and
snare. A soft, ethereal synth pad swells in the background. A clean, subtle
sub-bass joins, adding depth. The Rhodes melody becomes slightly more defined,
following a simple, melancholic progression. Intensity: 3/10 (Low)

[0:24 - 0:36] Build: The groove deepens as a gentle, syncopated hi-hat is added.
A simple, memorable lead melody appears, played on a warm, rounded synth. This
section should feel like the gentle peak of the track's focus, with a chord
progression that builds a sense of hopeful tension. Intensity: 5/10 (Medium)

[0:36 - 0:48] Chorus: Gracefully pull back the intensity. The synth lead melody
fades out, returning focus to the core Rhodes groove and the drums. This gives
the track space to breathe, resolving the tension from the build. Intensity:
4/10 (Medium-Low)

[0:48 - 1:00] Outro: The drums and bass drop out completely. The track fades out
leaving only the Rhodes playing spacious chords, the lingering synth pad, and
the persistent atmospheric texture. Intensity: 2/10 (Very Low)
```
