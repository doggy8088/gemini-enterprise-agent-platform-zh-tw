---
title: "設定語言與語音"
original_title: "Configure Language and Voice"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-language-voice"
lastmod: "2026-12-04T00:47:42+00:00"
---

本文件說明如何在 Gemini Live API 中設定合成語音回應與語音活動偵測。您可以將回應設定為多種 HD 語音與語言，也可以設定語音活動偵測，讓使用者能打斷模型。

## 設定語言與語音

像 `gemini-3.8-live` 這類即時音訊模型，能在對話過程中自然地切換語言。您也可以在系統指令中指定語言，限制模型使用的語言。

所有模型的語音都透過 `voice_name` 欄位設定。

下列程式碼範例示範如何設定語言與語音。

```python
from google.genai.types import LiveConnectConfig, SpeechConfig, VoiceConfig, PrebuiltVoiceConfig

config = LiveConnectConfig(
  response_modalities=["AUDIO"],
  speech_config=SpeechConfig(
    voice_config=VoiceConfig(
        prebuilt_voice_config=PrebuiltVoiceConfig(
            voice_name=voice_name,
        )
    ),
    language_code="en-US",
  ),
)
```

> [!TIP]
> **提示：** 當您以提示詞要求模型以非英文語言回應時，為了獲得最佳效果，請在系統指令中加入下列內容：
>
> ```python
> RESPOND IN LANGUAGE. YOU MUST RESPOND UNMISTAKABLY IN LANGUAGE.
>     
> ```

## 引導語音的語氣與口音

您可以使用系統指令引導語音的語氣與口音，Gemini Live API 會以您指示的語音回應。例如：「帶有法國口音、語氣正面愉快的英文。」

## 支援的語音

Gemini Live API 在 `voice_name` 欄位中支援下列 30 種語音選項：

|---|---|---|
| Zephyr -- *明亮* Kore -- *堅定* Orus -- *堅定* Autonoe -- *明亮* Umbriel -- *隨和* Erinome -- *清晰* Laomedeia -- *愉快* Schedar -- *平穩* Achird -- *友善* Sadachbia -- *活潑* | Puck -- *愉快* Fenrir -- *興奮* Aoede -- *輕快* Enceladus -- *氣聲* Algieba -- *平滑* Algenib -- *粗礪* Achernar -- *柔和* Gacrux -- *成熟* Zubenelgenubi -- *休閒* Sadaltager -- *博學* | Charon -- *資訊豐富* Leda -- *年輕* Callirrhoe -- *隨和* Iapetus -- *清晰* Despina -- *平滑* Rasalgethi -- *資訊豐富* Alnilam -- *堅定* Pulcherrima -- *積極* Vindemiatrix -- *溫和* Sulafat -- *溫暖* |

### 支援的語言

所有 Gemini Live API 模型皆支援下列語言：

| Language | BCP-47 code |
|---|---|
| 阿拉伯文（埃及） | ar-EG |
| 孟加拉文（孟加拉） | bn-BD |
| 荷蘭文（荷蘭） | nl-NL |
| 英文（印度） | en-IN \& hi-IN bundle |
| 英文（美國） | en-US |
| 法文（法國） | fr-FR |
| 德文（德國） | de-DE |
| 印地文（印度） | hi-IN |
| 印尼文（印尼） | id-ID |
| 義大利文（義大利） | it-IT |
| 日文（日本） | ja-JP |
| 韓文（韓國） | ko-KR |
| 馬拉提文（印度） | mr-IN |
| 波蘭文（波蘭） | pl-PL |
| 葡萄牙文（巴西） | pt-BR |
| 羅馬尼亞文（羅馬尼亞） | ro-RO |
| 俄文（俄羅斯） | ru-RU |
| 西班牙文（美國） | es-US |
| 坦米爾文（印度） | ta-IN |
| 泰盧固文（印度） | te-IN |
| 泰文（泰國） | th-TH |
| 土耳其文（土耳其） | tr-TR |
| 烏克蘭文（烏克蘭） | uk-UA |
| 越南文（越南） | vi-VN |

#### Gemini 3.8 Live 額外支援的語言

除了上述語言之外，Gemini 3.8 Live（`gemini-3.8-live`）還支援下列語言：

| Language | BCP-47 code |
|---|---|
| 南非荷蘭文 | af |
| 阿爾巴尼亞文 | sq |
| 阿姆哈拉文 | am |
| 亞美尼亞文 | hy |
| 亞塞拜然文 | az |
| 巴斯克文 | eu |
| 白俄羅斯文 | be |
| 保加利亞文 | bg |
| 緬甸文 | my |
| 加泰隆尼亞文 | ca |
| 宿霧文 | ceb |
| 中文（普通話） | cmn |
| 克羅埃西亞文 | hr |
| 捷克文 | cs |
| 丹麥文 | da |
| 愛沙尼亞文 | et |
| 菲律賓文 | fil |
| 芬蘭文 | fi |
| 加利西亞文 | gl |
| 喬治亞文 | ka |
| 希臘文 | el |
| 古吉拉特文 | gu |
| 海地克里奧爾文 | ht |
| 希伯來文 | he |
| 匈牙利文 | hu |
| 冰島文 | is |
| 爪哇文 | jv |
| 坎那達文 | kn |
| 孔卡尼文 | kok |
| 寮文 | lo |
| 拉丁文 | la |
| 拉脫維亞文 | lv |
| 立陶宛文 | lt |
| 盧森堡文 | lb |
| 馬其頓文 | mk |
| 邁蒂利文 | mai |
| 馬拉加斯文 | mg |
| 馬來文 | ms |
| 馬拉雅拉姆文 | ml |
| 蒙古文 | mn |
| 尼泊爾文 | ne |
| 挪威文（書面挪威文） | nb |
| 挪威文（新挪威文） | nn |
| 歐迪亞文 | or |
| 普什圖文 | ps |
| 波斯文 | fa |
| 旁遮普文 | pa |
| 塞爾維亞文 | sr |
| 信德文 | sd |
| 僧伽羅文 | si |
| 斯洛伐克文 | sk |
| 斯洛維尼亞文 | sl |
| 史瓦希里文 | sw |
| 瑞典文 | sv |
| 烏爾都文 | ur |

## 使用自訂語音

除了預建語音之外，您也可以提供一段簡短的語音錄音，讓 Gemini Live API 在合成語音回應中複製該語音。自訂語音是依每個工作階段，在 `voice_config` 的 `replicated_voice_config` 欄位中設定，不需要事先上傳或訓練任何內容。


> [!NOTE]
> 自訂語音僅開放給特定客戶。如需申請存取權，請聯絡您的 Google Cloud 客戶團隊。您必須負責取得處理臉部及／或語音樣本所需的一切同意與權利。使用這項功能時，您必須遵守 [GenAI
> Prohibited Use Policy](https://policies.google.com/terms/generative-ai/use-policy)、[Google
> Cloud Acceptable Use Policy](https://cloud.google.com/terms/aup?e=48754805)，以及您存取及使用 Google Cloud 服務所依據的協議，包括 [Service Specific
> Terms](https://cloud.google.com/terms/service-terms) 第 32 條。

<br />

### 語音樣本需求

語音樣本必須符合下列規格：

- **音訊格式**：PCM 音訊 `s16le`，取樣率可變，例如
  `audio/pcm;rate=24000`

- **長度**：10 到 20 秒。

### 錄製自訂語音

錄製語音樣本時，我們建議遵循下列訣竅，以獲得最佳語音品質：

1. **自然說話**：不要使用「廣播腔」或過度咬字，除非您希望虛擬頭像聽起來像播音員。請完全按照您平常跟朋友說話的方式朗讀腳本。

2. **減少背景噪音**：盡量減少背景噪音：關閉風扇、關閉冷氣，並關上所有打開的窗戶。

3. **微微微笑**：錄音時微笑往往會為錄音增添溫度，而這份溫度也會傳遞到複製出的語音中。

#### 自訂語音建議腳本

我們建議您使用下列其中一段腳本錄製自訂語音：

- **Phonetic standard，最適合整體品質**：「When the sunlight strikes
  raindrops in the air, they act like a prism and form a rainbow. The rainbow
  is a division of white light into many beautiful colors. These take the
  shape of a long round arch.」

- **Storyteller，最適合捕捉情感與動態範圍**：「I couldn't
  believe my eyes when I opened the dusty, old book. A small golden key
  clattered onto the wooden floor. 'Where did this come from?' I whispered to
  myself, feeling a sudden thrill of excitement. Everything was about to
  change.」

### 設定自訂語音

在您透過 WebSocket 連線傳送的初始 `setup` 酬載中設定自訂語音：

```python
import base64
import json
import websockets

# Load custom voice audio (PCM s16le, e.g., 24kHz)
with open("/path/to/your/audio_sample.wav", "rb") as f:
    wav_b64 = base64.b64encode(f.read()).decode("utf-8")

# Setup generation config with custom voice
GENERATION_CONFIG = {
    "response_modalities": ["AUDIO"],
    "speech_config": {
        "voice_config": {
            "replicated_voice_config": {
                "voice_sample_audio": "VOICE_SAMPLE",
                "mime_type": "VOICE_MIME_TYPEaudio/pcm;rate=24000",
            }
        }
    },
}

# Session setup message
SETUP_MESSAGE = {
    "setup": {
        "model": "gemini-3.8-live",
        "generation_config": GENERATION_CONFIG,
        "system_instruction": {
            "parts": [{"text": "Your system instruction here"}]
        },
        "input_audio_transcription": {},
        "output_audio_transcription": {},
    }
}
```

請替換下列內容：

- <var translate="no">VOICE_SAMPLE</var>：以 base64 編碼的 PCM 音訊字串（10-20 秒
  樣本）。

- <var translate="no">VOICE_MIME_TYPE</var>：PCM 音訊的 MIME 類型，例如
  `"audio/pcm;rate=24000"`。

您可以將自訂語音與預建虛擬頭像或自訂虛擬頭像搭配使用。詳情請參閱[設定即時虛擬頭像](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-live-avatars.md.txt)。

## 設定語音活動偵測

*語音活動偵測*（VAD）讓模型能辨識有人正在說話。這對於打造自然的對話至關重要，因為它讓使用者能隨時打斷模型。

當 VAD 偵測到打斷時，正在進行的生成會被取消並捨棄。只有已經傳送給用戶端的資訊會保留在工作階段記錄中。接著，伺服器會傳送 `BidiGenerateContentServerContent`
訊息來回報這次打斷。伺服器也會捨棄所有待處理的函式呼叫，並傳送一則帶有已取消呼叫 ID 的 `BidiGenerateContentServerContent` 訊息。

### Python

```python
config = {
    "response_modalities": ["audio"],
    "realtime_input_config": {
        "automatic_activity_detection": {
            "disabled": False, # default
            "start_of_speech_sensitivity": "low",
            "end_of_speech_sensitivity": "low",
            "prefix_padding_ms": 20,
            "silence_duration_ms": 100,
        }
    }
}
      
```

## 後續步驟

- [啟動及管理即時工作階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session.md.txt)
- [傳送音訊與視訊串流](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/send-audio-video-streams.md.txt)
- [設定 Gemini 功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-gemini-capabilities.md.txt)
- [Gemini Live API 最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/best-practices.md.txt)
