---
title: "比較 Agent Identity 與服務帳戶"
original_title: "Compare Agent Identity and service accounts"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/compare-agent-identity-service-accounts"
lastmod: "2026-11-20T00:25:30+00:00"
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
* [Agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents)

提供意見回饋

# 比較 Agent Identity 與服務帳戶 運用收藏功能保持井然有序 依您的偏好儲存與分類內容。



傳統雲端工作負載通常依賴[服務帳戶](/iam/docs/service-account-overview)來為確定性應用程式、批次工作與後端服務驗證身分。生成式 AI 代理程式帶來了截然不同的安全性與治理需求，因為它們的行為更像*數位工作者*，而非靜態工作負載。

代理程式可以規劃、動態推理、執行多步驟工作流程，並依自身權限或代表人類使用者呼叫外部工具。若為代理程式重複使用共用、長效的服務帳戶憑證，會提高憑證外洩、工作負載權限過大與稽核軌跡不明確的風險。

[Agent Identity](/iam/docs/agent-identity-overview) 為每個代理程式佈建專屬、與生命週期綁定的加密身分。下表比較標準服務帳戶與代理程式身分：

| 特性 | 服務帳戶 | 代理程式身分（Agent Identity） |
| --- | --- | --- |
| 身分模型 | 共用的工作負載身分，經常在多個執行個體或微服務之間重複使用。 | 為每個已部署代理程式佈建的獨一無二、經加密證明的 [SPIFFE ID](/iam/docs/agent-identity-overview#spiffe-identity)。 |
| 工作負載角色 | 為確定性後端服務、背景批次處理與伺服器對伺服器 API 而設計。 | 為執行推理、多輪對話與外部工具執行的自主代理程式而設計。 |
| 憑證安全 | 依賴 bearer token 或可下載、長效的服務帳戶金鑰，可能遭攔截或外洩。 | 使用短效、與憑證繫結的 token，針對 Google Cloud API 受情境感知存取政策保護，針對外部服務則使用 OpenID Connect（OIDC）ID token，防止 token 在受信任的執行環境之外被重播使用。 |
| 人類使用者委派 | 經常依賴[服務帳戶模擬](/iam/docs/service-account-impersonation)，授予廣泛權限，且可能在稽核軌跡中遮蔽發起操作的使用者。 | 透過 [Agent Identity 驗證管理工具](/iam/docs/auth-manager-overview)仲介的三方 OAuth（3LO），使用明確的使用者委派權限。避免模擬，並保留使用者的身分。 |
| 工具憑證仲介 | 應用程式直接在應用程式程式碼、環境變數或密鑰保管庫中管理 API 金鑰、用戶端密鑰與第三方 token。 | Agent Identity 驗證管理工具負責儲存並仲介 API 金鑰與 OAuth token，[Agent Gateway](/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview) 則強制執行對外存取政策，讓原始密鑰與重新整理 token 不進入模型執行環境。 |
| 可稽核性與治理 | 稽核記錄以服務帳戶作為主體，需要人工比對才能判斷是哪位使用者或哪個請求發起了操作。 | 稽核記錄針對自主操作記錄代理程式獨一無二的 SPIFFE 身分，針對委派操作則擷取雙重歸因，同時記錄代理程式身分與委派的使用者。 |
| 存取邊界 | 將 Identity and Access Management（IAM）角色授予共用服務帳戶，涵蓋所有附加或模擬該帳戶的工作負載。 | 透過將 IAM 角色授予每個特定的代理程式身分來強制執行最小權限，並與主體存取邊界（PAB）政策及 [Agent Registry](/agent-registry/overview) 整合。 |

## 後續步驟

* 進一步瞭解 [Agent Identity 總覽](/gemini-enterprise-agent-platform/govern/agent-identity-overview)。
* 進一步瞭解[身分委派架構](/gemini-enterprise-agent-platform/govern/identity-delegation-architecture)。
* 進一步瞭解[服務帳戶](/iam/docs/service-account-overview)。
* 進一步瞭解 [Agent Gateway](/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview)。




提供意見回饋
