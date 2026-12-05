---
title: "使用語音混音建立自訂語音"
original_title: "Create a custom voice with voice remixing"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-remixing"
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
> 如要深入瞭解，請在下列其中一個環境中執行「Gemini 3.8 Flash TTS」筆記本：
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

您可以透過*語音混音*功能編輯現有語音，建立新的自訂語音。您不需要從頭描述一個語音，只要選擇一個*基礎語音*，再描述要做的變更，例如不同的年齡、音調、能量、音色或口音。Voices API 會將結果儲存為專案中的新語音，並傳回可重複使用的 `voice_...` ID，供您在語音產生請求中傳入。

您可以混音下列語音：

- [預建語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#prebuilt-voices)，例如 `Puck` 或 `Kore`。
- [Extended Voice Library](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#voice-library) 語音。
- [設計語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt)或先前已混音並儲存在您專案中的語音。

混音語音可搭配下列兩種模型使用：[Gemini 3.8 Flash TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts.md.txt)（`gemini-3.8-flash-tts`）與 [Gemini 3.8 Flash-Lite TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts.md.txt)（`gemini-3.8-flash-lite-tts`）。

## 語音混音的運作方式

語音混音使用與[語音設計](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt)相同的 Voices API `create` 方法，並加上 `voice.prompted.base_voice` 欄位：

1. **選擇基礎語音並描述變更**：呼叫 Voices API 的 `create` 方法，將 `voice.type` 設為 `VOICE_TYPE_PROMPTED`、`store` 設為 `true`、`voice.prompted.base_voice` 設為現有語音的名稱或 ID，並將 `voice.prompted.input` 設為變更內容的描述。
2. **取得新的語音 ID 與範例**：Voices API 會將您的變更套用到基礎語音，將結果儲存為專案中的新語音，並在 `id` 欄位中傳回其 ID（例如 `voice_abc123...`），在 `sample_audio` 欄位中傳回該語音的範例。基礎語音本身不會改變。
3. **產生語音或再次混音**：呼叫 `generateContent` 或 `streamGenerateContent` 時，請在 `speechConfig.voiceConfig.voice` 中傳入新的語音 ID。若要進一步微調語音，請在另一個 `create` 請求中將新的語音 ID 作為 `base_voice` 傳入。

## 事前準備

若要使用 Python 範例，請安裝 2.33.0 以上版本的 [Google Gen AI SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/libraries.md.txt)：

```bash
pip install --upgrade "google-genai>=2.33.0"
```

Voices API 可透過 `v1beta1` API 版本，在 `global` 位置使用。

### 所需角色

若要取得混音語音並以其產生語音所需的權限，請要求管理員在您的 Google Cloud 專案中授予您下列 IAM 角色：

- 建立、列出、取得及刪除語音，並產生語音：[Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)（`roles/aiplatform.user`）

如需瞭解授予角色的詳細資訊，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

您或許也可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。

## 建立混音語音

請在請求中設定下列欄位：

- `store`：必須為 `true`。混音語音一律儲存在您的專案中。同時設定 `base_voice` 與 `store: false` 的請求會失敗，並傳回 `INVALID_ARGUMENT` 錯誤。
- `voice.type`：`VOICE_TYPE_PROMPTED`。
- `voice.prompted.base_voice`：要混音的語音。預建語音請使用語音名稱（例如 `Puck`），Extended Voice Library 語音請使用語音 ID，設計語音或混音語音則請使用 `voice_...` ID。如果該語音不存在，請求會失敗，並傳回 `NOT_FOUND` 錯誤。
- `voice.prompted.input`：以自然語言描述要對基礎語音做的變更。
- `voice.display_name`、`voice.gender`、`voice.language_code`：新語音的選用中繼資料。

請勿設定 `voice.model`。同時設定模型與 `store: true` 的請求會失敗，並傳回 `INVALID_ARGUMENT` 錯誤。

混音語音可能需要數秒時間。Python 範例會將請求逾時設為 60 秒。

回應包含下列欄位：

- `id`：新語音的 ID。
- `prompted.base_voice`：您混音的基礎語音。
- `sample_audio`：新語音的範例。`data` 欄位包含 base64 編碼的音訊，`mime_type` 欄位則標示其編碼。根據預設，範例是完整的 WAV 檔案（`audio/wav`），含有 RIFF 標頭：16 位元 PCM、24 kHz、單聲道。部分語音可能會改為傳回無標頭的 16 位元 PCM（`audio/l16; rate=24000; channels=1`），因此請在儲存音訊之前先檢查 `mime_type`。
- `usage`：該請求使用的 token 數量。如需詳細資訊，請參閱[計價](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-remixing.md.txt#pricing)。

下列範例會混音預建的 `Puck` 語音：

### Python

#### 安裝

```
pip install --upgrade google-genai
```

如要深入瞭解，請參閱 [SDK 參考文件](https://googleapis.github.io/python-genai/)。

設定環境變數，以便將 Google Gen AI SDK 與 Vertex AI 搭配使用：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

```python
import base64
import wave

from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

voice = client.voices.create(
    store=True,
    voice={
        "type": "VOICE_TYPE_PROMPTED",
        "display_name": "Older British Puck",
        "prompted": {
            "base_voice": "Puck",
            "input": (
                "Make the voice sound slightly older and more grounded, with a"
                " warm British accent and measured audiobook narration pacing."
            ),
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
    with wave.open("remixed_voice_sample.wav", "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(24000)
        wf.writeframes(sample)
else:
    with open("remixed_voice_sample.wav", "wb") as f:
        f.write(sample)
```

### REST

在使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。

HTTP 方法與網址：

```
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/voices
```

請求 JSON 主體：

```
{
  "store": true,
  "voice": {
    "type": "VOICE_TYPE_PROMPTED",
    "displayName": "Older British Puck",
    "prompted": {
      "baseVoice": "Puck",
      "input": "Make the voice sound slightly older and more grounded, with a warm British accent and measured audiobook narration pacing."
    }
  }
}
```

若要傳送您的請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已使用自己的使用者帳戶登入 `gcloud` CLI，方式是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或是使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（Cloud Shell 會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，查看目前使用中的帳戶。

將請求主體儲存至名為 `request.json` 的檔案，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/voices"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已使用自己的使用者帳戶登入 `gcloud` CLI，方式是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，查看目前使用中的帳戶。

將請求主體儲存至名為 `request.json` 的檔案，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/voices" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應。`sample_audio.data` 欄位已截斷。

```
{
  "id": "voice_7bd85ebf-761b-4969-8544-4ec60f06d124",
  "prompted": {
    "base_voice": "Puck"
  },
  "usage": {
    "total_tokens": 578,
    "total_input_tokens": 297,
    "input_tokens_by_modality": [
      {"modality": "text", "tokens": 38},
      {"modality": "audio", "tokens": 259}
    ],
    "total_output_tokens": 281,
    "output_tokens_by_modality": [
      {"modality": "audio", "tokens": 281}
    ]
  },
  "sample_audio": {
    "mime_type": "audio/wav",
    "data": "UklGRpTwAwBXQVZF..."
  }
}
```

根據預設，`sample_audio.mime_type` 為 `audio/wav`，而 `sample_audio.data` 包含 base64 編碼的完整 WAV 檔案。如果 `mime_type` 為 `audio/l16`，解碼後的資料是無標頭的 16 位元 PCM 音訊（24 kHz、單聲道），大多數播放器在開啟之前需要先加上 WAV 標頭。

<br />

## 使用混音語音產生語音

請在 `speechConfig.voiceConfig.voice` 中傳入語音 ID，方式與傳入[設計語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt#synthesize)相同：

### Python

#### 安裝

```
pip install --upgrade google-genai
```

如要深入瞭解，請參閱 [SDK 參考文件](https://googleapis.github.io/python-genai/)。

設定環境變數，以便將 Google Gen AI SDK 與 Vertex AI 搭配使用：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

```python
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

response = client.models.generate_content(
    model="gemini-3.8-flash-tts",
    contents=[{
        "role": "user",
        "parts": [{
            "text": "Chapter One. The fog rolled quietly across the harbor at dawn.",
            "speech_metadata": {"style": "calm and reflective"},
        }],
    }],
    config={
        "response_modalities": ["AUDIO"],
        "speech_config": {"voice_config": {"voice": "VOICE_ID"}},
    },
)

# The SDK has already decoded the base64 audio, so inline_data.data is a
# complete WAV file by default.
with open("remixed_voice.wav", "wb") as f:
    f.write(response.candidates[0].content.parts[0].inline_data.data)
```

### REST

在使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var class="edit" scope="VOICE_ID" translate="no">VOICE_ID</var>：Voices API `create` 方法傳回的語音 ID。

HTTP 方法與網址：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.8-flash-tts:generateContent
```

請求 JSON 主體：

```
{
  "contents": [{
    "role": "user",
    "parts": [{
      "text": "Chapter One. The fog rolled quietly across the harbor at dawn.",
      "speechMetadata": {"style": "calm and reflective"}
    }]
  }],
  "generationConfig": {
    "responseModalities": ["AUDIO"],
    "speechConfig": {
      "voiceConfig": {"voice": "VOICE_ID"}
    }
  }
}
```

若要傳送您的請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已使用自己的使用者帳戶登入 `gcloud` CLI，方式是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或是使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（Cloud Shell 會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，查看目前使用中的帳戶。

將請求主體儲存至名為 `request.json` 的檔案，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.8-flash-tts:generateContent"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已使用自己的使用者帳戶登入 `gcloud` CLI，方式是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，查看目前使用中的帳戶。

將請求主體儲存至名為 `request.json` 的檔案，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.8-flash-tts:generateContent" | Select-Object -Expand Content
```

回應會在 `candidates[0].content.parts[0].inlineData.data` 中以 base64 編碼的完整 WAV 檔案形式包含音訊。`data` 欄位已截斷。

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "inlineData": {
              "mimeType": "audio/wav",
              "data": "UklGRhRlBABXQVZF..."
            }
          }
        ]
      },
      "finishReason": "STOP"
    }
  ]
}
```

<br />

在 Python 範例中，請將 <var translate="no">PROJECT_ID</var> 替換為您的 Google Cloud 專案 ID，並將 <var translate="no">VOICE_ID</var> 替換為 `create` 方法傳回的語音 ID。

## 逐步微調語音

每個混音語音都是已儲存的 `voice_...` 語音，因此您可以將其作為另一次混音的基礎語音。這個逐步進行的工作流程可讓您一次變更一或兩個特徵，並在進行下一次變更之前先聆聽每次的結果。您也可以從設計語音開始。

下列範例會混音現有的設計語音或混音語音：

### Python

#### 安裝

```
pip install --upgrade google-genai
```

如要深入瞭解，請參閱 [SDK 參考文件](https://googleapis.github.io/python-genai/)。

設定環境變數，以便將 Google Gen AI SDK 與 Vertex AI 搭配使用：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

```python
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

voice = client.voices.create(
    store=True,
    voice={
        "type": "VOICE_TYPE_PROMPTED",
        "prompted": {
            "base_voice": "BASE_VOICE_ID",
            "input": (
                "Keep the same speaker identity and accent, but make the"
                " delivery calmer, softer, and slightly lower in pitch."
            ),
        },
    },
    timeout=60,
)

print(f"Created voice ID: {voice.id}")
print(f"Remixed from: {voice.prompted.base_voice}")
```

### REST

在使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var class="edit" scope="BASE_VOICE_ID" translate="no">BASE_VOICE_ID</var>：您專案中設計語音或混音語音的 `voice_...` ID。

HTTP 方法與網址：

```
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/voices
```

請求 JSON 主體：

```
{
  "store": true,
  "voice": {
    "type": "VOICE_TYPE_PROMPTED",
    "prompted": {
      "baseVoice": "BASE_VOICE_ID",
      "input": "Keep the same speaker identity and accent, but make the delivery calmer, softer, and slightly lower in pitch."
    }
  }
}
```

若要傳送您的請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已使用自己的使用者帳戶登入 `gcloud` CLI，方式是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或是使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（Cloud Shell 會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，查看目前使用中的帳戶。

將請求主體儲存至名為 `request.json` 的檔案，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/voices"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已使用自己的使用者帳戶登入 `gcloud` CLI，方式是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，查看目前使用中的帳戶。

將請求主體儲存至名為 `request.json` 的檔案，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/voices" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應。`sample_audio.data` 欄位已截斷。

```
{
  "id": "voice_f70c942e-7d78-427d-8466-cae3cb9b0371",
  "prompted": {
    "base_voice": "voice_7bd85ebf-761b-4969-8544-4ec60f06d124"
  },
  "sample_audio": {
    "mime_type": "audio/wav",
    "data": "UklGRhT4AgBXQVZF..."
  }
}
```

<br />

在 Python 範例中，請將 <var translate="no">BASE_VOICE_ID</var> 替換為您專案中設計語音或混音語音的 `voice_...` ID。

## 管理混音語音

混音語音會以 `VOICE_TYPE_PROMPTED` 類型儲存在您的專案中，與設計語音的類型相同。若要列出、取得或刪除混音語音，請使用與設計語音相同的方法。詳情請參閱[管理已儲存的語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt#manage)。

混音語音與其基礎語音各自獨立：

- 混音絕不會變更基礎語音。
- 刪除基礎語音不會影響從該語音混音而來的語音。

### 限制

- 已儲存的語音會在最後一次使用後一年到期。使用語音產生語音，或將其作為混音的 `base_voice` 使用，都會重新開始計算這段期間。請刪除不再需要的語音。
- 混音請求會計入與語音設計和語音複製相同的每專案每分鐘語音建立配額。如果超出配額，`create` 方法會傳回 `RESOURCE_EXHAUSTED` 錯誤。請稍候再重試。如需詳細資訊，請參閱[配額與系統限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt)。

## 計價

混音語音會依 Gemini 3.8 Flash TTS 費率，針對下列 token 收費：

- **文字輸入 token**：`voice.prompted.input` 中描述內容的 token。
- **音訊輸入 token**：基礎語音音訊的 token。
- **音訊輸出 token**：Voices API 產生的語音範例的 token。

`create` 回應中的 `usage` 欄位會回報各項數量。例如，[建立範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-remixing.md.txt#create)中的混音約使用 40 個文字輸入 token、約 260 個音訊輸入 token，以及約 280 個音訊輸出 token。

`get`、`list` 與 `delete` 方法不收費。使用混音語音產生的語音，會依您呼叫的模型費率收費。

如需 token 費率，請參閱 [Gemini Enterprise 計價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。

## 提示詞最佳做法

- **只描述變更內容**：模型會保留基礎語音的聲音，因此請只描述要變更的特徵，例如年齡、音色、音調、節奏或能量。請勿重複語音的完整描述。
- **明確說明新的語言或口音**：除非 `voice.prompted.input` 要求不同的語言或口音，否則混音會保留基礎語音的語言與地區口音。
- **每次只變更一或兩個特徵**：在多次混音中逐步微調語音時，請在每次請求中只變更少數特徵，並在進行下一次變更之前先聆聽 `sample_audio`。
- **使用混音處理固定特徵，並使用 `speech_metadata.style` 處理每次對話**：使用語音混音變更語音的基準，例如年齡、口音、音調或角色。使用簡短的 `speech_metadata.style` 值（例如 `"whispered urgently"` 或 `"excited"`），指示個別對話的語氣。

下表列出混音請求的範例：

| 目標 | `base_voice` | `prompted.input` |
|---|---|---|
| 變更年齡與音色 | `Puck` | `Make the voice sound 20 years older with a deeper, slightly gravelly baritone timbre while keeping the friendly warmth.` |
| 變更地區口音 | `Kore` | `Change the accent to Australian English while preserving the clear, confident studio delivery.` |
| 適用於特定領域 | 設計語音 (`voice_...`) | `Adapt this voice for late-night meditation narration: lower the vocal projection, slow the pacing, and soften the tone.` |
| 提高能量 | 混音語音 (`voice_...`) | `Increase vocal energy and projection so the speaker sounds like an upbeat live event announcer.` |

## 後續步驟

- 使用[語音設計](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt)，透過文字描述建立自訂語音。
- 使用[語音複製](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-replication.md.txt)複製現有說話者的語音。
- 在[使用 Gemini TTS 產生語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt)中，瞭解對話層級的樣式設定、行內標籤與多說話者對話。
