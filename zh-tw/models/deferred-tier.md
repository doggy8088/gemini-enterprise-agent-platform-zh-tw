---
title: "使用 Deferred 層級"
original_title: "Use the Deferred tier"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier"
lastmod: "2026-11-24T18:08:14+00:00"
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

* [首頁](https://docs.cloud.google.com/)
* [文件](https://docs.cloud.google.com/docs)
* [AI and ML](https://docs.cloud.google.com/docs/ai-ml)
* [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
* [模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models)

提供意見回饋

# 使用 Deferred 層級 Stay organized with collections Save and categorize content based on your preferences.



使用 Deferred 層級，以[折扣費率](#pricing)在
Gemini Enterprise Agent Platform 上，為自訂 agent 執行非同步、多輪的 Gemini
模型呼叫。在 [Interactions API](/gemini-enterprise-agent-platform/models/capabilities/interactions) 上，
Agent Platform 會將每個延遲輪次排入佇列，在 24 小時目標內於背景執行，
並保留狀態 7 天。

Deferred 層級適合需要逐輪控制、可容忍延遲的 agent 工作負載，例如：

* **多步驟程式開發與安全 agent**：存放庫弱點掃描、
  自動化程式碼遷移與迴歸問題分類。
* **文件與研究管線**：技術設計審查、財務
  回測，以及搭配工具呼叫的多文件綜整。
* **離線 agent 評估**：大規模品質基準測試，串連
  `previous_interaction_id` 輪次，不受即時延遲限制。

若要比較所有運算模式，請參閱
[用量選項](/gemini-enterprise-agent-platform/models/deploy/consumption-options)。若要排程
Agent Development Kit (ADK) agent 或 Gemini Deep Research Agent 的受管理執行，請參閱
[自主 agent 排程](/gemini-enterprise-agent-platform/scale/efficiency/autonomous-scheduling)。

## 支援的模型與位置

Deferred 層級僅支援 `global` 端點
（`aiplatform.googleapis.com` 上的 `locations/global`）。將帶有
`service_tier="deferred"` 的請求傳送至區域端點，或傳送至 `us` 或 `eu`
多區域端點，會傳回 HTTP `400`（`"code": "invalid_request"`）。

下列主流 Gemini 模型在 `global` 端點上支援
Deferred 層級：

* [Gemini 4 Neon (`gemini-4-neon`)](/gemini-enterprise-agent-platform/models/gemini/4-neon)
* [Gemini 4 Hydrogen (`gemini-4-hydrogen`)](/gemini-enterprise-agent-platform/models/gemini/4-hydrogen)
* [Gemini 4 Carbon (`gemini-4-carbon`)](/gemini-enterprise-agent-platform/models/gemini/4-carbon)
* [Gemini 4 Argon (`gemini-4-argon`)](/gemini-enterprise-agent-platform/models/gemini/4-argon)
* [Gemini 3.8 Flash (`gemini-3.8-flash`)](/gemini-enterprise-agent-platform/models/gemini/3-8-flash)
* [Gemini 3.7 Flash (`gemini-3.7-flash`)](/gemini-enterprise-agent-platform/models/gemini/3-7-flash)
* [Gemini 3.6 Flash (`gemini-3.6-flash`)](/gemini-enterprise-agent-platform/models/gemini/3-6-flash)
* [Gemini 3.5 Flash-Lite (`gemini-3.5-flash-lite`)](/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite)
* [Gemini 3.5 Flash (`gemini-3.5-flash`)](/gemini-enterprise-agent-platform/models/gemini/3-5-flash)
* [Gemini 3.1 Flash-Lite (`gemini-3.1-flash-lite`)](/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite)
* [Gemini 3.1 Pro (`gemini-3.1-pro-preview`)](/gemini-enterprise-agent-platform/models/gemini/3-1-pro)

如果您的專案透過 Google Cloud 帳戶團隊取得允許清單存取權，
您也可以使用下列 Cyber 模型：

* [Gemini 4 Carbon for cyber (`gemini-4-carbon-cyber-permissive`)](/gemini-enterprise-agent-platform/models/gemini/4-carbon#cyber)
* [Gemini 4 Argon Cyber Permissive (`gemini-4-argon-cyber-permissive`)](/gemini-enterprise-agent-platform/models/gemini/4-argon#cyber)

## 事前準備

在已啟用計費的現有 Google Cloud 專案中，完成下列
必要設定步驟：

- [登入](https://accounts.google.com/Login)您的 Google 帳戶。

  如果您還沒有帳戶，請[註冊新帳戶](https://accounts.google.com/SignUp)。
- [安裝](/sdk/docs/install) Google Cloud CLI。
- 如果您使用外部身分提供者 (IdP)，必須先
  [使用聯合身分登入 gcloud CLI](/iam/docs/workforce-log-in-gcloud)。
- 若要[初始化](/sdk/docs/initializing) gcloud CLI，請執行下列指令：

  ```
  gcloud init
  ```
- [確認您具備完成本指南所需的權限](#required-roles)。
- 啟用 Agent Platform API（如果尚未啟用）：

  **啟用 API 所需的角色**

  若要啟用 API，您需要 `serviceusage.services.enable` 權限。如果
  專案是您建立的，您可能已透過
  Owner 角色（`roles/owner`）擁有此權限。否則，您可以透過
  Service Usage Admin 角色（`roles/serviceusage.serviceUsageAdmin`）取得此權限。
  [瞭解如何授予角色](/iam/docs/granting-changing-revoking-access)。

  ```
  gcloud services enable aiplatform.googleapis.com
  ```
.henhouse-text {
font-size:85%;
padding:2px 4px;
line-height:1;
}
- 如果您使用本機殼層，請為您的使用者
  帳戶建立本機驗證憑證：

  ```
  gcloud auth application-default login
  ```

  如果您使用 Cloud Shell，則不需要執行此步驟。

  如果傳回驗證錯誤，且您使用外部身分提供者
  (IdP)，請確認您已
  [使用聯合身分登入 gcloud CLI](/iam/docs/workforce-log-in-gcloud)。

- [安裝](/sdk/docs/install) Google Cloud CLI。
- 如果您使用外部身分提供者 (IdP)，必須先
  [使用聯合身分登入 gcloud CLI](/iam/docs/workforce-log-in-gcloud)。
- 若要[初始化](/sdk/docs/initializing) gcloud CLI，請執行下列指令：

  ```
  gcloud init
  ```
- [確認您具備完成本指南所需的權限](#required-roles)。
- 啟用 Agent Platform API（如果尚未啟用）：

  **啟用 API 所需的角色**

  若要啟用 API，您需要 `serviceusage.services.enable` 權限。如果
  專案是您建立的，您可能已透過
  Owner 角色（`roles/owner`）擁有此權限。否則，您可以透過
  Service Usage Admin 角色（`roles/serviceusage.serviceUsageAdmin`）取得此權限。
  [瞭解如何授予角色](/iam/docs/granting-changing-revoking-access)。

  ```
  gcloud services enable aiplatform.googleapis.com
  ```
.henhouse-text {
font-size:85%;
padding:2px 4px;
line-height:1;
}
- 如果您使用本機殼層，請為您的使用者
  帳戶建立本機驗證憑證：

  ```
  gcloud auth application-default login
  ```

  如果您使用 Cloud Shell，則不需要執行此步驟。

  如果傳回驗證錯誤，且您使用外部身分提供者
  (IdP)，請確認您已
  [使用聯合身分登入 gcloud CLI](/iam/docs/workforce-log-in-gcloud)。

### 所需角色

若要取得建立、監控及取消延遲模型呼叫所需的
權限，請管理員在您的 Google Cloud 專案上授予您
下列 IAM 角色：

* 建立、輪詢、取消及刪除延遲互動：
  [Agent Platform User](/iam/docs/roles-permissions/aiplatform#aiplatform.user)  (`roles/aiplatform.user`)
* 監控延遲互動（唯讀）：
  [Agent Platform Viewer](/iam/docs/roles-permissions/aiplatform#aiplatform.viewer)  (`roles/aiplatform.viewer`)
* 從 Cloud Storage 讀取多模態輸入檔案（選用）：
  [Storage Object Viewer](/iam/docs/roles-permissions/storage#storage.objectViewer)  (`roles/storage.objectViewer`)

如需授予角色的詳細資訊，請參閱 [管理專案、資料夾和組織的存取權](/iam/docs/granting-changing-revoking-access)。

您也可以透過[自訂
角色](/iam/docs/creating-custom-roles)或其他[預先定義的
角色](/iam/docs/roles-overview#predefined)取得所需權限。

### 安裝 Google Gen AI SDK

如果您使用用戶端程式庫，請在開發
環境中安裝或升級 Google Gen AI SDK
（`@google/genai >= 2.32.0` 或 `google-genai >= 2.34.0`）：

### Node.js

```
npm install @google/genai@latest
```

### Python

```
pip install --upgrade "google-genai>=2.34.0"
```

## 建立及管理延遲模型呼叫

請在您於
[事前準備](#before-you-begin)中設定的環境裡執行下列程序。REST 範例使用您的
gcloud CLI 憑證進行驗證，Google Gen AI SDK 範例則使用
應用程式預設憑證 (ADC)。如果呼叫傳回錯誤，請參閱
[疑難排解](#troubleshoot)。

### 建立延遲模型呼叫

呼叫 `interactions.create` 並設定
`service_tier="deferred"`、`background=true` 與 `store=true`，即可提交非同步輪次。請省略 `stream`
或將其設為 `false`。執行範例前，請將
`PROJECT_ID` 替換為您的 Google Cloud 專案 ID，例如
`my-agent-project`。

### REST

使用任何請求資料前，
請先進行下列替換：

* `PROJECT_ID`：您的 Google Cloud 專案 ID，例如 `my-agent-project`。

HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions
```

請求 JSON 主體：

```
{
  "model": "gemini-4-argon",
  "input": "In two sentences, explain how a circuit breaker differs from exponential backoff in a distributed microservice architecture.",
  "service_tier": "deferred",
  "background": true,
  "store": true
}
```

若要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

**注意：**
下列指令假設您已透過執行
[`gcloud init`](/sdk/gcloud/reference/init)
或
[`gcloud auth login`](/sdk/gcloud/reference/auth/login)
，以您的使用者帳戶登入 `gcloud` CLI
，或使用 [Cloud Shell](/shell/docs)
（會自動為您登入 `gcloud` CLI）
。
您可以執行
[`gcloud auth list`](/sdk/gcloud/reference/auth/list) 查看目前使用中的帳戶。

將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，在目前目錄中建立或覆寫
此檔案：

```
cat > request.json << 'EOF'
{
  "model": "gemini-4-argon",
  "input": "In two sentences, explain how a circuit breaker differs from exponential backoff in a distributed microservice architecture.",
  "service_tier": "deferred",
  "background": true,
  "store": true
}
EOF
```

然後執行下列指令，傳送您的 REST 請求：

```
curl -X POST \  
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \  
     -H "Content-Type: application/json; charset=utf-8" \  
     -d @request.json \  
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell (Windows)

**注意：**
下列指令假設您已透過執行
[`gcloud init`](/sdk/gcloud/reference/init)
或
[`gcloud auth login`](/sdk/gcloud/reference/auth/login)
，以您的使用者帳戶登入 `gcloud` CLI
。
您可以執行
[`gcloud auth list`](/sdk/gcloud/reference/auth/list) 查看目前使用中的帳戶。

將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，在目前目錄中建立或覆寫
此檔案：

```
@'
{
  "model": "gemini-4-argon",
  "input": "In two sentences, explain how a circuit breaker differs from exponential backoff in a distributed microservice architecture.",
  "service_tier": "deferred",
  "background": true,
  "store": true
}
'@  | Out-File -FilePath request.json -Encoding utf8
```

然後執行下列指令，傳送您的 REST 請求：

```
$cred = gcloud auth print-access-token  
$headers = @{ "Authorization" = "Bearer $cred" }  
  
Invoke-WebRequest `  
    -Method POST `  
    -Headers $headers `  
    -ContentType: "application/json; charset=utf-8" `  
    -InFile request.json `  
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```

回應會傳回類似下列的 JSON 酬載：

```
{
  "id": "v1_ChpJd25XUXhPNlJqS1lBMk56UjdVOGdnPT0",
  "model": "gemini-4-argon",
  "status": "queued",
  "service_tier": "deferred",
  "steps": []
}
```

### Node.js

```
import { GoogleGenAI } from "@google/genai";

async function createDeferredInteraction(projectId) {
  const ai = new GoogleGenAI({
    enterprise: true,
    project: projectId,
    location: "global",
  });

  const interaction = await ai.interactions.create({
    model: "gemini-4-argon",
    input:
      "In two sentences, explain how a circuit breaker differs from exponential backoff in a distributed microservice architecture.",
    service_tier: "deferred",
    background: true,
    store: true,
  });

  console.log(`Interaction ID: ${interaction.id}`);
  console.log(`Status: ${interaction.status}`);
  console.log(`Service tier: ${interaction.service_tier}`);
  return interaction.id ?? "";
}

await createDeferredInteraction("PROJECT_ID");
```

輸出類似如下：

```
Interaction ID: v1_ChpJd25XUXhPNlJqS1lBMk56UjdVOGdnPT0
Status: queued
Service tier: deferred
```

### Python

```
from google import genai

def create_deferred_interaction(project_id: str) -> str:
    client = genai.Client(
        enterprise=True,
        project=project_id,
        location="global",
    )

    interaction = client.interactions.create(
        model="gemini-4-argon",
        input=(
            "In two sentences, explain how a circuit breaker differs from "
            "exponential backoff in a distributed microservice architecture."
        ),
        service_tier="deferred",
        background=True,
        store=True,
    )

    print(f"Interaction ID: {interaction.id}")
    print(f"Status: {interaction.status}")
    print(f"Service tier: {interaction.service_tier}")
    return interaction.id or ""

create_deferred_interaction("PROJECT_ID")
```

輸出類似如下：

```
Interaction ID: v1_ChpJd25XUXhPNlJqS1lBMk56UjdVOGdnPT0
Status: queued
Service tier: deferred
```

### 輪詢狀態並擷取 token 用量

當 `status` 為 `queued` 或
`in_progress` 時，以退避方式輪詢 `interactions.get`。當輪次達到最終狀態時，讀取 `output_text` 與
`usage`。

Deferred 層級的目標是在 24 小時內完成 95% 的輪次，
且不提供以抵免額擔保的延遲 SLA。下表說明 `Interaction` 資源的 `status`
值：

| 狀態 | 最終狀態 | 意義與下一步 |
| --- | --- | --- |
| `queued` | 否 | 已接受並等待容量。以退避方式輪詢 `interactions.get`。尚不要請求 `stream=true`。 |
| `in_progress` | 否 | 執行中。繼續輪詢 `interactions.get`，或以 `stream=true` 附加 SSE 串流。 |
| `requires_action` | 是 | 輪次結束於模型發出的 `function_call` 步驟。執行該工具，然後以 `previous_interaction_id` 建立新輪次。 |
| `requires_continuation` | 是 | 長解碼輪次停止，帶有部分輸出與 `continuation_token`。以 `previous_interaction_id` 與 `continuation_token` 繼續，省略 `input`，並提高 `max_output_tokens`。 |
| `completed` | 是 | 輪次已完成。讀取 `output_text` 與 `usage`，或在下一輪將 `id` 作為 `previous_interaction_id` 傳入。 |
| `incomplete` | 是 | 輪次提前停止，例如達到 `max_output_tokens` 時。檢查部分 `steps` 與 `usage`。 |
| `failed` | 是 | 輪次發生執行階段錯誤，或超過 24 小時完成期限。API 不使用 `expired` 狀態。檢查 `error`，然後提交新請求。 |
| `cancelled` | 是 | `interactions.cancel` 的呼叫在輪次完成前將其停止。 |

如果長解碼輪次以 `requires_continuation` 結束，請呼叫
`interactions.create` 並帶入 `previous_interaction_id`、`continuation_token`、
`background=true`、`store=true` 與 `service_tier="deferred"` 來繼續。省略 `input`，並將
`max_output_tokens` 設得高於目前已產生的 token 數量。若要瞭解
每個最終狀態的計費方式，請參閱 [定價與計費](#pricing)。

執行範例前，請進行下列替換：

* `PROJECT_ID`：您的 Google Cloud 專案 ID，例如
  `my-agent-project`。
* `INTERACTION_ID`：建立延遲模型呼叫時傳回的互動 ID，例如
  `v1_ChpJd25XUXhPNlJqS1lBMk56UjdVOGdnPT0`。

### REST

使用任何請求資料前，
請先進行下列替換：

* `PROJECT_ID`：您的 Google Cloud 專案 ID，例如 `my-agent-project`。
* `INTERACTION_ID`：您建立延遲模型呼叫時傳回的互動 ID，例如 `v1_ChpJd25XUXhPNlJqS1lBMk56UjdVOGdnPT0`。

HTTP 方法與 URL：

```
GET https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID
```

若要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

**注意：**
下列指令假設您已透過執行
[`gcloud init`](/sdk/gcloud/reference/init)
或
[`gcloud auth login`](/sdk/gcloud/reference/auth/login)
，以您的使用者帳戶登入 `gcloud` CLI
，或使用 [Cloud Shell](/shell/docs)
（會自動為您登入 `gcloud` CLI）
。
您可以執行
[`gcloud auth list`](/sdk/gcloud/reference/auth/list) 查看目前使用中的帳戶。

執行下列指令：

```
curl -X GET \  
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \  
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID"
```

#### PowerShell (Windows)

**注意：**
下列指令假設您已透過執行
[`gcloud init`](/sdk/gcloud/reference/init)
或
[`gcloud auth login`](/sdk/gcloud/reference/auth/login)
，以您的使用者帳戶登入 `gcloud` CLI
。
您可以執行
[`gcloud auth list`](/sdk/gcloud/reference/auth/list) 查看目前使用中的帳戶。

執行下列指令：

```
$cred = gcloud auth print-access-token  
$headers = @{ "Authorization" = "Bearer $cred" }  
  
Invoke-WebRequest `  
    -Method GET `  
    -Headers $headers `  
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID" | Select-Object -Expand Content
```

回應會傳回類似下列的 JSON 酬載：

```
{
  "id": "v1_ChpJd25XUXhPNlJqS1lBMk56UjdVOGdnPT0",
  "model": "gemini-4-argon",
  "status": "completed",
  "service_tier": "deferred",
  "steps": [
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "Exponential backoff increases the wait time between retries to give a struggling service time to recover. A circuit breaker stops sending requests once failures pass a threshold, failing fast until the downstream service is healthy again."
        }
      ]
    }
  ],
  "usage": {
    "total_input_tokens": 27,
    "total_output_tokens": 41,
    "total_tokens": 68
  }
}
```

### Node.js

```
import { GoogleGenAI } from "@google/genai";

const PENDING_STATES = new Set(["queued", "in_progress"]);
const MAX_DELAY_MS = 30000;
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

async function waitForDeferredInteraction(projectId, interactionId) {
  const ai = new GoogleGenAI({
    enterprise: true,
    project: projectId,
    location: "global",
  });

  let delayMs = 5000;
  let current = await ai.interactions.get(interactionId);

  while (PENDING_STATES.has(current.status)) {
    await sleep(delayMs);
    delayMs = Math.min(delayMs * 2, MAX_DELAY_MS);
    current = await ai.interactions.get(interactionId);
  }

  console.log(`Status: ${current.status}`);
  if (current.status === "failed") {
    throw new Error(`Deferred turn failed: ${JSON.stringify(current.error)}`);
  }
  if (current.output_text) {
    console.log(current.output_text);
  }
  if (current.usage) {
    console.log(`Input tokens: ${current.usage.total_input_tokens}`);
    console.log(`Output tokens: ${current.usage.total_output_tokens}`);
    console.log(`Total tokens: ${current.usage.total_tokens}`);
  }
  return current.output_text ?? "";
}

await waitForDeferredInteraction(
  "PROJECT_ID",
  "INTERACTION_ID",
);
```

輸出類似如下：

```
Status: completed
Exponential backoff increases the wait time between retries to give a struggling service time to recover. A circuit breaker stops sending requests once failures pass a threshold, failing fast until the downstream service is healthy again.
Input tokens: 27
Output tokens: 41
Total tokens: 68
```

### Python

```
import time
from google import genai

PENDING_STATES = frozenset({"queued", "in_progress"})
MAX_DELAY_SECONDS = 30.0

def wait_for_deferred_interaction(
    project_id: str,
    interaction_id: str,
) -> str:
    client = genai.Client(
        enterprise=True,
        project=project_id,
        location="global",
    )

    delay_seconds = 5.0
    current = client.interactions.get(interaction_id)

    while current.status in PENDING_STATES:
        time.sleep(delay_seconds)
        delay_seconds = min(delay_seconds * 2.0, MAX_DELAY_SECONDS)
        current = client.interactions.get(interaction_id)

    print(f"Status: {current.status}")
    if current.status == "failed":
        raise RuntimeError(f"Deferred turn failed: {current.error}")
    if current.output_text:
        print(current.output_text)
    if current.usage:
        print(f"Input tokens: {current.usage.total_input_tokens}")
        print(f"Output tokens: {current.usage.total_output_tokens}")
        print(f"Total tokens: {current.usage.total_tokens}")
    return current.output_text or ""

wait_for_deferred_interaction(
    "PROJECT_ID",
    "INTERACTION_ID",
)
```

輸出類似如下：

```
Status: completed
Exponential backoff increases the wait time between retries to give a struggling service time to recover. A circuit breaker stops sending requests once failures pass a threshold, failing fast until the downstream service is healthy again.
Input tokens: 27
Output tokens: 41
Total tokens: 68
```

### 選用：在呼叫執行期間串流輸出

在 `interactions.get` 回報 `status="in_progress"` 後，您可以附加
Server-Sent Events (SSE) 串流（設定 `stream=true`），並以 `last_event_id` 繼續中斷的
連線：

### REST

將 `?stream=true` 附加至 `interactions.get` URL。重新連線時，也請
附加 `&last_event_id=EVENT_ID`，並將
`EVENT_ID` 替換為最後收到的事件 ID。

### Node.js

逐一處理
`await ai.interactions.get(interactionId, { stream: true,
last_event_id: lastEventId })`，記錄 `event.event_id`，並在 `step.delta` 事件上讀取
`event.delta?.text`。

### Python

逐一處理
`client.interactions.get(interaction_id, stream=True,
last_event_id=last_event_id)`，記錄 `event.event_id`，並在 `step.delta` 事件上讀取
`event.delta.text`。

如需 SSE 串流與重新連線的詳細資訊，請參閱
[Interactions API 開發人員指南](/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide)。

### 串連多輪延遲工作流程

在 `previous_interaction_id` 中傳入 `completed` 或 `requires_action` 互動的
`id`，即可繼續多輪對話或傳回工具執行結果。`tools`、
`system_instruction` 與 `generation_config` 等輪次範圍欄位不會自動沿用，
因此請在需要這些欄位的每個輪次中傳入。串連的輪次仍可使用
[隱含脈絡快取](/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview)，不過快取的前置內容
可能會在數小時的佇列等待期間過期。如需工具結果步驟結構定義，請參閱
[Interactions API 開發人員指南](/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide)。

執行範例前，請進行下列替換：

* `PROJECT_ID`：您的 Google Cloud 專案 ID，例如
  `my-agent-project`。
* `PREVIOUS_INTERACTION_ID`：前一輪
  `completed` 或 `requires_action` 輪次的 ID，例如
  `v1_ChpJd25XUXhPNlJqS1lBMk56UjdVOGdnPT0`。

### REST

使用任何請求資料前，
請先進行下列替換：

* `PROJECT_ID`：您的 Google Cloud 專案 ID，例如 `my-agent-project`。
* `PREVIOUS_INTERACTION_ID`：前一輪已完成或需要動作的互動 ID，例如 `v1_ChpJd25XUXhPNlJqS1lBMk56UjdVOGdnPT0`。

HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions
```

請求 JSON 主體：

```
{
  "model": "gemini-4-argon",
  "previous_interaction_id": "PREVIOUS_INTERACTION_ID",
  "input": "Draft a one-paragraph rollout checklist for adding a circuit breaker to a payment gateway client without causing false trips.",
  "service_tier": "deferred",
  "background": true,
  "store": true
}
```

若要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

**注意：**
下列指令假設您已透過執行
[`gcloud init`](/sdk/gcloud/reference/init)
或
[`gcloud auth login`](/sdk/gcloud/reference/auth/login)
，以您的使用者帳戶登入 `gcloud` CLI
，或使用 [Cloud Shell](/shell/docs)
（會自動為您登入 `gcloud` CLI）
。
您可以執行
[`gcloud auth list`](/sdk/gcloud/reference/auth/list) 查看目前使用中的帳戶。

將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，在目前目錄中建立或覆寫
此檔案：

```
cat > request.json << 'EOF'
{
  "model": "gemini-4-argon",
  "previous_interaction_id": "PREVIOUS_INTERACTION_ID",
  "input": "Draft a one-paragraph rollout checklist for adding a circuit breaker to a payment gateway client without causing false trips.",
  "service_tier": "deferred",
  "background": true,
  "store": true
}
EOF
```

然後執行下列指令，傳送您的 REST 請求：

```
curl -X POST \  
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \  
     -H "Content-Type: application/json; charset=utf-8" \  
     -d @request.json \  
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell (Windows)

**注意：**
下列指令假設您已透過執行
[`gcloud init`](/sdk/gcloud/reference/init)
或
[`gcloud auth login`](/sdk/gcloud/reference/auth/login)
，以您的使用者帳戶登入 `gcloud` CLI
。
您可以執行
[`gcloud auth list`](/sdk/gcloud/reference/auth/list) 查看目前使用中的帳戶。

將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，在目前目錄中建立或覆寫
此檔案：

```
@'
{
  "model": "gemini-4-argon",
  "previous_interaction_id": "PREVIOUS_INTERACTION_ID",
  "input": "Draft a one-paragraph rollout checklist for adding a circuit breaker to a payment gateway client without causing false trips.",
  "service_tier": "deferred",
  "background": true,
  "store": true
}
'@  | Out-File -FilePath request.json -Encoding utf8
```

然後執行下列指令，傳送您的 REST 請求：

```
$cred = gcloud auth print-access-token  
$headers = @{ "Authorization" = "Bearer $cred" }  
  
Invoke-WebRequest `  
    -Method POST `  
    -Headers $headers `  
    -ContentType: "application/json; charset=utf-8" `  
    -InFile request.json `  
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```

回應會傳回類似下列的 JSON 酬載：

```
{
  "id": "v1_Ch1Lm9RUXhPNlJqS1lBMk56UjdVOGdnPT0",
  "model": "gemini-4-argon",
  "previous_interaction_id": "v1_ChpJd25XUXhPNlJqS1lBMk56UjdVOGdnPT0",
  "status": "queued",
  "service_tier": "deferred",
  "steps": []
}
```

### Node.js

```
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({
  enterprise: true,
  project: "PROJECT_ID",
  location: "global",
});

const followUp = await ai.interactions.create({
  model: "gemini-4-argon",
  previous_interaction_id: "PREVIOUS_INTERACTION_ID",
  input:
    "Draft a one-paragraph rollout checklist for adding a circuit breaker to a payment gateway client without causing false trips.",
  service_tier: "deferred",
  background: true,
  store: true,
});

console.log(`Follow-up ID: ${followUp.id} (${followUp.status})`);
```

輸出類似如下：

```
Follow-up ID: v1_Ch1Lm9RUXhPNlJqS1lBMk56UjdVOGdnPT0 (queued)
```

### Python

```
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

follow_up = client.interactions.create(
    model="gemini-4-argon",
    previous_interaction_id="PREVIOUS_INTERACTION_ID",
    input=(
        "Draft a one-paragraph rollout checklist for adding a circuit "
        "breaker to a payment gateway client without causing false trips."
    ),
    service_tier="deferred",
    background=True,
    store=True,
)

print(f"Follow-up ID: {follow_up.id} ({follow_up.status})")
```

輸出類似如下：

```
Follow-up ID: v1_Ch1Lm9RUXhPNlJqS1lBMk56UjdVOGdnPT0 (queued)
```

### 取消延遲模型呼叫

若要停止 `status` 為 `queued` 或 `in_progress` 的延遲互動，請呼叫
`interactions.cancel`。對任何其他狀態的互動呼叫 `interactions.cancel`
會傳回 HTTP `409`（`"code": "aborted"`）。若要瞭解取消對
計費的影響，請參閱 [定價與計費](#pricing)。

執行範例前，請進行下列替換：

* `PROJECT_ID`：您的 Google Cloud 專案 ID，例如
  `my-agent-project`。
* `INTERACTION_ID`：`queued` 或
  `in_progress` 互動的 ID，例如
  `v1_ChpQcTNuWkVrN0xmUjJ4Yk1oVzhkSmc9PQ`。

### REST

使用任何請求資料前，
請先進行下列替換：

* `PROJECT_ID`：您的 Google Cloud 專案 ID，例如 `my-agent-project`。
* `INTERACTION_ID`：要取消的已排入佇列或進行中互動的 ID，例如 `v1_ChpQcTNuWkVrN0xmUjJ4Yk1oVzhkSmc9PQ`。

HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID/cancel
```

若要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

**注意：**
下列指令假設您已透過執行
[`gcloud init`](/sdk/gcloud/reference/init)
或
[`gcloud auth login`](/sdk/gcloud/reference/auth/login)
，以您的使用者帳戶登入 `gcloud` CLI
，或使用 [Cloud Shell](/shell/docs)
（會自動為您登入 `gcloud` CLI）
。
您可以執行
[`gcloud auth list`](/sdk/gcloud/reference/auth/list) 查看目前使用中的帳戶。

執行下列指令：

```
curl -X POST \  
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \  
     -H "Content-Type: application/json; charset=utf-8" \  
     -d "" \  
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID/cancel"
```

#### PowerShell (Windows)

**注意：**
下列指令假設您已透過執行
[`gcloud init`](/sdk/gcloud/reference/init)
或
[`gcloud auth login`](/sdk/gcloud/reference/auth/login)
，以您的使用者帳戶登入 `gcloud` CLI
。
您可以執行
[`gcloud auth list`](/sdk/gcloud/reference/auth/list) 查看目前使用中的帳戶。

執行下列指令：

```
$cred = gcloud auth print-access-token  
$headers = @{ "Authorization" = "Bearer $cred" }  
  
Invoke-WebRequest `  
    -Method POST `  
    -Headers $headers `  
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID/cancel" | Select-Object -Expand Content
```

回應會傳回類似下列的 JSON 酬載：

```
{
  "id": "v1_ChpQcTNuWkVrN0xmUjJ4Yk1oVzhkSmc9PQ",
  "model": "gemini-4-argon",
  "status": "cancelled",
  "service_tier": "deferred"
}
```

### Node.js

```
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({
  enterprise: true,
  project: "PROJECT_ID",
  location: "global",
});

const cancelled = await ai.interactions.cancel("INTERACTION_ID");
console.log(`Status: ${cancelled.status}`);
```

輸出如下：

```
Status: cancelled
```

### Python

```
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

cancelled = client.interactions.cancel("INTERACTION_ID")
print(f"Status: {cancelled.status}")
```

輸出如下：

```
Status: cancelled
```

## 定價、配額與安全控制

在 Deferred 層級上執行正式環境工作負載前，請先檢閱計費規則、配額、酬載限制與安全控制。

### 定價與計費

與
[Standard 隨用隨付](/gemini-enterprise-agent-platform/models/standard-paygo) 的輸入、輸出與
思考 token 費率相比，延遲模型呼叫享有 50% 折扣。計費遵循下列規則：

* **折扣疊加**：延遲折扣可與合約
  折扣及[隱含脈絡快取](/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview) token
  折扣疊加，並在快取費率之上再適用。
* **不回退至標準費率**：延遲請求永遠不會溢流或
  降級至 Standard PayGo，因此不會以
  未折扣的隨選費率計費。
* **依模型呼叫計費**：輪次進行的每個模型呼叫都會計費。
  以 `completed`、`incomplete`、`requires_action` 或
  `requires_continuation` 結束的輪次，以延遲費率計費。
* **已取消的輪次**：在輪次處於 `queued` 狀態時將其取消，
  不計費。如果在輪次處於 `in_progress` 時取消，已開始的模型呼叫
  會被計費，包括在產生過程中被中斷的呼叫。
* **失敗的輪次**：以 `failed` 結束的單次呼叫輪次，包括超過
  24 小時完成期限的輪次，不計費。在多步驟
  伺服器端工具迴圈中，失敗前已完成的模型呼叫會被計費，
  但失敗的呼叫不計費。
* **串連的輪次**：`previous_interaction_id` 鏈中的每個輪次各自
  計費。取消後續輪次，或後續輪次失敗，不會改變
  先前輪次的費用。

如需各模型的 token 費率，請參閱
[Agent Platform 定價頁面](https://cloud.google.com/model-garden/pricing)。

### 配額、酬載限制與保留期限

Deferred 層級沒有專屬的模型呼叫配額。延遲
呼叫共用 Flex 隨用隨付配額
（`flex_requests_per_minute_per_project_per_base_model`，3,000 RPM），此配額
會在 `interactions.create` 傳回 `queued` 後，於每次模型呼叫時檢查。主要的
專案配額與系統限制包括：

* **建立與並行配額**：建立時 `stateful_genai_interaction_creations`
  最高 100 RPM 或無限制。`concurrent_interaction_generations` 最高 500，
  視您的配額層級而定。
* **每日有狀態輸送量（固定）**：每個專案每天寫入 240 GiB，
  每天讀取 480 GiB。
* **酬載與保留限制**：每次 `interactions.create` 呼叫的未壓縮 HTTP
  主體上限為 9.75 MiB，狀態保留 7 天。鏈
  支援最多 100 個不同的 Cloud Storage（`gs://`）URI。

如需完整的配額表格與控制台操作說明，請參閱
[Deferred 層級配額與限制](/gemini-enterprise-agent-platform/models/quotas#deferred-tier-quotas)。

### 安全與合規控制

由於 Deferred 層級會在 `global`
端點上排入佇列並保存狀態，請確認其支援的治理控制符合您的合規
需求：

* **支援的控制**：
  [VPC Service Controls](/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls)
  （VPC-SC；外部 `mcp_server` 工具不允許在
  邊界內使用）、
  [Access Transparency](/assured-workloads/access-transparency/docs/overview)
  （AXT）、Cloud Audit Logs 與 FedRAMP High。
* **不支援的控制**：無狀態零資料保留（`store=false`
  與強制執行 `constraints/vertexai.disableAPIStorage` 都會傳回 HTTP
  `400`，並帶有 `"code": "invalid_request"`）、
  [客戶管理的加密金鑰](/gemini-enterprise-agent-platform/machine-learning/general/cmek)
  （CMEK）、
  [資料落地](/gemini-enterprise-agent-platform/resources/data-residency)、DoD IL5 與 ITAR。

如需完整功能對照表，請參閱
[生成式 AI 的安全控制](/gemini-enterprise-agent-platform/models/security-controls#deferred-tier)。

## 疑難排解

下表說明 Deferred 層級的常見錯誤與
解決方法：

| 錯誤或狀態 | 常見原因 | 解決方法 |
| --- | --- | --- |
| `400` (`error.code: "invalid_request"`; endpoint, flags, or model) | 非 `global` 端點、不支援的模型，或 `interactions.create` 上無效的 `background`、`store` 或 `stream` 旗標。 | 以 `locations/global` 為目標並使用[支援的模型](#supported-models)，設定 `background=true` 與 `store=true`，並省略 `stream=true`。 |
| `400` (`error.code: "invalid_request"`; payload, URIs, or tools) | 未壓縮主體超過 9.75 MiB、鏈超過 100 個 `gs://` URI，或 VPC-SC 內有外部 `mcp_server` 工具。 | 以 `gs://` URI 傳入大型檔案（每條鏈最多 100 個），並在 VPC-SC 內省略外部 `mcp_server` 工具。 |
| `400` (`error.code: "invalid_request"` on `interactions.create`; `status: "FAILED_PRECONDITION"` on `interactions.delete`) | * 已強制執行 `constraints/vertexai.disableAPIStorage` 政策。 * `interactions.create` 串連至 `queued` 或 `in_progress` 輪次，或在 `requires_continuation` 上設定 `input`。 * `interactions.delete` 以 `queued` 或 `in_progress` 輪次為目標。 | * 使用允許 API 狀態保存的專案。 * 只串連至最終輪次。在 `requires_continuation` 上，傳入 `continuation_token` 並省略 `input`。 * 先取消使用中的輪次，再將其刪除。 |
| `401` (`status: "UNAUTHENTICATED"` or `error.code: "authentication"`) | 您的 gcloud CLI 憑證（REST 範例）或 ADC（Google Gen AI SDK 範例）遺失或已過期。 | REST 範例請執行 `gcloud auth login`。Google Gen AI SDK 範例請執行 `gcloud auth application-default login`。然後重試請求。 |
| `403` (`status: "PERMISSION_DENIED"` or `error.code: "permission_denied"`) | * 呼叫者沒有 `roles/aiplatform.user`。 * 呼叫者對 `gs://` 輸入沒有 `storage.objects.get`。 | 授予 `roles/aiplatform.user`。對於 Cloud Storage 輸入，也請授予 `roles/storage.objectViewer`。 |
| `404` (`error.code: "not_found"`; `status: "NOT_FOUND"` on `interactions.delete`) | 互動或 `previous_interaction_id` 不存在或已被刪除。也可能屬於非 `global` 端點，或已超過 7 天保留期限。 | 在 `global` 端點上檢查互動 ID。如果上層輪次已過期，請在不帶 `previous_interaction_id` 的情況下開始新鏈。 |
| `409` (`error.code: "aborted"`) | `interactions.cancel` 以已處於最終狀態的互動為目標：`requires_action`、`requires_continuation`、`completed`、`incomplete`、`failed` 或 `cancelled`。 | 先以 `interactions.get` 檢查 `status`。您只能取消 `queued` 與 `in_progress` 互動。 |
| `429` (`error.code: "too_many_requests"`) | 專案超過每專案配額，例如互動建立速率、並行互動產生數或每日有狀態輸送量。 | * 在 `Retry-After` 標頭指定的延遲後，以退避與抖動重試。 * 在 [Deferred 層級配額與限制](/gemini-enterprise-agent-platform/models/quotas#deferred-tier-quotas) 中申請可調整的配額提升。每日輸送量限制為固定值。 |
| `status="failed"` | * 發生上游模型或工具故障，或輪次超過 24 小時完成期限。 * 請求使用 `*-cyber*` 模型，且專案沒有允許清單存取權。 | * 檢查 `interactions.get` 傳回的 `error` 欄位，然後提交新的 `interactions.create` 請求。 * 對於 Cyber 模型，請向您的 Google Cloud 帳戶團隊確認允許清單存取權。 |

## 後續步驟

探索非同步與
有狀態 Gemini 工作負載的相關指南與參考文件：

* 在
  [用量選項](/gemini-enterprise-agent-platform/models/deploy/consumption-options)中比較運算模式。
* 在
  [Interactions API 開發人員指南](/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide)中建構有狀態的多輪應用程式。
* 在
  [自主 agent 排程](/gemini-enterprise-agent-platform/scale/efficiency/autonomous-scheduling)中排程 ADK agent 與受管理的研究執行。
* 在
  [Interactions API 參考](/gemini-enterprise-agent-platform/reference/models/interactions-api)中探索方法結構定義。




提供意見回饋
