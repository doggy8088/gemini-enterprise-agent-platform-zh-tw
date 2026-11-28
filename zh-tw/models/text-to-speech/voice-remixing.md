---
title: "使用語音混音建立自訂語音"
original_title: "Create a custom voice with voice remixing"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-remixing"
lastmod: "2026-11-20T00:25:24+00:00"
---

/\* Styles inlined from /gemini-enterprise-agent-platform/css/site\_style.css \*/
cloudx-tabs-nav .devsite-overflow-cover {
background-color: transparent;
}
.overview-row .devsite-landing-row-item-list-item-icon {
font-family: 'Google Symbols';
}
.overview-row h4 {
font-weight: 500;
}
.overview-row li:not(:last-child) {
border-bottom: 1px solid #dde3ea;
margin-bottom: 2rem;
padding-bottom: 1rem;
}
.overview-row .devsite-landing-row-item-list-item-description {
display: grid;
grid-gap: 1rem;
grid-template-columns: 35% 65%;
}
@media only screen and (max-width: 600px) {
.overview-row picture {
display: none;
}
}
.get-started-card h3 {
font-size: 1.2rem;
}
.devsite-landing-row-item-icon-container[background='light-blue'] {
--devsite-background-color: var(--devsite-ref-palette--blue100);
--devsite-foreground-color: var(--devsite-ref-palette--blue600);
}
.color-scheme--dark .devsite-landing-row-item-icon-container[background='light-blue'] {
--devsite-background-color: var(--devsite-ref-palette--grey900);
--devsite-foreground-color: #fff;
}
cloudx-tabs-nav .devsite-scroll-button.devsite-visible {
background: inherit;
}
/\* For migrate-to-v2.md \*/
.vertex-ai-list span:not(:first-child) {
text-transform: lowercase; /\* This is needed to make sure the list shows up in sentence case so that we don't have to do that in the YAML file \*/
}
.vertex-ai-latency::before {
color: var(--devsite-ref-palette--grey800);
font-family: 'Google Symbols';
font-size: 1.4rem;
}
.vertex-ai-latency-100::before {
content: 'rocketrocketrocketrocket';
}
.vertex-ai-latency-75::before {
content: 'rocketrocketrocket';
}
.vertex-ai-latency-50::before {
content: 'rocketrocket';
}
.vertex-ai-latency-25::before {
content: 'rocket';
}
/\* Styles inlined from /gemini-enterprise-agent-platform/css/overview.css \*/
:root {
--vertex-ai-border-color: #c4c7c5;
--vertex-ai-card-width: 17rem;
--vertex-ai-elevation-1dp: 0 1px 1px 0 rgba(0, 0, 0, 0.14),
0 2px 1px -1px rgba(0, 0, 0, 0.12),
0 1px 3px 0 rgba(0, 0, 0, 0.2);
--vertex-ai-elevation-3dp: 0 3px 4px 0 rgba(0, 0, 0, 0.14),
0 3px 3px -2px rgba(0, 0, 0, 0.12),
0 1px 8px 0 rgba(0, 0, 0, 0.2);
--vertex-ai-model-font: 'Google Sans Text', Roboto, sans-serif;
--vertex-ai-blue: #076eff;
--vertex-ai-purple: #ac87eb;
--vertex-ai-secondary-text: #001d35;
--anthropic-orange: #d97757;
--mistral-yellow: #f8d200;
--mistral-yellow-orange: #f8ab00;
--mistral-orange: #f87e07;
--mistral-orange-red: #f34d0e;
--mistral-red: #db0700;
--xai-black: #000;
}
/\* Cards \*/
@media only screen and (min-width: 1000px) and (max-width: 1375px) {
.vertex-ai-recommended {
display: grid;
grid-template-columns: repeat(2, 1fr); /\* Two equal-width columns \*/
grid-column-gap: 0rem; /\* Keep the gap between columns \*/
}
}
@media only screen and (min-width: 1375px) {
.vertex-ai-recommended {
display: grid;
grid-template-columns: repeat(3, 1fr); /\* Three equal-width columns \*/
grid-column-gap: 0rem; /\* Keep the gap between columns \*/
}
}
.vertex-ai-recommended {
width: 100%; /\* Take full width of parent \*/
margin: 0 auto;
}
.vertex-ai-card {
background: var(--devsite-background-1);
border: 1px solid var(--vertex-ai-border-color);
border-radius: .5rem;
box-shadow: var(--vertex-ai-elevation-1dp);
height: 23rem;
margin: 1rem .5rem;
padding: 1rem;
transition: box-shadow 0.3s ease-in-out;
width: var(--vertex-ai-card-width);
}
.vertex-ai-card:hover {
box-shadow: var(--vertex-ai-elevation-3dp);
}
.vertex-ai-card a:empty {
display: block;
position: relative;
height: 23rem;
width: var(--vertex-ai-card-width);
top: -22.8rem;
left: -1rem;
}
.vertex-ai-card a:empty:focus {
border: 2px solid var(--vertex-ai-blue);
border-radius: 9px;
}
.vertex-ai-card-title {
font-family: "Google Sans", Roboto, sans-serif;
font-size: 1.3rem !important;
font-weight: 500 !important;
height: 1.5rem;
margin-bottom: 2.5rem;
line-height: 1.3rem !important;
}
.vertex-ai-card-description {
font-size: .9rem;
height: 7.5rem;
overflow: hidden;
text-overflow: ellipsis;
white-space: normal;
}
.vertex-ai-card-bulletpoints {
color: #757575;
font-size: .8rem;
height: 8.2rem;
margin-left: 1rem;
padding: 0;
}
.vertex-ai-card-description,
.vertex-ai-card-bulletpoints {
font-family: var(--vertex-ai-model-font);
}
.vertex-ai-card-bulletpoints li {
line-height: 1rem;
margin: .3rem 0;
}
.model-icon.google-symbols {
background: -webkit-linear-gradient(45deg, var(--vertex-ai-blue), var(--vertex-ai-purple));
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;
user-select: none;
vertical-align: bottom;
}
.model-icon.retired {
background: #5f6368;
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;
}
.model-icon.anthropic {
background: var(--anthropic-orange);
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;
}
.model-icon.mistral {
background: -webkit-linear-gradient(270deg,
var(--mistral-yellow),
var(--mistral-yellow-orange),
var(--mistral-orange),
var(--mistral-orange-red),
var(--mistral-red));
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;
}
.model-icon.xai {
background: var(--xai-black);
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;
}
/\* Model list \*/
.model-list {
display: grid;
grid-template-columns: repeat(auto-fill, minmax(20rem, 1fr));
grid-gap: 1rem .5rem;
}
.model-list section {
display: grid;
grid-gap: 0 .5rem;
grid-template-areas: "model-icon model-name"
"model-description model-description";
grid-template-columns: 1.5rem;
grid-template-rows: 0fr;
}
.model-list .model-icon {
max-height: 1.5rem;
max-width: 1.5rem;
grid-area: model-icon;
}
.model-list .model-name {
grid-area: model-name;
}
.model-list .model-description {
color: #474747;
font-size: .85rem;
grid-area: model-description;
margin-left: 2rem;
}

* [Home](https://docs.cloud.google.com/)
* [Documentation](https://docs.cloud.google.com/docs)
* [AI and ML](https://docs.cloud.google.com/docs/ai-ml)
* [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
* [Models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models)

Send feedback

# 使用語音混音建立自訂語音 Stay organized with collections Save and categorize content based on your preferences.



**Preview**

This product or feature is a Generative AI Preview offering, subject to the
"Pre-GA Offerings Terms" of the
[Google Cloud Service Specific Terms](https://cloud.google.com/terms/service-terms). For this Generative AI Preview
offering, Customers may elect to use it for production or commercial
purposes, or disclose Generated Output to third-parties, and may process
personal data as outlined in the
[Cloud Data Processing Addendum](https://cloud.google.com/terms/data-processing-addendum), subject to the obligations and
restrictions described in the agreement under which you access Google
Cloud.



如需進一步瞭解，
請在下列任一環境中執行「Gemini 3.8 Flash TTS」筆記本：

[![](/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/audio/speech/getting-started/gemini_3_8_flash_tts.ipynb)
|
[![](/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Faudio%2Fspeech%2Fgetting-started%2Fgemini_3_8_flash_tts.ipynb)
|
[![](/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Faudio%2Fspeech%2Fgetting-started%2Fgemini_3_8_flash_tts.ipynb)
|
[![](/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/audio/speech/getting-started/gemini_3_8_flash_tts.ipynb)

你可以使用*語音混音*功能，透過編輯現有語音來建立新的自訂語音。你不需要
從頭描述一個語音，只要選擇一個*基礎語音*，再描述要做的變更，例如不同的
年齡、音高、活力、音色或口音。Voices API 會將結果以新語音的形式儲存在
你的專案中，並傳回可重複使用的 `voice_...` ID，供你在語音生成請求中傳入。

你可以混音下列語音：

* [預建語音](/gemini-enterprise-agent-platform/models/text-to-speech/overview#prebuilt-voices)，
  例如 `Puck` 或 `Kore`。
* [Extended Voice Library](/gemini-enterprise-agent-platform/models/text-to-speech/overview#voice-library)
  中的語音。
* [設計語音](/gemini-enterprise-agent-platform/models/text-to-speech/voice-design)，或先前已混音並儲存在你專案中的語音。

混音後的語音可搭配以下兩種模型使用：
[Gemini 3.8 Flash TTS](/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts)
(`gemini-3.8-flash-tts`) and
[Gemini 3.8 Flash-Lite TTS](/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts)
(`gemini-3.8-flash-lite-tts`).

## 語音混音的運作方式

語音混音使用與
[語音設計](/gemini-enterprise-agent-platform/models/text-to-speech/voice-design) 相同的 Voices API `create` 方法，
並額外加上 `voice.prompted.base_voice` 欄位：

1. **選擇基礎語音並描述變更**：呼叫 Voices API 的 `create` 方法，將
   `voice.type` 設為 `VOICE_TYPE_PROMPTED`、`store` 設為 `true`、
   `voice.prompted.base_voice` 設為現有語音的名稱或 ID，並將
   `voice.prompted.input` 設為變更內容的描述。
2. **取得新的語音 ID 和範例**：Voices API 會將你的變更套用到基礎語音，
   把結果以新語音的形式儲存在你的專案中，並在 `id` 欄位傳回其 ID
   （例如 `voice_abc123...`），在 `sample_audio` 欄位傳回語音範例。
   基礎語音本身不會改變。
3. **生成語音或再次混音**：呼叫 `generateContent` 或
   `streamGenerateContent` 時，在 `speechConfig.voiceConfig.voice` 中傳入
   新的語音 ID。如要進一步調整語音，可將新的語音 ID 作為另一個 `create`
   請求的 `base_voice` 傳入。

## 事前準備

- 登入你的 Google Cloud 帳戶。如果你是 Google Cloud 新使用者，請
  [建立帳戶](https://console.cloud.google.com/freetrial) 來評估我們的產品在實際情境中的表現。新客戶還可獲得
  $300 美元的免費抵免額，可用來執行、測試及部署工作負載。
- [安裝](/sdk/docs/install) Google Cloud CLI。
- 如果你使用外部識別資訊提供者（IdP），必須先
  [以聯合身分登入 gcloud CLI](/iam/docs/workforce-log-in-gcloud)。
- 如要 [初始化](/sdk/docs/initializing) gcloud CLI，請執行下列指令：

  ```
  gcloud init
  ```
- [建立或選取 Google Cloud 專案](https://cloud.google.com/resource-manager/docs/creating-managing-projects)。

  **選取或建立專案所需的角色**

  * **選取專案**：選取專案不需要特定的 IAM 角色，你可以選取任何已授予
    你角色的專案。
  * **建立專案**：如要建立專案，你需要 Project Creator 角色
    （`roles/resourcemanager.projectCreator`），其中包含
    `resourcemanager.projects.create` 權限。[瞭解如何授予角色](/iam/docs/granting-changing-revoking-access)。
  **注意**：如果你不打算保留在本程序中建立的資源，請新建專案，不要選取
  現有專案。完成這些步驟後，你可以刪除該專案，一併移除與專案相關的所有
  資源。
  * 建立 Google Cloud 專案：

    ```
    gcloud projects create PROJECT_ID
    ```

    將 `PROJECT_ID` 換成你要建立的 Google Cloud 專案名稱。
  * 選取你建立的 Google Cloud 專案：

    ```
    gcloud config set project PROJECT_ID
    ```

    將 `PROJECT_ID` 換成你的 Google Cloud 專案名稱。
- 如果你在本指南中使用現有專案，請
  [確認你具備完成本指南所需的權限](#required-roles)。如果你建立的是新專案，
  你已具備所需的權限。
- [確認你的 Google Cloud 專案已啟用計費功能](/billing/docs/how-to/verify-billing-enabled#confirm_billing_is_enabled_on_a_project)。
- 啟用 Agent Platform API（若尚未啟用）：

  **啟用 API 所需的角色**

  如要啟用 API，你需要 `serviceusage.services.enable` 權限。如果你是專案的
  建立者，你很可能已透過 Owner 角色（`roles/owner`）擁有這項權限；否則，
  你可以透過 Service Usage Admin 角色
  （`roles/serviceusage.serviceUsageAdmin`）取得這項權限。
  [瞭解如何授予角色](/iam/docs/granting-changing-revoking-access)。

  ```
  gcloud services enable aiplatform.googleapis.com
  ```
.henhouse-text {
font-size:85%;
padding:2px 4px;
line-height:1;
}
- 如果你使用本機殼層，請為你的使用者帳戶建立本機驗證憑證：

  ```
  gcloud auth application-default login
  ```

  如果你使用 Cloud Shell，就不需要執行這個步驟。

  如果傳回驗證錯誤，且你使用外部識別資訊提供者（IdP），請確認你已
  [以聯合身分登入 gcloud CLI](/iam/docs/workforce-log-in-gcloud)。

- [安裝](/sdk/docs/install) Google Cloud CLI。
- 如果你使用外部識別資訊提供者（IdP），必須先
  [以聯合身分登入 gcloud CLI](/iam/docs/workforce-log-in-gcloud)。
- 如要 [初始化](/sdk/docs/initializing) gcloud CLI，請執行下列指令：

  ```
  gcloud init
  ```
- [建立或選取 Google Cloud 專案](https://cloud.google.com/resource-manager/docs/creating-managing-projects)。

  **選取或建立專案所需的角色**

  * **選取專案**：選取專案不需要特定的 IAM 角色，你可以選取任何已授予
    你角色的專案。
  * **建立專案**：如要建立專案，你需要 Project Creator 角色
    （`roles/resourcemanager.projectCreator`），其中包含
    `resourcemanager.projects.create` 權限。[瞭解如何授予角色](/iam/docs/granting-changing-revoking-access)。
  **注意**：如果你不打算保留在本程序中建立的資源，請新建專案，不要選取
  現有專案。完成這些步驟後，你可以刪除該專案，一併移除與專案相關的所有
  資源。
  * 建立 Google Cloud 專案：

    ```
    gcloud projects create PROJECT_ID
    ```

    將 `PROJECT_ID` 換成你要建立的 Google Cloud 專案名稱。
  * 選取你建立的 Google Cloud 專案：

    ```
    gcloud config set project PROJECT_ID
    ```

    將 `PROJECT_ID` 換成你的 Google Cloud 專案名稱。
- 如果你在本指南中使用現有專案，請
  [確認你具備完成本指南所需的權限](#required-roles)。如果你建立的是新專案，
  你已具備所需的權限。
- [確認你的 Google Cloud 專案已啟用計費功能](/billing/docs/how-to/verify-billing-enabled#confirm_billing_is_enabled_on_a_project)。
- 啟用 Agent Platform API（若尚未啟用）：

  **啟用 API 所需的角色**

  如要啟用 API，你需要 `serviceusage.services.enable` 權限。如果你是專案的
  建立者，你很可能已透過 Owner 角色（`roles/owner`）擁有這項權限；否則，
  你可以透過 Service Usage Admin 角色
  （`roles/serviceusage.serviceUsageAdmin`）取得這項權限。
  [瞭解如何授予角色](/iam/docs/granting-changing-revoking-access)。

  ```
  gcloud services enable aiplatform.googleapis.com
  ```
.henhouse-text {
font-size:85%;
padding:2px 4px;
line-height:1;
}
- 如果你使用本機殼層，請為你的使用者帳戶建立本機驗證憑證：

  ```
  gcloud auth application-default login
  ```

  如果你使用 Cloud Shell，就不需要執行這個步驟。

  如果傳回驗證錯誤，且你使用外部識別資訊提供者（IdP），請確認你已
  [以聯合身分登入 gcloud CLI](/iam/docs/workforce-log-in-gcloud)。

如要使用 Python 範例，請安裝 2.33.0 以上版本的
[Google Gen AI SDK](/gemini-enterprise-agent-platform/models/start/libraries)：

```
pip install --upgrade "google-genai>=2.33.0"
```

Voices API 可透過 `v1beta1` API 版本在 `global` 位置使用。

### 所需角色

如要取得混音語音並以其生成語音所需的權限，請管理員在你的
Google Cloud 專案上授予你下列 IAM 角色：

* 建立、列出、取得及刪除語音，並生成語音：
  [Agent Platform User](/iam/docs/roles-permissions/aiplatform#aiplatform.user)（`roles/aiplatform.user`）

如需瞭解授予角色的詳細資訊，請參閱 [管理專案、資料夾和機構的存取權](/iam/docs/granting-changing-revoking-access)。

你也可能可以透過 [自訂角色](/iam/docs/creating-custom-roles) 或其他
[預先定義的角色](/iam/docs/roles-overview#predefined) 取得所需權限。

## 建立混音語音

在請求中設定下列欄位：

* `store`：必須為 `true`。混音語音一律儲存在你的專案中。同時設定
  `base_voice` 與 `store: false` 的請求會失敗，並傳回 `INVALID_ARGUMENT`
  錯誤。
* `voice.type`：`VOICE_TYPE_PROMPTED`。
* `voice.prompted.base_voice`：要混音的語音。預建語音請使用語音名稱
  （例如 `Puck`），Extended Voice Library 語音請使用語音 ID，設計語音或
  混音語音請使用 `voice_...` ID。如果該語音不存在，請求會失敗，並傳回
  `NOT_FOUND` 錯誤。
* `voice.prompted.input`：以自然語言描述要對基礎語音做的變更。
* `voice.display_name`、`voice.gender`、`voice.language_code`：新語音的選用中繼資料。

不要設定 `voice.model`。同時設定模型與 `store: true` 的請求會失敗，
並傳回 `INVALID_ARGUMENT` 錯誤。

混音語音可能需要幾秒鐘。Python 範例將請求逾時設為 60 秒。

回應包含下列欄位：

* `id`：新語音的 ID。
* `prompted.base_voice`：你混音的基礎語音。
* `sample_audio`：新語音的範例。`data` 欄位存放以 base64 編碼的音訊，
  `mime_type` 欄位則標示其編碼格式。範例預設為帶 RIFF 標頭的完整 WAV
  檔案（`audio/wav`）：16 位元 PCM、24 kHz、單聲道。某些語音可能會改為
  傳回無標頭的 16 位元 PCM（`audio/l16; rate=24000; channels=1`），
  因此儲存音訊前請先檢查 `mime_type`。
* `usage`：該請求使用的 token 數量。詳情請參閱 [定價](#pricing)。

下列範例混音預建語音 `Puck`：

### Python

#### 安裝

```
pip install --upgrade google-genai
```

詳情請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/)。

設定環境變數，以便將 Google Gen AI SDK 搭配 Vertex AI 使用：

```
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

```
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

使用任何請求資料之前，請先完成下列替換：

* PROJECT\_ID：你的 Google Cloud 專案 ID。

HTTP 方法和 URL：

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

如要傳送請求，請選擇下列其中一種方式：

#### curl

**注意：**
下列指令假設你已執行
[`gcloud init`](/sdk/gcloud/reference/init)
或
[`gcloud auth login`](/sdk/gcloud/reference/auth/login)
，以你的使用者帳戶登入 `gcloud` CLI，
或使用會自動為你登入 `gcloud` CLI 的 [Cloud Shell](/shell/docs)。
你可以執行
[`gcloud auth list`](/sdk/gcloud/reference/auth/list) 來查看目前使用中的帳戶。

將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \  
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \  
     -H "Content-Type: application/json; charset=utf-8" \  
     -d @request.json \  
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/voices"
```

#### PowerShell

**注意：**
下列指令假設你已執行
[`gcloud init`](/sdk/gcloud/reference/init)
或
[`gcloud auth login`](/sdk/gcloud/reference/auth/login)
，以你的使用者帳戶登入 `gcloud` CLI。
你可以執行
[`gcloud auth list`](/sdk/gcloud/reference/auth/list) 來查看目前使用中的帳戶。

將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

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

你應該會收到與下列內容相似的 JSON 回應。`sample_audio.data` 欄位經過截斷。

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

`sample_audio.mime_type` 預設為 `audio/wav`，`sample_audio.data` 存放的
是以 base64 編碼的完整 WAV 檔案。如果 `mime_type` 為 `audio/l16`，
解碼後的資料就是無標頭的 16 位元 PCM 音訊（24 kHz、單聲道），需要加上
WAV 標頭，大多數播放器才能開啟。

## 使用混音語音生成語音

在 `speechConfig.voiceConfig.voice` 中傳入語音 ID，方式與傳入
[設計語音](/gemini-enterprise-agent-platform/models/text-to-speech/voice-design#synthesize) 相同：

### Python

#### 安裝

```
pip install --upgrade google-genai
```

詳情請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/)。

設定環境變數，以便將 Google Gen AI SDK 搭配 Vertex AI 使用：

```
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

```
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

使用任何請求資料之前，請先完成下列替換：

* PROJECT\_ID：你的 Google Cloud 專案 ID。
* VOICE\_ID：Voices API 的 `create` 方法傳回的語音 ID。

HTTP 方法和 URL：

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

如要傳送請求，請選擇下列其中一種方式：

#### curl

**注意：**
下列指令假設你已執行
[`gcloud init`](/sdk/gcloud/reference/init)
或
[`gcloud auth login`](/sdk/gcloud/reference/auth/login)
，以你的使用者帳戶登入 `gcloud` CLI，
或使用會自動為你登入 `gcloud` CLI 的 [Cloud Shell](/shell/docs)。
你可以執行
[`gcloud auth list`](/sdk/gcloud/reference/auth/list) 來查看目前使用中的帳戶。

將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \  
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \  
     -H "Content-Type: application/json; charset=utf-8" \  
     -d @request.json \  
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.8-flash-tts:generateContent"
```

#### PowerShell

**注意：**
下列指令假設你已執行
[`gcloud init`](/sdk/gcloud/reference/init)
或
[`gcloud auth login`](/sdk/gcloud/reference/auth/login)
，以你的使用者帳戶登入 `gcloud` CLI。
你可以執行
[`gcloud auth list`](/sdk/gcloud/reference/auth/list) 來查看目前使用中的帳戶。

將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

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

回應會在 `candidates[0].content.parts[0].inlineData.data` 中包含以 base64 編碼的完整 WAV 檔案音訊。`data` 欄位經過截斷。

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

在 Python 範例中，將 PROJECT\_ID 換成你的 Google Cloud 專案 ID，
並將 VOICE\_ID 換成 `create` 方法傳回的語音 ID。

## 逐步調整語音

每個混音語音都是一個已儲存的 `voice_...` 語音，因此可以作為另一次混音的
基礎語音。這個逐步調整的工作流程，讓你一次變更一到兩個特徵，並在做下一個
變更前先試聽每個結果。你也可以從設計語音開始。

下列範例混音現有的設計語音或混音語音：

### Python

#### 安裝

```
pip install --upgrade google-genai
```

詳情請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/)。

設定環境變數，以便將 Google Gen AI SDK 搭配 Vertex AI 使用：

```
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

```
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

使用任何請求資料之前，請先完成下列替換：

* PROJECT\_ID：你的 Google Cloud 專案 ID。
* BASE\_VOICE\_ID：你專案中某個設計語音或混音語音的 `voice_...` ID。

HTTP 方法和 URL：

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

如要傳送請求，請選擇下列其中一種方式：

#### curl

**注意：**
下列指令假設你已執行
[`gcloud init`](/sdk/gcloud/reference/init)
或
[`gcloud auth login`](/sdk/gcloud/reference/auth/login)
，以你的使用者帳戶登入 `gcloud` CLI，
或使用會自動為你登入 `gcloud` CLI 的 [Cloud Shell](/shell/docs)。
你可以執行
[`gcloud auth list`](/sdk/gcloud/reference/auth/list) 來查看目前使用中的帳戶。

將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \  
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \  
     -H "Content-Type: application/json; charset=utf-8" \  
     -d @request.json \  
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/voices"
```

#### PowerShell

**注意：**
下列指令假設你已執行
[`gcloud init`](/sdk/gcloud/reference/init)
或
[`gcloud auth login`](/sdk/gcloud/reference/auth/login)
，以你的使用者帳戶登入 `gcloud` CLI。
你可以執行
[`gcloud auth list`](/sdk/gcloud/reference/auth/list) 來查看目前使用中的帳戶。

將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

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

你應該會收到與下列內容相似的 JSON 回應。`sample_audio.data` 欄位經過截斷。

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

在 Python 範例中，將 BASE\_VOICE\_ID 換成你專案中某個設計語音或
混音語音的 `voice_...` ID。

## 管理混音語音

混音語音會以 `VOICE_TYPE_PROMPTED` 類型儲存在你的專案中，與設計語音的
類型相同。如要列出、取得或刪除混音語音，方法與設計語音相同。詳情請參閱
[管理已儲存的語音](/gemini-enterprise-agent-platform/models/text-to-speech/voice-design#manage)。

混音語音與其基礎語音彼此獨立：

* 混音永遠不會改變基礎語音。
* 刪除基礎語音不會影響由它混音而成的語音。

### 限制

* 已儲存的語音會在最後一次使用的一年後到期。使用語音生成語音，或將它
  作為混音的 `base_voice`，都會重新起算這段期間。請刪除不再需要的語音。
* 混音請求與語音設計、語音複製共用同一個每專案每分鐘的語音建立配額。
  超過配額時，`create` 方法會傳回 `RESOURCE_EXHAUSTED` 錯誤，請稍候再
  重試。詳情請參閱 [配額與系統限制](/gemini-enterprise-agent-platform/models/quotas)。

## 定價

混音語音會依 Gemini 3.8 Flash TTS 的費率，就下列 token 計費：

* **文字輸入 token**：`voice.prompted.input` 中的描述。
* **音訊輸入 token**：基礎語音的音訊。
* **音訊輸出 token**：Voices API 生成的語音範例。

`create` 回應中的 `usage` 欄位會列出每一項數量。例如，
[建立範例](#create) 中的混音約使用 40 個文字輸入 token、約 260 個音訊輸入
token，以及約 280 個音訊輸出 token。

`get`、`list` 和 `delete` 方法不計費。使用混音語音生成的語音，
會依你呼叫的模型費率計費。

token 費率請參閱
[Gemini Enterprise 定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。

## 提示詞最佳做法

* **只描述變更**：模型會保留基礎語音的聲音，因此只需描述要變更的特徵，
  例如年齡、音色、音高、節奏或活力，不要重複描述整個語音。
* **明確指出新的語言或口音**：除非 `voice.prompted.input` 要求不同，
  否則混音會保留基礎語音的語言和地區口音。
* **每一步只變更一到兩個特徵**：透過多次混音調整語音時，每個請求只變更
  少數特徵，並在做下一個變更前先試聽 `sample_audio`。
* **永久特徵用混音、每一輪用 `speech_metadata.style`**：使用語音混音變更
  語音的基本特徵，例如年齡、口音、音高或人設；使用簡短的
  `speech_metadata.style` 值（例如 `"whispered urgently"` 或 `"excited"`）
  來引導個別輪次的表現方式。

下表列出混音請求的範例：

| 目標 | `base_voice` | `prompted.input` |
| --- | --- | --- |
| 變更年齡與音色 | `Puck` | `Make the voice sound 20 years older with a deeper, slightly gravelly baritone timbre while keeping the friendly warmth.` |
| 變更地區口音 | `Kore` | `Change the accent to Australian English while preserving the clear, confident studio delivery.` |
| 配合特定領域調整 | 設計語音（`voice_...`） | `Adapt this voice for late-night meditation narration: lower the vocal projection, slow the pacing, and soften the tone.` |
| 提高活力 | 混音語音（`voice_...`） | `Increase vocal energy and projection so the speaker sounds like an upbeat live event announcer.` |

## 後續步驟

* 使用
  [語音設計](/gemini-enterprise-agent-platform/models/text-to-speech/voice-design) 從文字描述建立自訂語音。
* 使用
  [語音複製](/gemini-enterprise-agent-platform/models/text-to-speech/voice-replication) 複製現有說話者的聲音。
* 在
  [使用 Gemini TTS 生成語音](/gemini-enterprise-agent-platform/models/text-to-speech/overview) 中瞭解輪次層級的風格設定、行內標記和多說話者對話。




Send feedback
