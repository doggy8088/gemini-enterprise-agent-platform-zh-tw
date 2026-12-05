---
title: "語音設計"
original_title: "Voice design"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design"
lastmod: "2026-12-04T00:47:13+00:00"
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

你可以使用*語音設計*功能，透過自然語言描述來建立自訂語音。你不需要選用
預建語音或錄製參考音訊，只要描述角色的年齡、音色、口音和基本說話方式，
就能建立語音。Voices API 會將語音儲存在你的專案中，並傳回可重複使用的
`voice_...` ID，供你在語音生成請求中傳入。

設計出的語音可搭配以下兩種模型使用：
[Gemini 3.8 Flash TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts.md.txt)
(`gemini-3.8-flash-tts`) and
[Gemini 3.8 Flash-Lite TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts.md.txt)
(`gemini-3.8-flash-lite-tts`).

## 語音設計的運作方式

1. **建立提示詞語音**：呼叫 Voices API 的 `create` 方法，將 `voice.type` 設為 `VOICE_TYPE_PROMPTED`、`store` 設為 `true`。
2. **取得語音 ID 和範例**：Voices API 會生成語音、將其儲存在你的專案中，並在 `id` 欄位傳回其 ID（例如 `voice_abc123...`），在 `sample_audio` 欄位傳回語音範例。
3. **生成語音**：呼叫 `generateContent` 或 `streamGenerateContent` 時，在 `speechConfig.voiceConfig.voice` 中傳入語音 ID。

## 事前準備

請先完成 Gemini TTS 頁面中
[事前準備](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#before-you-begin)
的步驟。Voices API 可透過 `v1beta1` API 版本在 `global` 位置使用。

## 建立設計語音

在請求中設定下列欄位：

- `store`：必須為 `true`。設計語音一律儲存在你的專案中。
- `voice.type`：`VOICE_TYPE_PROMPTED`。
- `voice.prompted.input`：語音的自然語言描述。
- `voice.display_name`、`voice.gender`、`voice.language_code`：語音的選用中繼資料。

不要設定 `voice.model`。同時設定模型與 `store: true` 的請求會失敗，
並傳回 `INVALID_ARGUMENT` 錯誤。

設計語音可能需要幾秒鐘。Python 範例將請求逾時設為 60 秒。

回應包含下列欄位：

- `id`：新語音的 ID。
- `sample_audio`：語音範例。`data` 欄位存放以 base64 編碼的音訊，`mime_type` 欄位則標示其編碼格式。預設情況下，範例是完整的 WAV 檔案（`audio/wav`），帶有 RIFF 標頭：16 位元 PCM、24 kHz、單聲道。有些語音可能會改為傳回無標頭的 16 位元 PCM（`audio/l16; rate=24000; channels=1`），因此請在儲存音訊前先檢查 `mime_type`。
- `usage`：該請求使用的 token 數量。詳情請參閱
  [定價](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt#pricing)。

### Python

```python
import base64
import wave

from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

voice = client.voices.create(
    store=True,
    voice={
        "type": "VOICE_TYPE_PROMPTED",
        "display_name": "Warm British Astronomer",
        "gender": "male",
        "language_code": "en-GB",
        "prompted": {
            "input": (
                "A warm, thoughtful astronomer in his late 60s with a gentle"
                " British accent, speaking with quiet wonder."
            )
        },
    },
    timeout=60,
)

print(f"Created voice ID: {voice.id}")

# Save the voice sample. The SDK returns sample_audio.data as a base64
# string. By default, it's a complete WAV file (audio/wav). For
# compatibility, add a WAV header if the sample is raw 16-bit PCM
# (audio/l16).
sample = base64.b64decode(voice.sample_audio.data)
if voice.sample_audio.mime_type.lower().startswith("audio/l16"):
    with wave.open("voice_sample.wav", "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(24000)
        wf.writeframes(sample)
else:
    with open("voice_sample.wav", "wb") as f:
        f.write(sample)
```

### REST

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/voices \
  -d '{
    "store": true,
    "voice": {
      "type": "VOICE_TYPE_PROMPTED",
      "displayName": "Warm British Astronomer",
      "gender": "male",
      "languageCode": "en-GB",
      "prompted": {
        "input": "A warm, thoughtful astronomer in his late 60s with a gentle British accent, speaking with quiet wonder."
      }
    }
  }' > created_voice.json

# Print the voice ID and the encoding of the voice sample.
jq -r '.id, .sample_audio.mime_type' created_voice.json

# Decode the voice sample.
jq -r '.sample_audio.data' created_voice.json | base64 --decode > voice_sample.wav
```

預設情況下，`sample_audio.mime_type` 為 `audio/wav`，`voice_sample.wav` 檔案是完整的 WAV 檔案。如果 `mime_type` 為 `audio/l16`，檔案包含的是無標頭的 16 位元 PCM 音訊（24 kHz、單聲道），大多數播放器需要先加上 WAV 標頭才能開啟。

如要以你自己的文字試聽這個語音，請依下一節的說明用它來生成語音。如要之後在不重新描述的情況下變更語音的某些特徵，請使用[語音重混](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-remixing.md.txt)來重混它。

## 使用設計語音生成語音

在 `speechConfig.voiceConfig.voice` 中傳入語音 ID：

### Python

```python
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

response = client.models.generate_content(
    model="gemini-3.8-flash-tts",
    contents=[{
        "role": "user",
        "parts": [{
            "text": (
                "Look out past the rings of Saturn. Those faint photons left"
                " their source millions of years ago."
            ),
            "speech_metadata": {"style": "reflective and awe-inspired"},
        }],
    }],
    config={
        "response_modalities": ["AUDIO"],
        "speech_config": {"voice_config": {"voice": "VOICE_ID"}},
    },
)

# The SDK has already decoded the base64 audio, so inline_data.data is a
# complete WAV file by default.
with open("designed_voice.wav", "wb") as f:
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
        "text": "Look out past the rings of Saturn. Those faint photons left their source millions of years ago.",
        "speechMetadata": {"style": "reflective and awe-inspired"}
      }]
    }],
    "generationConfig": {
      "responseModalities": ["AUDIO"],
      "speechConfig": {
        "voiceConfig": {"voice": "VOICE_ID"}
      }
    }
  }' | jq -r '.candidates[0].content.parts[0].inlineData.data' | base64 --decode > designed_voice.wav
```

將 <var translate="no">VOICE_ID</var> 換成 `create` 方法傳回的語音 ID。

## 管理已儲存的語音

你可以列出、取得及刪除儲存在專案中的語音，包括設計語音、
[重混語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-remixing.md.txt)，以及
[已儲存的複製語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-replication.md.txt#create-stored)。
`list` 方法會先傳回儲存在你專案中的語音，接著傳回預建語音和
[Extended Voice Library](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#voice-library)
語音。如要只列出儲存在專案中的語音，請將 `type` 篩選條件設為
`prompted` 和 `replicated`，如下列範例所示。`prompted`
類型同時包含設計語音與重混語音。`get` 方法也會在
`sample_audio` 欄位中傳回設計語音或重混語音的範例。

### Python

```python
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

# List the voices stored in your project.
for voice in client.voices.list(type_=["prompted", "replicated"]).voices or []:
    print(voice.id, voice.display_name, voice.type)

# Get a voice by ID.
voice = client.voices.get(id="VOICE_ID")

# Delete a voice.
client.voices.delete(id="VOICE_ID")
```

### REST

```bash
# List the voices stored in your project.
curl -G \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/voices \
  --data-urlencode "type=prompted" \
  --data-urlencode "type=replicated"

# Get a voice by ID.
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/voices/VOICE_ID

# Delete a voice.
curl -X DELETE \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/voices/VOICE_ID
```

### 限制

- 已儲存的語音會在最後一次使用的一年後到期。使用語音生成語音，或將其作為[重混](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-remixing.md.txt)的基礎語音，會重新起算這段期間，因此經常使用的語音不會到期。請刪除不再需要的語音。
- 語音建立請求受每專案每分鐘配額限制。超過配額時，`create` 方法會傳回 `RESOURCE_EXHAUSTED` 錯誤，請稍候再重試。詳情請參閱 [配額與系統限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt)。

## 定價

建立設計語音會依 Gemini 3.8 Flash TTS 的費率，以文字輸入 token 和音訊輸出
token 計費。音訊輸出 token 涵蓋 Voices API 生成的語音範例。`create`
回應中的 `usage` 欄位會列出這兩項數量。例如，
[建立範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt#create) 中那句一句話的描述，
約使用 220 個輸入 token 和約 1,100 個輸出 token。

`get`、`list` 和 `delete` 方法不計費。使用設計語音生成的語音，
會依你呼叫的模型費率計費。

token 費率請參閱
[Gemini Enterprise 定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。

## 提示詞最佳做法

- **將永久特徵寫入語音描述**：建立語音時就定義年齡、性別、音色、聲音質地和地區口音，不要寫在 `speech_metadata.style` 中。
- **以 `speech_metadata.style` 表達情境情緒**：建立語音後，使用簡短的 `style` 值（例如 `"whispered urgently"` 或 `"cheerful and energetic"`）來引導每一輪的表現，同時不改變說話者的身分特徵。
- **具體且簡潔**：清楚的一到兩句描述，例如 *「30 多歲、帶著些許中西部口音、聲音明亮有活力的體育播報員」*，比冗長或自相矛盾的段落更能產生一致的結果。

## 後續步驟

- 使用 [語音重混](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-remixing.md.txt) 編輯設計語音或預建語音。
- 使用 [語音複製](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-replication.md.txt) 複製現有說話者的聲音。
- 在 [使用 Gemini TTS 生成語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt) 中瞭解輪次層級的風格設定、行內標記和多說話者對話。