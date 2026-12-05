---
title: "語音複製"
original_title: "Voice replication"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-replication"
lastmod: "2026-12-04T00:47:42+00:00"
---

> [!WARNING]
> **Preview**
>
>
> This product or feature is a Generative AI Preview offering, subject to the
> "Pre-GA Offerings Terms" of the
> [Google Cloud Service Specific Terms](https://cloud.google.com/terms/service-terms). For this Generative AI Preview
> offering, Customers may elect to use it for production or commercial
> purposes, or disclose Generated Output to third-parties, and may process
> personal data as outlined in the
> [Cloud Data Processing Addendum](https://cloud.google.com/terms/data-processing-addendum), subject to the obligations and
> restrictions described in the agreement under which you access Google
> Cloud.

> [!NOTE]
> 如需進一步瞭解，
> 請在下列任一環境中執行「Gemini 3.8 Flash TTS」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/audio/speech/getting-started/gemini_3_8_flash_tts.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Faudio%2Fspeech%2Fgetting-started%2Fgemini_3_8_flash_tts.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/audio/speech/getting-started/gemini_3_8_flash_tts.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/audio/speech/getting-started/gemini_3_8_flash_tts.ipynb)

你可以使用*語音複製*功能，從一小段音訊範例重現說話者的聲音、語氣、
節奏和音色。以下兩種模型都支援語音複製：
[Gemini 3.8 Flash TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts.md.txt)
(`gemini-3.8-flash-tts`) and
[Gemini 3.8 Flash-Lite TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts.md.txt)
(`gemini-3.8-flash-lite-tts`) support voice replication.

如要複製語音，你需要將說話者的參考錄音（`source_audio`），以及同一位
說話者朗讀同意聲明的錄音（`consent_audio`）傳送給 Voices API。服務會驗證
同意聲明，並傳回複製語音的識別碼。之後你只要在 `generateContent` 或
`streamGenerateContent` 請求的 `speechConfig.voiceConfig.voice` 中傳入該
識別碼即可，不必再次上傳音訊。

## 儲存模式

建立複製語音時，`store` 欄位可選擇兩種儲存模式之一：

- **已儲存語音（`store: true`）**：Google 會將複製語音儲存在你的專案中，並在 `id` 欄位傳回語音 ID（`voice_...`）。你可以使用 Voices API 列出、取得及刪除已儲存的語音。
- **語音複製金鑰（`store: false`）**：Google 不會儲存複製語音。服務會在 `key` 欄位傳回加密的語音複製金鑰（`voicekey_...`），由你的應用程式負責保存金鑰。如果你的工作負載要求 Google 不保留語音設定檔，請使用這個模式。

| 儲存模式 | 識別碼 | 管理方式 | 到期時間 |
|---|---|---|---|
| 已儲存語音（`store: true`） | `voice_...` | Voices API 的 `list`、`get` 和 `delete` 方法 | 最後一次使用後 1 年 |
| 語音複製金鑰（`store: false`） | `voicekey_...` | 由你的應用程式儲存，Google 不保留金鑰 | 建立後 7 天 |

使用已儲存語音生成語音會重新起算其一年保留期間，因此經常使用的語音不會
到期。使用已到期語音複製金鑰的請求會失敗並傳回 `INVALID_ARGUMENT` 錯誤；
使用已刪除或已到期之已儲存語音的請求，則會失敗並傳回 `NOT_FOUND` 錯誤。
如要持續使用某個複製語音，請在它到期前重新建立。

## 事前準備

請先完成 Gemini TTS 頁面中
[事前準備](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#before-you-begin)
的步驟。Voices API 可透過 `v1beta1` API 版本在 `global` 位置使用。

## 音訊與同意聲明要求

每個建立複製語音的請求，都需要同一位成年說話者的兩段錄音：

- **參考音訊（`source_audio`）**：60 秒乾淨、自然的說話錄音，來自你想複製其聲音的說話者。範例越長，效果通常越好。
- **同意音訊（`consent_audio`）**：同一位說話者逐字朗讀其語言同意聲明的
  錄音。各語言的聲明請參閱
  [支援的語言與同意聲明](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-replication.md.txt#consent-statements)。
  英語的聲明如下：

  > *"I am the owner of this voice and have consented to the creation of a
  > synthetic model of my voice through the use of Google Cloud."*

兩段錄音都必須是 WAV 檔案，格式為 16 位元小端序線性 PCM、單聲道、24 kHz。

如果同意錄音與同意聲明不符，或音訊不符合使用指南，`create` 請求會失敗，
並傳回說明問題的 `INVALID_ARGUMENT` 錯誤。

## 建立已儲存的複製語音

在請求中設定下列欄位：

- `store`：`true`。
- `voice.type`：`VOICE_TYPE_REPLICATED`。
- `voice.display_name`：選用。語音的名稱。
- `voice.replicated.source_audio` 和 `voice.replicated.consent_audio`：以 base64 編碼的參考錄音與同意錄音，兩者的 `mime_type` 皆設為 `audio/wav`。

不要設定 `voice.model`。同時設定模型與 `store: true` 的請求會失敗，
並傳回 `INVALID_ARGUMENT` 錯誤。

回應會在 `id` 欄位傳回語音 ID。

### Python

```python
import base64

from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

with open("SOURCE_AUDIO_PATH", "rb") as f:
    source_b64 = base64.b64encode(f.read()).decode("utf-8")

with open("CONSENT_AUDIO_PATH", "rb") as f:
    consent_b64 = base64.b64encode(f.read()).decode("utf-8")

replicated_voice = client.voices.create(
    store=True,
    voice={
        "type": "VOICE_TYPE_REPLICATED",
        "display_name": "Custom replicated speaker",
        "replicated": {
            "source_audio": {"mime_type": "audio/wav", "data": source_b64},
            "consent_audio": {"mime_type": "audio/wav", "data": consent_b64},
        },
    },
    timeout=60,
)

# The voice ID starts with "voice_".
print(f"Created voice ID: {replicated_voice.id}")
```

### REST

```bash
SOURCE_B64=$(base64 -w 0 SOURCE_AUDIO_PATH)
CONSENT_B64=$(base64 -w 0 CONSENT_AUDIO_PATH)

cat > request.json <<EOF
{
  "store": true,
  "voice": {
    "type": "VOICE_TYPE_REPLICATED",
    "displayName": "Custom replicated speaker",
    "replicated": {
      "sourceAudio": {"mimeType": "audio/wav", "data": "${SOURCE_B64}"},
      "consentAudio": {"mimeType": "audio/wav", "data": "${CONSENT_B64}"}
    }
  }
}
EOF

curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/voices \
  -d @request.json | jq -r '.id'
```

請替換下列值：

- <var translate="no">PROJECT_ID</var>：你的 Google Cloud 專案 ID。
- <var translate="no">SOURCE_AUDIO_PATH</var>：參考 WAV 檔案的路徑。
- <var translate="no">CONSENT_AUDIO_PATH</var>：同意 WAV 檔案的路徑。

如要列出、取得或刪除已儲存的複製語音，方法與設計語音相同。詳情請參閱
[管理已儲存的語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt#manage)。

## 建立語音複製金鑰

在請求中設定下列欄位：

- `store`：`false`。
- `voice.type`：`VOICE_TYPE_REPLICATED`。
- `voice.model`：必填。用來建立金鑰的 Gemini 3.8 TTS 模型，例如 `gemini-3.8-flash-tts`。這把金鑰可搭配兩種 Gemini 3.8 TTS 模型使用。
- `voice.replicated.source_audio` 和 `voice.replicated.consent_audio`：以 base64 編碼的參考錄音與同意錄音，兩者的 `mime_type` 皆設為 `audio/wav`。

回應會在 `key` 欄位傳回語音複製金鑰。

### Python

```python
import base64

from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

with open("SOURCE_AUDIO_PATH", "rb") as f:
    source_b64 = base64.b64encode(f.read()).decode("utf-8")

with open("CONSENT_AUDIO_PATH", "rb") as f:
    consent_b64 = base64.b64encode(f.read()).decode("utf-8")

replicated_voice = client.voices.create(
    store=False,
    voice={
        "model": "gemini-3.8-flash-tts",
        "type": "VOICE_TYPE_REPLICATED",
        "replicated": {
            "source_audio": {"mime_type": "audio/wav", "data": source_b64},
            "consent_audio": {"mime_type": "audio/wav", "data": consent_b64},
        },
    },
    timeout=60,
)

# Store the key in your application. It starts with "voicekey_".
voice_key = replicated_voice.key
```

### REST

```bash
SOURCE_B64=$(base64 -w 0 SOURCE_AUDIO_PATH)
CONSENT_B64=$(base64 -w 0 CONSENT_AUDIO_PATH)

cat > request.json <<EOF
{
  "store": false,
  "voice": {
    "model": "gemini-3.8-flash-tts",
    "type": "VOICE_TYPE_REPLICATED",
    "replicated": {
      "sourceAudio": {"mimeType": "audio/wav", "data": "${SOURCE_B64}"},
      "consentAudio": {"mimeType": "audio/wav", "data": "${CONSENT_B64}"}
    }
  }
}
EOF

curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/voices \
  -d @request.json | jq -r '.key'
```

## 使用複製語音生成語音

在 `speechConfig.voiceConfig.voice` 中傳入語音 ID 或語音複製金鑰：

### Python

```python
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

response = client.models.generate_content(
    model="gemini-3.8-flash-tts",
    contents=[{
        "role": "user",
        "parts": [{
            "text": "Hello! This audio was generated with a replicated voice.",
            "speech_metadata": {"style": "warm and conversational"},
        }],
    }],
    config={
        "response_modalities": ["AUDIO"],
        "speech_config": {"voice_config": {"voice": "VOICE"}},
    },
)

# The SDK has already decoded the base64 audio, so inline_data.data is a
# complete WAV file by default.
with open("replicated_voice.wav", "wb") as f:
    f.write(response.candidates[0].content.parts[0].inline_data.data)
```

### REST

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.8-flash-tts:generateContent \
  -d '{
    "contents": [{
      "role": "user",
      "parts": [{
        "text": "Hello! This audio was generated with a replicated voice.",
        "speechMetadata": {"style": "warm and conversational"}
      }]
    }],
    "generationConfig": {
      "responseModalities": ["AUDIO"],
      "speechConfig": {
        "voiceConfig": {"voice": "VOICE"}
      }
    }
  }' | jq -r '.candidates[0].content.parts[0].inlineData.data' | base64 --decode > replicated_voice.wav
```

將 <var translate="no">VOICE</var> 換成 `create` 方法傳回的語音 ID
（`voice_...`）或語音複製金鑰（`voicekey_...`）。

語音建立請求受每專案每分鐘配額限制。超過配額時，`create` 方法會傳回
`RESOURCE_EXHAUSTED` 錯誤。詳情請參閱
[配額與系統限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt)。

## 支援的語言與同意聲明

Voices API 會將 `consent_audio` 的轉錄文字與同意聲明比對，以驗證同意。
說話者必須逐字朗讀其語言的聲明：

| 語言 | BCP-47 代碼 | 同意聲明 |
|---|---|---|
| 南非語 | `af` | Ek is die eienaar van hierdie stem en het ingestem tot die skep van 'n sintetiese model van my stem deur die gebruik van Google Cloud. |
| 阿爾巴尼亞語 | `sq` | Unë jam pronari i këtij zëri dhe kam dhënë pëlqimin për krijimin e një modeli sintetik të zërit tim përmes përdorimit të Google Cloud. |
| 阿姆哈拉語 | `am` | የዚህ ድምጽ ባለቤት እኔ ነኝ እና የጉግል ክላውድን በመጠቀም የድምፄ ሰው ሰራሽ ሞዴል እንዲፈጠር ተስማምቻለሁ። |
| 阿拉伯語 | `ar` | أنا صاحب هذا الصوت وقد وافقت على إنشاء نموذج اصطناعي لصوتي باستخدام خدمة جوجل كلاود. |
| 亞美尼亞語 | `hy` | Ես այս ձայնի սեփականատերն եմ և համաձայնություն եմ տվել Google Cloud-ի միջոցով իմ ձայնի սինթետիկ մոդելի ստեղծմանը։ |
| 亞塞拜然語 | `az` | Mən bu səsin sahibiyəm və Google Cloud vasitəsilə səsimin sintetik modelinin yaradılmasına razılıq vermişəm. |
| 孟加拉語 | `bn` | আমি এই কণ্ঠস্বরের মালিক এবং গুগল ক্লাউড ব্যবহারের মাধ্যমে আমার কণ্ঠস্বরের একটি কৃত্রিম মডেল তৈরিতে সম্মতি দিয়েছি। |
| 巴斯克語 | `eu` | Ahots honen jabea naiz eta nire ahotsaren eredu sintetiko bat sortzeko baimena eman dut Google Cloud erabiliz. |
| 白俄羅斯語 | `be` | Я з'яўляюся ўладальнікам гэтага голасу і даў згоду на стварэнне сінтэтычнай мадэлі майго голасу з дапамогай Google Cloud |
| 保加利亞語 | `bg` | Аз съм собственикът на този глас и съм дал съгласието си за създаването на синтетичен модел на моя глас чрез използването на Google Cloud. |
| 緬甸語 | `my` | ကျွန်ုပ်သည် ဤအသံ၏ပိုင်ရှင်ဖြစ်ပြီး Google Cloud ကိုအသုံးပြုခြင်းဖြင့် ကျွန်ုပ်၏အသံ၏ ပေါင်းစပ်ပုံစံတစ်ခု ဖန်တီးရန် သဘောတူပါသည်။ |
| 加泰隆尼亞語 | `ca` | Sóc el propietari d'aquesta veu i he donat el meu consentiment per a la creació d'un model sintètic de la meva veu mitjançant l'ús de Google Cloud. |
| 宿霧語 | `ceb` | Ako ang tag-iya niining tingog ug miuyon sa paghimo og sintetikong modelo sa akong tingog pinaagi sa paggamit sa Google Cloud. |
| 華語（普通話） | `cmn` | 我是这段声音的所有者，并已同意通过 Google Cloud 创建我的声音合成模型。 |
| 克羅埃西亞語 | `hr` | Vlasnik sam ovog glasa i pristao sam na izradu sintetičkog modela mog glasa putem Google Clouda. |
| 捷克語 | `cs` | Jsem vlastníkem tohoto hlasu a souhlasil(a) jsem s vytvořením syntetického modelu mého hlasu pomocí služby Google Cloud. |
| 丹麥語 | `da` | Jeg ejer denne stemme og har givet samtykke til oprettelsen af en syntetisk model af min stemme ved hjælp af Google Cloud. |
| 荷蘭語 | `nl` | Ik ben de eigenaar van deze stem en heb toestemming gegeven voor het creëren van een synthetisch model van mijn stem via Google Cloud. |
| 英語 | `en` | I am the owner of this voice and have consented to the creation of a synthetic model of my voice through the use of Google Cloud |
| 愛沙尼亞語 | `et` | Olen selle hääle omanik ja olen andnud nõusoleku oma hääle sünteetilise mudeli loomiseks Google Cloudi abil. |
| 菲律賓語 | `fil` | Ako ang may-ari ng boses na ito at pumayag sa paglikha ng isang sintetikong modelo ng aking boses sa pamamagitan ng paggamit ng Google Cloud. |
| 芬蘭語 | `fi` | Olen tämän äänen omistaja ja olen antanut suostumukseni synteettisen ääneni mallintamiseen Google Cloudin avulla. |
| 法語 | `fr` | Je suis propriétaire de cette voix et j'ai consenti à la création d'un modèle synthétique de ma voix grâce à l'utilisation de Google Cloud. |
| 加利西亞語 | `gl` | Son o propietario desta voz e dei o meu consentimento para a creación dun modelo sintético da miña voz mediante o uso de Google Cloud. |
| 喬治亞語 | `ka` | მე ვარ ამ ხმის მფლობელი და დავთანხმდი ჩემი ხმის სინთეზური მოდელის შექმნას Google Cloud-ის გამოყენებით. |
| 德語 | `de` | Ich bin der Inhaber dieser Stimme und habe der Erstellung eines synthetischen Modells meiner Stimme mithilfe von Google Cloud zugestimmt. |
| 希臘語 | `el` | Είμαι ο κάτοχος αυτής της φωνής και έχω συναινέσει στη δημιουργία ενός συνθετικού μοντέλου της φωνής μου μέσω της χρήσης του Google Cloud. |
| 古吉拉特語 | `gu` | હું આ અવાજનો માલિક છું અને ગૂગલ ક્લાઉડના ઉપયોગ દ્વારા મારા અવાજનું સિન્થેટિક મોડેલ બનાવવા માટે સંમતિ આપી છે. |
| 海地克里奧爾語 | `ht` | Mwen se pwopriyetè vwa sa a epi mwen bay konsantman pou kreyasyon yon modèl sentetik vwa mwen atravè itilizasyon Google Cloud. |
| 希伯來語 | `he` | אני הבעלים של קול זה והסכמתי ליצירת מודל סינתטי של קולי באמצעות Google Cloud. |
| 印地語 | `hi` | मैं इस आवाज का स्वामी हूं और मैंने Google क्लाउड के उपयोग के माध्यम से अपनी आवाज का कृत्रिम मॉडल बनाने की सहमति दी है। |
| 匈牙利語 | `hu` | Én vagyok a hang tulajdonosa, és hozzájárultam ahhoz, hogy a Google Cloud segítségével szintetikus modellt készítsenek a hangomról. |
| 冰島語 | `is` | Ég er eigandi þessarar raddar og hef samþykkt að búið sé til tilbúið líkan af rödd minni með því að nota Google Cloud. |
| 印尼語 | `id` | Saya adalah pemilik suara ini dan telah menyetujui pembuatan model sintetis suara saya melalui penggunaan Google Cloud. |
| 義大利語 | `it` | Sono il proprietario di questa voce e ho acconsentito alla creazione di un modello sintetico della mia voce tramite l'utilizzo di Google Cloud. |
| 日語 | `ja` | 私はこの音声の所有者であり、Google Cloud を利用して私の音声の合成モデルを作成することに同意しました。 |
| 爪哇語 | `jv` | Aku sing nduwèni swara iki lan wis sarujuk kanggo nggawé model sintetis swaraku liwat panggunaan Google Cloud. |
| 卡納達語 | `kn` | ನಾನು ಈ ಧ್ವನಿಯ ಮಾಲೀಕ ಮತ್ತು Google Cloud ಬಳಕೆಯ ಮೂಲಕ ನನ್ನ ಧ್ವನಿಯ ಸಂಶ್ಲೇಷಿತ ಮಾದರಿಯನ್ನು ರಚಿಸಲು ಸಮ್ಮತಿಸಿದ್ದೇನೆ. |
| 韓語 | `ko` | 저는 이 음성의 소유자이며, Google Cloud를 사용하여 제 음성의 합성 모델을 생성하는 데 동의했습니다. |
| 寮語 | `lo` | ຂ້ອຍເປັນເຈົ້າຂອງສຽງນີ້ ແລະ ໄດ້ຍິນຍອມໃຫ້ສ້າງຮູບແບບສັງເຄາະສຽງຂອງຂ້ອຍຜ່ານການນຳໃຊ້ Google Cloud |
| 拉丁語 | `la` | Huius vocis dominus sum et consensi sum ad creandum exemplar syntheticum vocis meae per usum Google Cloud. |
| 拉脫維亞語 | `lv` | Esmu šīs balss īpašnieks un esmu piekritis sintētiska manas balss modeļa izveidei, izmantojot Google Cloud. |
| 立陶宛語 | `lt` | Esu šio balso savininkas ir sutikau, kad naudojant „Google Cloud" būtų sukurtas sintetinis mano balso modelis. |
| 盧森堡語 | `lb` | Ech sinn de Besëtzer vun dëser Stëmm an hunn der Erstellung vun engem synthetesche Modell vu menger Stëmm mat Hëllef vu Google Cloud zougestëmmt. |
| 馬其頓語 | `mk` | Јас сум сопственик на овој глас и се согласив за создавање синтетички модел на мојот глас преку користење на Google Cloud. |
| 馬拉加斯語 | `mg` | Izaho no tompon'ity feo ity ary nanaiky ny hamorona modely sentetika amin'ny feoko amin'ny alàlan'ny fampiasana ny Google Cloud. |
| 馬來語 | `ms` | Saya pemilik suara ini dan telah bersetuju untuk penciptaan model sintetik suara saya melalui penggunaan Google Cloud. |
| 馬拉雅拉姆語 | `ml` | ഈ ശബ്ദത്തിന്റെ ഉടമ ഞാനാണ്, Google ക്ലൗഡ് ഉപയോഗിച്ച് എന്റെ ശബ്ദത്തിന്റെ ഒരു സിന്തറ്റിക് മോഡൽ സൃഷ്ടിക്കാൻ ഞാൻ സമ്മതം നൽകിയിട്ടുണ്ട്. |
| 馬拉提語 | `mr` | मी या आवाजाचा मालक आहे आणि गूगल क्लाउडचा वापर करून माझ्या आवाजाचे कृत्रिम मॉडेल तयार करण्यास मी संमती दिली आहे. |
| 蒙古語 | `mn` | Би энэ дуу хоолойны эзэмшигч бөгөөд Google Cloud ашиглан өөрийн дуу хоолойны синтетик загварыг бүтээхийг зөвшөөрсөн. |
| 尼泊爾語 | `ne` | म यो आवाजको मालिक हुँ र गुगल क्लाउडको प्रयोग मार्फत मेरो आवाजको सिंथेटिक मोडेल सिर्जना गर्न सहमति दिएको छु। |
| 挪威語（書面挪威語） | `nb` | Jeg eier denne stemmen og har samtykket til at det opprettes en syntetisk modell av stemmen min ved bruk av Google Cloud. |
| 奧里亞語 | `or` | ମୁଁ ଏହି ଭଏସ୍‌ର ମାଲିକ ଏବଂ Google Cloud ବ୍ୟବହାର ମାଧ୍ୟମରେ ମୋ ଭଏସ୍‌ର ଏକ ସିନ୍ଥେଟିକ୍ ମଡେଲ୍ ତିଆରି କରିବାକୁ ସମ୍ମତି ଦେଇଛି। |
| 普什圖語 | `ps` | زه د دې غږ مالک یم او د ګوګل کلاوډ په کارولو سره مې د خپل غږ د مصنوعي ماډل جوړولو ته رضایت ورکړی دی. |
| 波斯語 | `fa` | من مالک این صدا هستم و با ایجاد یک مدل مصنوعی از صدایم از طریق استفاده از Google Cloud موافقت کرده‌ام. |
| 波蘭語 | `pl` | Jestem właścicielem tego głosu i wyraziłem zgodę na utworzenie syntetycznego modelu mojego głosu za pomocą Google Cloud |
| 葡萄牙語 | `pt` | Eu sou o proprietário desta voz e consinto com a criação de um modelo sintético da minha voz através do uso do Google Cloud. |
| 旁遮普語 | `pa` | ਮੈਂ ਇਸ ਆਵਾਜ਼ ਦਾ ਮਾਲਕ ਹਾਂ ਅਤੇ ਗੂਗਲ ਕਲਾਉਡ ਦੀ ਵਰਤੋਂ ਰਾਹੀਂ ਆਪਣੀ ਆਵਾਜ਼ ਦੇ ਇੱਕ ਸਿੰਥੈਟਿਕ ਮਾਡਲ ਨੂੰ ਬਣਾਉਣ ਲਈ ਸਹਿਮਤੀ ਦਿੱਤੀ ਹੈ। |
| 羅馬尼亞語 | `ro` | Sunt proprietarul acestei voci și am consimțit la crearea unui model sintetic al vocii mele prin utilizarea Google Cloud. |
| 俄語 | `ru` | Я являюсь владельцем этого голоса и дал согласие на создание синтетической модели моего голоса с использованием Google Cloud. |
| 塞爾維亞語 | `sr` | Ја сам власник овог гласа и пристао/ла сам на креирање синтетичког модела мог гласа коришћењем Google Cloud-а |
| 信德語 | `sd` | مان هن آواز جو مالڪ آهيان ۽ گوگل ڪلائوڊ جي استعمال ذريعي پنهنجي آواز جي هڪ مصنوعي ماڊل جي تخليق تي رضامندي ڏني آهي. |
| 僧伽羅語 | `si` | මම මෙම හඬෙහි හිමිකරු වන අතර Google Cloud භාවිතය හරහා මගේ හඬෙහි කෘතිම ආකෘතියක් නිර්මාණය කිරීමට කැමැත්ත පළ කර ඇත්තෙමි. |
| 斯洛伐克語 | `sk` | Som vlastníkom tohto hlasu a súhlasil/a som s vytvorením syntetického modelu môjho hlasu pomocou služby Google Cloud. |
| 斯洛維尼亞語 | `sl` | Sem lastnik tega glasu in sem privolil v ustvarjanje sintetičnega modela mojega glasu z uporabo storitve Google Cloud. |
| 西班牙語 | `es` | Soy el propietario de esta voz y he consentido la creación de un modelo sintético de mi voz mediante el uso de Google Cloud. |
| 史瓦希利語 | `sw` | Mimi ndiye mmiliki wa sauti hii na nimekubali kuundwa kwa modeli ya sauti yangu iliyotengenezwa kwa njia ya Google Cloud. |
| 瑞典語 | `sv` | Jag äger den här rösten och har samtyckt till att en syntetisk modell av min röst skapas med hjälp av Google Cloud. |
| 坦米爾語 | `ta` | இந்தக் குரலின் உரிமையாளர் நானே, மேலும் கூகிள் கிளவுடைப் பயன்படுத்தி எனது குரலின் செயற்கை மாதிரியை உருவாக்குவதற்கும் நான் ஒப்புதல் அளித்துள்ளேன். |
| 泰盧固語 | `te` | ఈ స్వరానికి నేను యజమానిని మరియు గూగుల్ క్లౌడ్‌ను ఉపయోగించి నా స్వరం యొక్క కృత్రిమ నమూనాను రూపొందించడానికి నేను సమ్మతించాను. |
| 泰語 | `th` | ฉันเป็นเจ้าของเสียงนี้และได้ยินยอมให้สร้างแบบจำลองเสียงสังเคราะห์ของเสียงฉันโดยใช้ Google Cloud |
| 土耳其語 | `tr` | Bu sesin sahibi benim ve Google Cloud kullanılarak sesimin sentetik bir modelinin oluşturulmasına izin verdim. |
| 烏克蘭語 | `uk` | Я є власником цього голосу та дав згоду на створення синтетичної моделі мого голосу за допомогою Google Cloud |
| 烏爾都語 | `ur` | میں اس آواز کا مالک ہوں اور میں نے گوگل کلاؤڈ کے استعمال کے ذریعے اپنی آواز کا مصنوعی ماڈل بنانے پر رضامندی دی ہے۔ |
| 越南語 | `vi` | Tôi là chủ sở hữu giọng nói này và đã đồng ý cho phép tạo ra một mô hình tổng hợp giọng nói của mình thông qua việc sử dụng Google Cloud. |

## 最佳做法

- **在安靜的環境中錄音**：盡量減少回音、背景噪音、音樂和重疊的人聲。輸出品質取決於 `source_audio` 的品質。
- **讓錄音條件一致**：在同一個房間、使用同一支麥克風錄製 `source_audio` 和 `consent_audio`，讓說話者驗證能順利通過。
- **轉換為要求的格式**：編碼前，先將錄音重新取樣為 24 kHz、單聲道、16 位元 PCM WAV。
- **預先規劃續期**：語音複製金鑰的有效期限為七天，已儲存語音則在最後一次使用的一年後到期。請保留來源錄音與同意錄音，或建立收集這些錄音的流程，以便在到期前重新建立語音。

## 後續步驟

- 使用 [語音設計](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt) 從文字描述建立自訂語音。
- 使用 [語音混音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-remixing.md.txt)編輯設計或預建語音。
- 在 [使用 Gemini TTS 生成語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt) 中瞭解輪次層級的風格設定、行內標記和多說話者對話。