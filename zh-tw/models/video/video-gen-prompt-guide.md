---
title: "影片生成提示詞指南"
original_title: "Video Gen Prompt Guide"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide"
lastmod: "2026-11-20T00:25:30+00:00"
---

Gemini Omni Flash 與 Veo 透過文字提示詞提供無窮的自訂空間。本指南說明如何修改提示詞，以產生不同的結果與效果。

如要進一步瞭解最佳做法，請參閱 [Veo 在 Gemini Enterprise Agent Platform 上的最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice)。

## 安全篩選器

Gemini Omni Flash 與 Veo 在 Agent Platform 全面套用安全篩選器，協助確保生成的影片與上傳的照片不含冒犯性內容。舉例來說，違反[負責任 AI 指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai)的提示詞會遭到封鎖。

如果您懷疑有人濫用 Gemini Omni Flash 或 Veo，或任何生成輸出含有不當素材或不正確資訊，請使用[回報 Google Cloud 疑似濫用行為表單](https://support.google.com/code/contact/cloud_platform_report)。

## 提示詞的組成

使用 Gemini Omni Flash 或 Veo 生成影片時，使用正確的關鍵字與提示詞結構，有助於模型生成您想要的內容。將您的想法拆解為關鍵組成部分，是引導 Gemini Omni Flash 或 Veo 達成您想要成果的最有效方式。

下列各節說明如何使用提示詞中的關鍵元素與關鍵字，在生成影片時引導 Gemini Omni Flash 或 Veo。

您不需要在每個提示詞中使用所有元素，但瞭解每個元素的運作方式，能幫助您在 Gemini Omni Flash 或 Veo 提示詞中有效地運用它們。

## 主體

主體是生成影片中動作所圍繞的「誰」或「什麼」。具體明確有助於避免生成千篇一律的輸出。

以下是您可以使用的主體範例：

- **人物**：

  - **一般描述詞**：man, woman, elderly person

  - **特定職業**："a seasoned detective", "a joyful baker", "a
    futuristic astronaut"

  - **歷史人物**

  - **神話生物**：a "mischievous fairy", "a stoic knight"

- **動物或生物**：

  - **特定品種的動物**："a playful Golden Retriever puppy", "a
    majestic bald eagle", "a sleek black panther"

  - **奇幻生物**："a miniature dragon with iridescent scales",
    "a wise, ancient talking tree"

- **物件**：

  - **日常用品**："a vintage typewriter", "a steaming cup of coffee",
    "a worn leather-bound book"

  - **交通工具**："a classic 1960s muscle car", "a futuristic hovercraft",
    "a weathered pirate ship"

  - **抽象形狀**："glowing orbs", "crystalline structures"

您可以在同一部影片中結合人物、動物、物件，或任意混合（例如 "A group of diverse friends laughing around a campfire while a
curious fox watches from the shadows", "a busy marketplace scene with vendors
and shoppers"）。

**範例**：以下影片與提示詞示範了包含多個主體的複雜細節：
[Video](https://www.youtube.com/watch?v=GKOpOcs8IF8)

    "A hyper-realistic, cinematic portrait of a wise, androgynous shaman of
    indeterminate age. Their weathered skin is etched with intricate, bioluminescent
    circuit-like tattoos that pulse with a soft, cyan light. They are draped in
    ceremonial robes woven from dark moss and shimmering, metallic fiber-optic
    threads. In one hand, they hold a gnarled wooden staff entwined with glowing
    energy conduits and topped with a floating, crystalline artifact. Perched on
    their shoulder is a small, mechanical owl with holographic wings and camera-lens
    eyes that blink with a soft, red light. Their expression is serene and ancient,
    eyes holding a deep, knowing look"

## 動作

動作描述影片的「動詞」，也就是正在發生的事情。動作讓主體活了起來，描述動作、互動與細微表情。

以下是您可以使用的動作範例：

- **基本動作**：walking, running, jumping, flying,
  swimming, dancing, spinning, falling, standing still, sitting

- **互動**：talking, laughing, arguing, hugging, fighting, playing a
  game, cooking, building, writing, reading, observing

- **情緒表達**：smiling, frowning, surprise, concentrating
  deeply, appearing thoughtful, showing excitement, crying

- **細微動作**：a gentle breeze ruffling hair, leaves rustling, a subtle
  nod, fingers tapping impatiently, eyes blinking slowly

- **轉變或過程**：a flower blooming in fast-motion, ice
  melting, a city skyline developing over time (however, keep clip length in
  mind for events that occur over a longer period)

**範例** 以下影片與提示詞示範了如何透過安排動作順序與情緒變化來導演一個故事：
[Video](https://www.youtube.com/watch?v=EbCAqMF2DBo)

    "A gloved hand carefully slices open the spine of an ancient, leather-bound book
    with a scalpel. The hand then delicately extracts a tiny, metallic data chip
    hidden within the binding. The character's eyes, previously focused and calm,
    widen in a flash of alarm as a floorboard creaks off-screen. They quickly palm
    the chip, their head snapping up to scan the dimly lit room, their body tense
    and listening for any other sound"

## 場景或情境

場景或情境描述影片的「何地」與「何時」，也就是讓主體有所依托的環境，並建立影片的情緒與氛圍。

以下是您可以使用的場景或情境範例：

- **地點（室內）**：a cozy living room with a crackling fireplace, a
  sterile futuristic laboratory, a cluttered artist's studio, a grand
  ballroom, a dusty attic

- **地點（室外）**：a sun-drenched tropical beach, a misty ancient
  forest, a bustling futuristic cityscape at night, a serene mountain peak at
  dawn, a desolate alien planet

- **一天中的時間**：golden hour, midday sun, twilight, deep night, pre-dawn

- **天氣**：clear blue sky, overcast and gloomy, light drizzle, heavy
  thunderstorm with visible lightning, gentle snowfall, swirling fog

- **歷史或奇幻時代**：a medieval castle courtyard, a roaring
  1920s jazz club, a cyberpunk alleyway, an enchanted forest glade

- **氛圍細節**：floating dust motes in a sunbeam, shimmering heat
  haze, reflections on wet pavement, leaves scattered by the wind

**範例** 以下影片示範了如何建立沉浸式的世界：
[Video](https://www.youtube.com/watch?v=bIZwAvnXkbY)

    "The scene is a rain-slicked, crumbling street in a forgotten city, shrouded in
    perpetual twilight. Giant, bioluminescent mushrooms have sprouted from the
    cracked asphalt, casting an eerie, pulsating green and purple glow onto the
    decaying facades of skeletal skyscrapers. A gentle, constant rain creates
    shimmering reflections in the puddles below, and the only sounds are the soft
    patter of rain and a low, otherworldly hum from the glowing fungi"

## 鏡頭角度

鏡頭角度定義鏡頭的視點，直接影響觀眾如何感知主體。

**重要：** 部分進階鏡頭角度並未正式支援。結果與可靠性可能因整體提示詞與您的具體使用案例而異。

以下是您可以使用的鏡頭角度範例：

- **Eye-level shot**：提供中性、常見的視角，彷彿從人類的高度觀看。例如 "eye-level shot of a woman sipping tea."

- **Low-angle shot**：將攝影機放在主體下方往上拍，讓主體顯得強大或氣勢逼人。例如 "low-angle
  tracking shot of a superhero landing."

- **High-angle shot**：將攝影機放在主體上方向下拍，能讓主體顯得渺小、脆弱，或成為更大格局的一部分。例如 "high-angle shot of a child lost in a crowd."

- **Bird's-eye view or top-down shot**：直接從正上方拍攝的鏡頭，提供地圖般的場景視角。例如 "bird's-eye view
  of a bustling city intersection."

- **Worm's-eye view**：從地面直視上方的極低角度鏡頭，強調高度與宏偉感。例如 "worm's-eye view of
  towering skyscrapers."

- **Dutch angle or canted angle**：攝影機向一側傾斜，造成地平線歪斜，常用於傳達不安、迷失方向或動感。例如 "dutch angle shot of a character running down a
  hallway."

- **Close-up**：緊密地框住主體，通常聚焦於臉部，以強調情緒或特定細節。例如 "close-up of a
  character's determined eyes."

- **Extreme close-up**：隔離主體的一個極小細節，例如一隻眼睛或一滴水。例如 "extreme close-up of a drop of water
  landing on a leaf."

- **Medium shot**：呈現主體大約腰部以上的畫面，在細節與部分環境情境之間取得平衡，常用於對話。例如 "medium shot of two people conversing."

- **Full shot or long shot**：呈現主體從頭到腳的完整身影，並可見部分周圍環境。例如 "full shot of a
  dancer performing."

- **Wide shot or establishing shot**：在廣闊的環境中呈現主體，常用於在片段開頭建立地點與情境。例如 "wide shot of a lone cabin in a snowy
  landscape."

- **Over-the-shoulder shot**：從一個人的身後越過其肩膀拍攝另一個人或物件，常見於對話場景。例如 "over-the-shoulder shot during a tense negotiation."

- **Point-of-view shot**：從角色的直接視覺角度呈現場景，彷彿觀眾正透過他們的眼睛觀看。例如 "POV shot as someone rides a rollercoaster."

**範例**：以下影片與提示詞示範了 bird's-eye view 鏡頭角度：
[Video](https://www.youtube.com/watch?v=ryXetoIo0nQ)

    "A bird's-eye view of a vast, intricate maze made of high green hedges. A lone
    figure in a red coat is visible, moving through the labyrinthine paths below"

**範例**：以下影片與提示詞示範了
extreme close-up 鏡頭角度：
[Video](https://www.youtube.com/watch?v=llpdGtooh4c)

    "An extreme close-up of a single, glistening drop of rain as it lands on the
    petal of a vibrant red rose, causing the petal to tremble slightly"

## 鏡頭移動

攝影機的移動有助於為鏡頭注入動感，創造更具電影感的體驗。

以下是您可以使用的鏡頭移動範例：

- **Static shot (or fixed)**：攝影機完全靜止，沒有任何移動。例如 "static shot of a serene landscape."

- **Pan (left/right)**：攝影機從固定位置水平向左或向右旋轉。例如 "slow pan left across a city skyline at dusk."

- **Tilt (up/down)**：攝影機從固定位置垂直向上或向下旋轉。例如 "tilt down from the character's shocked face to the
  revealing letter in their hands."

- **Dolly (in/out)**：攝影機實際移動，靠近主體或遠離主體。例如 "dolly out from the character to emphasize their
  isolation."

- **Truck (left/right)**：攝影機實際水平（橫向）向左或向右移動，通常與主體或場景平行。例如 "truck
  right, following a character as they walk along a busy sidewalk."

- **Pedestal (up/down)**：攝影機實際垂直向上或向下移動，同時保持水平視角。例如 "pedestal up to reveal
  the full height of an ancient, towering tree."

- **Zoom (in/out)**：攝影機的鏡頭改變焦距，放大或縮小主體。這與 dolly 不同，因為攝影機本身並不移動。例如 "slow zoom in on a mysterious artifact on a
  table."

- **Crane shot**：攝影機安裝在吊臂上，垂直移動（向上或向下）或以大幅弧線移動，常用於戲劇性的揭示或高角度視角。例如 "crane shot revealing a vast medieval
  battlefield."

- **Aerial shot or drone shot**：從高空拍攝的鏡頭，通常使用飛行器或無人機，常伴隨流暢的飛行移動。"Sweeping aerial drone shot flying over a tropical island chain."

- **Handheld or shaky cam**：攝影機由操作者手持，產生較不穩定、常帶有晃動的移動，能傳達真實感、即時感或不安感。例如 "handheld camera shot during a chaotic marketplace
  chase."

- **Whip pan**：極快速的平移，會讓畫面模糊，常用作轉場，或傳達快速移動或迷失方向。例如 "whip
  pan from one arguing character to another."

- **Arc shot**：攝影機沿圓形或半圓形路徑繞著主體移動。例如 "arc shot around a couple embracing in the rain."

**範例**：以下影片與提示詞示範了 zoom-in
鏡頭移動：
[Video](https://www.youtube.com/watch?v=izn8VHHFy3c)

    "A slow, dramatic zoom in on a mysterious, ancient compass lying on a dusty map.
    The camera starts wide, showing the map and a flickering candle, then smoothly
    zooms in until the intricate, glowing symbols on the compass face fill the
    entire frame"

**範例**：以下影片與提示詞示範了 aerial drone 鏡頭：
[Video](https://www.youtube.com/watch?v=gvPtt5f-kKc)

    "Sweeping aerial drone shot flying over a tropical island chain"

## 鏡頭與光學效果

鏡頭與光學效果改變攝影機「看見」世界的方式。使用鏡頭與光學效果有助於增添專業質感與風格特色。

**重要：** 部分進階攝影機鏡頭並未正式支援。結果與可靠性可能因整體提示詞與您的具體使用案例而異。

以下是您可以使用的鏡頭與光學效果範例：

- **Wide-angle lens**：捕捉比標準鏡頭更廣的視野。它能誇大透視，讓前景元素顯得更大，營造宏大規模感，或在較近距離時產生扭曲。例如 "wide-angle lens shot of a grand cathedral interior,
  emphasizing its soaring arches."

- **Telephoto lens**：縮窄視野並壓縮透視，讓遠處的主體顯得更近，並常透過創造淺景深來隔離主體。例如 "telephoto lens shot
  capturing a distant eagle in flight against a mountain range."

- **Shallow depth of field**：一種光學效果，畫面中只有一個狹窄平面清晰對焦，前景或背景則模糊。這種模糊的美學品質稱為 'bokeh'。例如 "portrait of a man with a shallow depth of field, their face sharp
  against a softly blurred park background with beautiful bokeh."

- **Deep depth of field**：讓畫面大部分或全部（從前景到背景）都保持清晰對焦。例如 "landscape scene with deep depth of
  field, showing sharp detail from the wildflowers in the immediate foreground
  to the distant mountains."

- **Lens flare**：當明亮的光源直接照射到攝影機鏡頭時產生的效果，會在畫面中造成光條、星芒或光圈，常用於戲劇性或電影感的效果。例如 "cinematic lens flare as the sun dips below the horizon behind a
  silhouetted couple."

- **Rack focus**：在單一連續鏡頭中，將鏡頭焦點從一個主體或景深平面轉移到另一個的技巧。例如 "rack focus from a character's thoughtful face in the foreground to
  a significant photograph on the wall behind them."

- **Fisheye lens effect**：一種超廣角鏡頭，產生極端的桶形扭曲，創造圓形或強烈凸面、寬廣的全景畫面。例如 "fisheye lens view from inside a car, capturing the
  driver and the entire curved dashboard and windscreen."

- **Vertigo effect (dolly zoom)**：透過將攝影機朝主體推近或拉遠，同時以相反方向變焦鏡頭所達成的攝影機效果。這能讓主體在畫面中大致保持相同大小，但背景透視會劇烈改變，常傳達迷失方向或不安感。例如 "vertigo effect (dolly
  zoom) on a character standing at the edge of a cliff, the background rushing
  away.

**範例**：以下影片與提示詞示範了 shallow depth of field
光學效果：
[Video](https://www.youtube.com/watch?v=Ol66pK2N7L0)

    A cinematic close-up portrait of a woman sitting in a café at night, with a very
    shallow depth of field. Her face is in sharp focus, while the city lights
    outside the window behind her are transformed into soft, beautiful bokeh circles

**範例**：以下影片與提示詞示範了 rack focus 鏡頭
效果：
[Video](https://www.youtube.com/watch?v=-p6W4mCYuvc)

    "A medium shot of a detective's hand in the foreground, holding a single, spent
    bullet casing. The camera then performs a slow rack focus, shifting from the
    casing to reveal the anxious face of a witness in the background, now in sharp
    focus"

## 視覺風格與美學

視覺風格與美學描述影片的整體藝術氛圍，是創造獨特風格最具影響力的元素之一。

這個廣泛的類別可以拆解為四個關鍵組成部分：

- 燈光
- 基調或氛圍
- 藝術風格
- 環境氛圍

### 燈光

燈光效果改變攝影機捕捉主體與周圍區域的方式。使用燈光效果有助於設定特定的風格。

以下是您可以使用的燈光效果範例：

- **Natural light**："soft morning sunlight streaming through a window,"
  "overcast daylight", "moonlight"

- **Artificial light**："warm glow of a fireplace", "flickering candlelight,"
  "harsh fluorescent office lighting", "pulsating neon signs"

- **Cinematic lighting**："rembrandt lighting on a portrait", "film noir style
  with deep shadows and stark highlights", "high-key lighting for a bright,
  cheerful scene", "low-key lighting for a dark, mysterious mood"

- **specific effects**："volumetric lighting creating visible light rays",
  "backlighting to create a silhouette", "golden hour glow", "dramatic side
  lighting"

### 基調或氛圍

基調與氛圍效果描述影片的大氣質感，也就是整體感受。

以下是您可以使用的基調或氛圍效果範例：

- **Happy/joyful**：Bright, vibrant, cheerful, uplifting, whimsical.

- **Sad/melancholy**：Somber, muted colors, slow pace, poignant, wistful.

- **Suspenseful/tense**：Dark, shadowy, quick cuts (if implying edit), sense
  of unease, thrilling.

- **Peaceful/serene**：Calm, tranquil, soft, gentle, meditative.

- **Epic/grandiose**：Sweeping, majestic, dramatic, awe-inspiring.

- **Futuristic/sci-fi**：Sleek, metallic, neon, technological, dystopian,
  utopian.

- **Vintage/retro**：Sepia tone, grainy film, specific era aesthetics (For
  example, "1950s Americana", "1980s vaporwave").

- **Romantic**：Soft focus, warm colors, intimate.

- **Horror**：Dark, unsettling, eerie, gory (though be mindful of content
  filters).

### 藝術風格

您可以描述一種藝術風格，讓影片在生成時從中汲取靈感。

以下是您可以使用的藝術風格效果範例：

- **Photorealistic**："ultra-realistic rendering", "shot on 8K camera"

- **Cinematic**："cinematic film look", "shot on 35mm film", "anamorphic
  widescreen"

- **Animation styles**："Japanese anime style", "classic Disney animation
  style," "Pixar-like 3D animation", "claymation style", "stop-motion
  animation", "cel-shaded animation"

- **Art movements/artists**："in the style of Van Gogh", "surrealist
  painting," "Impressionistic", "Art Deco design", "Bauhaus aesthetic"

- **Specific looks**："gritty graphic novel illustration", "watercolor
  painting coming to life", "charcoal sketch animation", "blueprint schematic
  style.

**範例**：以下影片與提示詞示範了 Japanese anime
動畫風格：
[Video](https://www.youtube.com/watch?v=vu2ZFw-9ZMI)

    "A dynamic scene in a vibrant Japanese anime style. A magical girl with silver
    hair and glowing blue eyes walks in a forest. The style features sharp lines,
    bright, saturated colors, and expressive"

**範例：** 以下影片與提示詞示範了 vintage 藝術
風格：
[Video](https://www.youtube.com/watch?v=WJwj6y7p8SI)

    "A vintage 1920s street scene, sepia toned, film grain, with characters in
    period attire"

### 環境氛圍

環境氛圍描述影片所發生地點或環境的特質。

以下是您可以使用的環境氛圍效果範例：

- **Color palettes**："monochromatic black and white", "vibrant and saturated
  tropical colors", "muted earthy tones", "cool blue and silver futuristic
  palette", "warm autumnal oranges and browns"

- **Atmospheric effects**："thick fog rolling across a moor", "swirling desert
  sands", "gentle falling snow creating a soft blanket", "heat haze shimmering
  above asphalt", "magical glowing particles in the air", "subsurface
  scattering on a translucent object"

- **Textural qualities**："rough-hewn stone walls", "smooth, polished chrome
  surfaces", "soft, velvety fabric", "dewdrops clinging to a spiderweb"

## 時間元素

時間元素影響影片中時間的流動，您可以用它來突顯即使是短片段中的變化。

以下是您可以使用的時間元素範例：

- **Pacing**："slow-motion", "fast-paced action", "time-lapse"

- **Evolution (subtle for short clips)**："a flower bud slowly unfurling", "a
  candle burning down slightly", "dawn breaking, the sky gradually
  lightening"

- **Rhythm**："pulsating light", "rhythmic movement"

**範例**：以下影片與提示詞示範了 evolution 時間
效果：
[Video](https://www.youtube.com/watch?v=SNt_G9EjPE8)

    "A close-up of a single red rose bud, its petals tightly closed. The camera
    remains static as the flower slowly and gracefully unfurls over the course of
    the shot, revealing its vibrant inner layers. The evolution is subtle, showing a
    clear but gradual change"

**範例**：以下影片與提示詞示範了 time lapse
時間效果：
[Video](https://www.youtube.com/watch?v=CT0PIze9w0Y)

    "A time-lapse of a bustling city skyline as day transitions to night. The camera
    is static. Watch as the sun sets, casting long shadows, and the city lights
    begin to twinkle on, with streaks of car headlights moving along the streets
    below"

## 音訊

音訊提示詞有助於引導影片的視覺呈現與聲音之間的關係。音訊指導能有力地塑造影片的動作、節奏與氛圍。

請清楚指定您是否需要音訊。我們建議您在提示詞中使用獨立的句子來描述音訊。以下是您可以使用的常見音訊元素範例：

- **Sound effects**：場景中出現的個別、鮮明的聲音。例如 "the sound of a phone ringing", "water splashing in the
  background", "soft house sounds, the creak of a closet door, and a ticking
  clock."

- **Ambient noise**：讓地點感覺真實的一般背景噪音。例如 "the sounds of city traffic and distant sirens", "waves
  crashing on the shore", "the quiet hum of an office."

- **Dialogue**：角色或旁白說出的話。例如 "the
  man in the red hat says: Where is the rabbit?", "a voiceover with a polished
  British accent speaks in a serious, urgent tone", "two people discuss a
  movie."

**範例**：以下影片與提示詞示範了如何使用對話：
[Video](https://www.youtube.com/watch?v=yGcMvkFK9Zo)

    "A medium shot in a dimly lit interrogation room. The seasoned detective says:
    Your story has holes. The nervous informant, sweating under a single bare bulb,
    replies: I'm telling you everything I know. The only other sounds are the slow,
    rhythmic ticking of a wall clock and the faint sound of rain against the window"

## 電影術語

您可以使用電影術語來指定剪輯風格與特定技巧。例如 "match cut", "jump cut", "establishing shot sequence",
"montage", "split diopter effect."

**範例**：以下影片與提示詞示範了如何使用 jump cut
技巧：
[Video](https://www.youtube.com/watch?v=d-cGj3kAnsQ)

    "A person sitting in the same position but wearing different outfits, with sharp
    jump cuts between each outfit change. The background should stay static and the
    person should reappear instantly in the new outfit, creating a fast-paced,
    rhythmic jump cut effect. The lighting and framing should remain consistent to
    emphasize the sudden changes"

## 負面提示詞

負面提示詞是一種工具，可協助指定您不希望在影片中生成的元素。使用負面提示詞時，您描述的是模型在生成影片時不應包含的元素。

我們建議如下：

- **不建議：** 使用指示性
  語言或 "no"、"don't" 等字詞。例如，避免使用
  "no walls" 或 "don't show walls" 這類提示詞。

- **建議：** 描述您
  不想看到的內容。例如 "wall, frame"，表示您
  不希望影片中出現牆壁或畫框。

| **提示詞** | **生成輸出** |
|---|---|
| Generate a short, stylized animation of a large, solitary oak tree with leaves blowing vigorously in a strong wind. The tree should have a slightly exaggerated, whimsical form, with dynamic, flowing branches. The leaves should display a variety of autumn colors, swirling and dancing in the wind. The animation should feature a gentle, atmospheric soundtrack and use a warm, inviting color palette. | ![使用否定字詞的樹。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/video/images/tree_with_no_negative.gif) |
| Generate a short, stylized animation of a large, solitary oak tree with leaves blowing vigorously in a strong wind. The tree should have a slightly exaggerated, whimsical form, with dynamic, flowing branches. The leaves should display a variety of autumn colors, swirling and dancing in the wind. The animation should feature a gentle, atmospheric soundtrack and use a warm, inviting color palette. With negative prompt - urban background, man-made structures, dark, stormy, or threatening atmosphere. | ![沒有使用否定字詞的樹。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/video/images/tree_with_negative.gif) |

## 後續步驟

- [產生影片的最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice.md.txt)

- [根據文字提示詞產生影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-text.md.txt)

- [根據圖片產生影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-an-image.md.txt)

- [使用影片的第一幀與最後一幀產生影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-first-and-last-frames)

- [延伸影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/extend-videos.md.txt)

- [編輯影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/edit-videos.md.txt)

- [瞭解 Veo 在 Gemini Enterprise Agent Platform 上的負責任 AI 與使用指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/responsible-ai-and-usage-guidelines)
