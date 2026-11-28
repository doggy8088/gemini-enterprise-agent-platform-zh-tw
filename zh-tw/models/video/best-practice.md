---
title: "最佳做法"
original_title: "Best practice"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice"
lastmod: "2026-11-20T00:25:30+00:00"
---

本指南提供最佳做法，協助您產生高品質的
Gemini Omni 與 Veo 影片。

如要進一步瞭解如何撰寫有效的提示詞，請參閱[影片生成
提示詞指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide)。

## 使用清楚且具體的提示詞

清楚直接、消除歧義的提示詞有助於產生更好的影片
輸出結果。

- **不建議**："I envision a scene
  where, like, the main focus, a dude, is kinda sad, and it's like, dark, and
  the camera is sort of, from below, you know?"

- **建議**："Low-angle close-up
  shot of a man with a somber expression. The scene is dimly lit, conveying a
  melancholic mood"

## 避免使用引號

為避免模型在影片中呈現文字，請在說話者的動作之後使用冒號（`:`）
來表示台詞，並避免使用引號（`"`）。

- **不建議**：A woman says: "My
  name is Clara."

- **建議**：A woman says: My name
  is Clara.

## 使用多種長寬比

使用長寬比可提升影片在多個平台上的表現。
不同平台針對不同的長寬比做了最佳化。瞭解
各平台的長寬比，對於行銷與廣告至關重要。

以下是主要的長寬比及其主要用途：

- **16:9**：也稱為「橫向」或「寬螢幕」，被視為電視、顯示器、大多數影片顯示裝置、YouTube、簡報，以及橫向模式手機的標準
  。16:9 長寬比也有助於
  捕捉更多背景，例如風景景觀。

- **9:16**：也稱為直向、垂直或旋轉寬螢幕。9:16
  對於 TikTok、Instagram Reels 和
  YouTube Shorts 等行動優先平台不可或缺。9:16 長寬比也有助於拍攝人像或具有強烈垂直方向的高大物體，例如建築物、樹木或
  瀑布。

## 短影片聚焦於單一場景

對於短影片，每個提示詞應專注於單一、聚焦的時刻。試圖
在短影片的一個提示詞中串連多個不同事件（先 A 再 B 再 C）
往往會產生混亂或不完整的影片。

- **不建議**："A detective finds a
  clue in a library, then drives across the city at night, and then confronts
  a suspect in a warehouse"

- **建議**：將每個部分分別產生為獨立的
  片段：

  - **片段 1**："close-up on a detective's gloved hand brushing dust off an
    old book in a dark library, revealing a hidden symbol"

  - **片段 2**："a car driving through a neon-lit city at night, with rain
    streaking across the windshield, in a film noir style"

  - **片段 3**："inside a shadowy warehouse, a detective stands opposite a
    silhouetted figure, creating a tense atmosphere"

## 運用 Gemini Omni 強化工作流程

Gemini Omni 可以在整個影片創作過程中成為強大的夥伴，
從構思到評估皆然。

**建立影片之前：將 Gemini Omni 當作專業提示詞專家**

與其從零開始，您可以請 Gemini Omni 擔任
專業提示詞專家。讓它將您的基本想法精煉為詳細的提示詞。舉例來說
，您可以給它如下的指令：

    "Act as an expert prompter for a generative AI video generation model. Look at
    this image, and write a prompt that INSTRUCTION. Ensure your
    prompt is comprehensive and detailed."

將 `INSTRUCTION` 替換為給予模型的進一步
指令。

**建立影片之後：將 Gemini Omni 當作「第二雙眼睛」**

影片產生後，Gemini Omni 可以評估最終
輸出結果、對照公司或品牌指南檢查，並標記任何可能
有問題、需要人工審查的區域。

## 達成角色與聲音的一致性

**建立詳細的角色描述**：角色描述是
一致性的基礎。為確保可重複使用性與聲音一致性，請為
角色取一個名字並指定特定的聲音風格。接著，以一組豐富且不可變動的特徵充實
描述：體格與年齡、
髮色與髮型、臉部結構、眼睛顏色與形狀，以及任何鮮明的
標記。您可以使用 Gemini Omni 產生詳盡的文字
角色臉部特徵描述。

**一致地套用描述**：將整份未經修改的
角色描述複製並貼上到每個新場景或動作的提示詞中。只
修改描述新動作或場景的部分。為改善您的
工作流程，您也可以將 Gemini Omni 當作場景產生器。提供
Gemini Omni 您的最終角色描述，請它
為您產生多個場景提示詞。

**使用相同的 seed 參數**：為確保多個場景之間視覺、風格與
聲音輸出的一致性，請使用相同的 seed 參數。

**範例：**以下影片使用相同的 seed 參數與
下列提示詞產生。每個提示詞中重複出現的角色與聲音描述以粗體標示
：
[影片](https://www.youtube.com/watch?v=TZ8go3Q7Sqo)

**場景 1 的提示詞**：

    "A medium shot, with the camera slowly dollying forward in a dimly lit, grand
    Parisian archive. Dust motes dance in a single beam of light from a high window.
    Clara, a historian in her early 30s, with observant, dark brown
    eyes that hold a quiet intensity. She has chin-length, black hair styled in a
    classic bob. She is dressed in a sophisticated, dark navy-blue
    wool coat, with a silk scarf patterned with subtle gold and cream designs tied
    around her neck. She stands before a large, ancient wooden table, carefully
    turning the fragile, yellowed page of a massive, leather-bound book. Her
    expression is one of deep concentration. In a voice that is crisp
    and clear, with a thoughtful, analytical tone and a standard American
    accent, Clara says: It has to be here"

**場景 2 的提示詞**：

    "A wide shot of the Pont des Arts in Paris at twilight, the sky a mix of deep
    blue and soft orange. The lights of the city are beginning to twinkle on along
    the Seine. Clara, a historian in her early 30s, with observant, dark brown
    eyes that hold a quiet intensity. She has chin-length, black hair styled in a
    classic bob. She is dressed in a sophisticated, dark
    navy-blue wool coat, with a silk scarf patterned with subtle gold and cream designs tied around her neck. She leans against the railing, looking out at the
    water, a small, triumphant smile on her face. She pulls a folded, old map from
    her coat pocket and looks down at it. In a voice that is crisp and
    clear, with a thoughtful, analytical tone and a standard American
    accent, Clara says: I knew it. The path starts from here"

**場景 3 的提示詞**：

    "An eye-level shot in a small, hidden Parisian courtyard, overgrown with ivy and
    lit by a single, warm gas lamp. Clara, a historian in her early
    30s, with observant, dark brown eyes that hold a quiet intensity. She has chin-length, black hair styled in a
    classic bob. She is dressed in a sophisticated, dark navy-blue wool coat, with a silk scarf patterned with subtle gold and cream designs tied around her neck. She kneels down and runs her
    fingers over an ancient, carved symbol on a stone paver, almost completely
    obscured by moss. Her eyes light up with discovery. In a voice
    that is crisp and clear, with a thoughtful, analytical tone and a standard American
    accent, Clara says: After all these years, I've found
    it"

## 圖像轉影片

以下各節是在使用圖像轉影片時相當重要的
最佳做法。

### 使用高品質的來源圖像

使用圖像轉影片功能時，來源圖像的品質
非常重要。Gemini Omni 與 Veo 以來源圖像作為
後續一切內容的基礎，包括角色細節、光線，以及
整體藝術風格。

銳利、清晰且構圖良好的照片能產生更連貫且
更高品質的影片。將來源圖像視為影片的第一個影格
：開頭越強，結尾越好。

### 提示詞只描述動作

來源圖像已經提供了主體、場景與風格。將提示詞
聚焦在您想看到的動作上。

- **不建議**：重複描述圖像中描繪的
  角色、背景或光線。多餘的
  提示詞會混淆模型並導致不佳的結果。

- **建議**：在提示詞中描述攝影機
  運動、主體動畫與環境變化。

### 以一般用語指稱來源圖像中的角色

在動作提示詞中，以「the
subject」、「the woman」、「he」、「she」或「they」等一般用語指稱角色。

### 引導攝影機的運動

您可以引導三種類型的運動，可單獨使用或組合使用。

- **攝影機運動**：攝影機移動，但場景保持靜止。這是
  增加動態感最簡單且最可靠的方法。

  - 範例："Slow dolly in on the subject."
- **主體動畫**：主角或物體移動。最適合細微、
  逼真的動作。

  - 範例："The character's hair and clothes flutter gently in the wind."
- **環境動畫**：背景或氛圍活了起來。

  - 範例："Fog rolls in slowly across the landscape."

**範例**：以下影片與提示詞使用
下列圖像示範主體動畫：

![一輛老舊、有些破損的藍色皮卡車，停在一片向日葵田前](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/video/images/veo-subject-animation-sample-image.webp)
[影片](https://www.youtube.com/watch?v=McOgmOGs6N0)

    "A sweeping drone-like aerial view starting from ground level and rising to
    reveal the entire landscape in epic proportions"

## 最佳做法摘要

下表彙整本文件建議的最佳做法：

| 主題 | 任務 |
|---|---|
| 提示詞 | - [使用清楚且具體的提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice.md.txt#use-clear-and-specific-prompts) - [避免使用引號](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice.md.txt#avoid-quotation-marks) - [短影片聚焦於單一場景](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice.md.txt#focus-short-videos-on-a-single-scene) - [運用 Gemini Omni 強化工作流程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice.md.txt#enhance-workflow-with-gemini) |
| 影片生成 | - [使用多種長寬比](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice.md.txt#use-multiple-aspect-ratios) - [達成角色與聲音的一致性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice.md.txt#achieve-character-and-voice-consistency) |
| 圖像轉影片 | - [使用高品質的來源圖像](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice.md.txt#use-high-quality-source-image) - [提示詞只描述動作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice.md.txt#prompt-for-motion-only) - [以一般用語指稱來源圖像中的角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice.md.txt#use-general-terms) - [引導攝影機的運動](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice.md.txt#direct-camera-movement) |

## 後續步驟

- [影片生成提示詞指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide.md.txt)

- [從文字提示詞產生影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-text.md.txt)

- [從圖像產生影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-an-image.md.txt)

- [使用第一個與最後一個影片
  影格產生影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-first-and-last-frames)

- [從參考素材產生影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-references.md.txt)

- [延伸影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/extend-videos.md.txt)

- [編輯影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/edit-videos.md.txt)

- [瞭解影片生成的負責任 AI 與使用指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/responsible-ai-and-usage-guidelines.md.txt)
