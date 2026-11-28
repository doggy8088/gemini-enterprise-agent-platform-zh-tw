---
title: "Gemini 4 Neon"
original_title: "Gemini 4 Neon"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon"
lastmod: "2026-11-25T00:31:07+00:00"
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
/\* Styles inlined from /gemini-enterprise-agent-platform/css/models.css \*/
:root {
--geap-border-color: #c4c7c5;
--geap-energy-color: #64afff;
--geap-elevation-1dp: 0 1px 1px 0 rgba(0,0,0,0.14),
0 2px 1px -1px rgba(0,0,0,0.12),
0 1px 3px 0 rgba(0,0,0,0.2);
--geap-model-font: 'Google Sans Text', Roboto, sans-serif;
--geap-code-font: 'Google Sans Code', 'Roboto Mono', monospace;
}
@keyframes insetPerimeterChase {
0%, 100% {
box-shadow: none;
}
10%, 90% {
box-shadow:
inset 0 5px 8px 0 var(--geap-energy-color),
inset 0 3px 3px -1px var(--geap-energy-color);
}
20% {
box-shadow:
inset -4px 4px 8px 0 var(--geap-energy-color),
inset -2px 2px 3px -1px var(--geap-energy-color);
}
30% {
box-shadow:
inset -5px 0 8px 0 var(--geap-energy-color),
inset -3px 0 3px -1px var(--geap-energy-color);
}
40% {
box-shadow:
inset -4px -4px 8px 0 var(--geap-energy-color),
inset -2px -2px 3px -1px var(--geap-energy-color);
}
50% {
box-shadow:
inset 0 -5px 8px 0 var(--geap-energy-color),
inset 0 -3px 3px -1px var(--geap-energy-color);
}
60% {
box-shadow:
inset 4px -4px 8px 0 var(--geap-energy-color),
inset 2px -2px 3px -1px var(--geap-energy-color);
}
70% {
box-shadow:
inset 5px 0 8px 0 var(--geap-energy-color),
inset 3px 0 3px -1px var(--geap-energy-color);
}
80% {
box-shadow:
inset 4px 4px 8px 0 var(--geap-energy-color),
inset 2px 2px 3px -1px var(--geap-energy-color);
}
}
/\* Tech spec icons \*/
.geap-tech-spec {
align-content: center;
border-radius: 0.6rem;
color: white;
font-family: 'Google Symbols';
font-size: 2rem;
height: 60px;
margin: .8rem 0 !important;
text-align: center;
user-select: none;
width: 60px;
}
.geap-tech-spec.images {
background: radial-gradient(#79b9f8 0%,#c2defa 60%,#fff 100%);
}
.geap-tech-spec.text {
background: radial-gradient(#a08bfe 0%,#c8cdff 60%,#fff 100%);
}
.geap-tech-spec.video {
background: radial-gradient(#ffa3af 0%,#ffd8cd 60%,#fff 100%);
}
.geap-tech-spec.audio {
background: radial-gradient(#e4c774 0%,#ffdc7c 60%,#fff 100%);
}
.geap-tech-spec.params {
background: radial-gradient(#5cd482 0%,#7be4cc 60%,#fff 100%);
}
/\* Tables \*/
.geap-model-table code {
font-family: var(--geap-code-font);
font-size: .9rem;
font-weight: 400;
}
.geap-model-table,
.geap-model-table th {
font: .95rem var(--geap-model-font);
}
.geap-model-table th {
background-color: var(--devsite-table-cell-background);
font-weight: 500;
vertical-align: top;
}
.geap-model-table li {
margin: 0;
}
.geap-model-table ul:not(.geap-media-list):first-child {
list-style: none;
padding-left: 0;
}
td > .geap-media-list {
padding-left: 0;
}
.geap-model-table ul:not(:last-child) {
margin-bottom: .5rem;
}
.geap-media-list li {
padding-bottom: .3rem;
}
.geap-model-table .material-icons {
margin-right: .7rem;
vertical-align: middle;
}
.geap-supported,
.geap-not-supported {
border-radius: 8px;
display: inline-block;
font-size: .8rem;
font-weight: 500;
height: fit-content;
line-height: 1rem;
margin-top: .3rem;
padding: .3rem 0.5em;
width: fit-content;
}
.geap-supported {
background: #c4eed0;
color: #0f5223;
}
.geap-not-supported {
background: #e9eef6;
color: #444746;
}
.geap-supported-type {
color: #5a5a5b;
font-size: .8rem;
margin-bottom: .3rem;
}
.geap-capabilities-preview,
.geap-capabilities-experimental,
.geap-capabilities-allowlist {
color: #747775;
font-family: 'Google Symbols';
font-size: .9rem;
vertical-align: top;
}
.geap-experimental-tooltip {
background: #000000d9;
border-radius: .4rem;
color: white;
opacity: 0;
padding: .3rem;
position: absolute;
transition: opacity .2s ease-in-out;
visibility: hidden;
}
.geap-capabilities-not-ga:hover .geap-experimental-tooltip {
opacity: 1;
visibility: visible;
}
/\* Button style links \*/
.geap-cta-buttons {
display: inline-grid;
float: right;
justify-items: center;
margin: 1rem;
}
.geap-model-button {
background: #ecf3fe;
background-size: 300% 300%;
border-radius: 20rem;
color: #0842a0;
display: inline-block;
font-family: var(--geap-model-font);
font-size: .9rem;
font-weight: 500;
margin-top: 1rem;
padding: .7rem 1.8rem;
text-align: center;
text-decoration: none;
transition: box-shadow .4s ease-in-out,
filter .4s ease-in-out;
}
.geap-button-primary {
animation: insetPerimeterChase 5s 20 alternate-reverse;
background: #7372fe;
color: white;
}
.geap-model-button:hover,
.geap-model-button:focus {
animation-play-state: paused;
box-shadow:var(--geap-elevation-1dp) !important;
filter: brightness(1.05) !important;
}
.geap-model-button:focus {
outline: #0842a0 solid 2px;
text-decoration: none;
}
.geap-model-button::before {
font-family: 'Google Symbols';
padding-right: 0.5rem;
vertical-align: middle;
}
.geap::before {
content: 'spark';
}
.model-garden::before {
content: 'psychiatry';
}
.gcp::before {
content: 'send\_spark';
}
.devguide::before {
content: 'developer\_guide';
}
.pricing::before {
content: 'enterprise';
}
/\* Note at the bottom of the button links \*/
.geap-special-note {
color: #747775;
font-size: .75rem;
line-height: .85rem;
}
.geap-supported-io {
display: grid;
grid-template-columns: auto auto auto auto auto;
}
.geap-modality {
display: flex;
}
.geap-modality .google-symbols {
color: #62666b;
cursor: default;
margin-right: .5rem;
}
.geap-modality-label {
font-weight: 500;
}
.geap-supported-modality {
font-size: .85rem;
}
/\* Capabilities lists \*/
.geap-capabilities {
display: grid;
grid-gap: 1rem .5rem;
grid-template-areas: 'supported not-supported';
grid-template-columns: 65% 35%;
list-style: none;
padding-top: .5rem;
}
.geap-capabilities-supported {
grid-area: supported;
}
.geap-capabilities ul {
list-style: none;
padding-left: 0;
}
.geap-capabilities-supported ul {
column-count: 2;
}
.geap-capabilities ul li {
padding-bottom: .2rem;
break-inside: avoid;
}
.geap-capabilities-supported > li,
.geap-capabilities-not-supported > li {
border-radius: .25rem;
font-size: .8rem;
font-weight: 500;
margin-bottom: .8rem;
padding: .5rem;
text-align: center;
width: 100%;
}
.geap-capabilities-not-supported {
grid-area: not-supported;
}
.geap-list span:not(:first-child) {
text-transform: lowercase; /\* This is needed to make sure the list shows up in sentence case so that we don't have to do that in the YAML file \*/
}
/\* Security controls \*/
.geap-security-controls {
column-count: 4;
}
.geap-security-controls li {
break-after: column;
display: grid;
grid-gap: .5rem;
height: -webkit-fill-available;
padding-bottom: 1rem;
}
.geap-security-controls .geap-supported,
.geap-security-controls .geap-not-supported {
align-self: end;
border-radius: 20rem ;
padding: .2rem;
}
.geap-security-controls .geap-supported::before {
content: 'check';
}
.geap-security-controls .geap-not-supported::before {
content: 'block';
}
/\* Technical type \*/
td.geap-technical-type {
display: grid;
grid-template-areas:
'label'
'image';
}
/\* Preview banner \*/
.beta {
background: #f0f4f9;
border-radius: 1rem;
color: #444746;
margin: auto !important;
padding: 1rem 1.5rem;
width: 100%;
}
.beta::before {
content: '';
}

* [首頁](https://docs.cloud.google.com/)
* [文件](https://docs.cloud.google.com/docs)
* [AI and ML](https://docs.cloud.google.com/docs/ai-ml)
* [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
* [模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models)

提供意見回饋

# Gemini 4 Neon Stay organized with collections Save and categorize content based on your preferences.



Gemini 4 Neon 以低延遲提供高效能程式設計、多步驟推理
與多模態理解，支援代理式企業工作流程。
Gemini 4 Neon 是 Google Frontier Model，受
[Service Specific Terms](https://cloud.google.com/terms/service-terms) 第 34 條約束（詳情請參閱
[濫用監控](/gemini-enterprise-agent-platform/models/abuse-monitoring#google-frontier-models)）。

Neon 與先前的 Gemini 模型有
以下不同之處：

* **統一的輸入與輸出 token 限制與長解碼**：
  Neon 在
  [`GenerateContent` API](/gemini-enterprise-agent-platform/reference/models/inference)、
  [Interactions API](/gemini-enterprise-agent-platform/models/capabilities/interactions) 與
  [OpenAI 相容性 Chat Completions API](/gemini-enterprise-agent-platform/models/start/openai) 上，
  輸入與輸出 token 共用統一的 1,048,576 token 限制。
  輸出 token 包括思考、函式呼叫與最終回應，
  單一前景區段最多生成 65,536 個輸出 token。在
  Interactions API 與 `GenerateContent`（`v1beta1`）上，長解碼
  可將輸出擴展至最多 1,048,576 個 token（減去您的輸入 token）。
  Google Gen AI SDK 與 Agent Studio 會自動跨區段接續 `continuation_token`
  （預設使用 `v1beta1`）。您也可以在
  Interactions API 上執行 `background=true`，或在自訂迴圈中傳入
  `continuation_token`。詳情請參閱
  [Gemini 4 Neon 開發人員指南](/gemini-enterprise-agent-platform/models/guides/gemini-4-neon#long-decodes)。
* **思考等級**：Neon 支援[思考
  等級](/gemini-enterprise-agent-platform/models/thinking) `LOW`、`MEDIUM`、`HIGH`（預設值）與 `XHIGH`。
  設定 `thinking_budget` 或 `thinking_level="MINIMAL"` 會傳回 HTTP
  `400` 驗證錯誤。
* **取樣參數**：[取樣
  參數](/gemini-enterprise-agent-platform/models/capabilities/content-generation-parameters)
  （`temperature`、`top_p` 與 `top_k`）的自訂值會被忽略。
* **上下文快取**：Neon 僅支援[隱含
  快取](/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview)
  （最低 4,096 個 token），且預設啟用持久性快取。不支援
  明確上下文快取。自 2027 年 1 月 12 日起，
  Gemini 4 Hydrogen 與後續模型支援具有 TTL 設定的快取控制
  功能。您可以透過 TTL 設定，選擇要快取的內容以及快取
  內容的有效期限。快取寫入
  預設按標準輸入 token 價格的 1.25 倍計費，保留時間越長，
  費用越高。詳情請參閱
  [Gemini 4 定價](https://cloud.google.com/model-garden/pricing#gemini-4)。
* **Office 與 OpenDocument 檔案輸入**：除了 PDF
  （`application/pdf`）與純文字（`text/plain`）之外，
  Neon 還接受 Microsoft Office（`.docx`、`.dotx`、
  `.doc`、`.pptx`、`.xlsx`、`.xls`）與 OpenDocument（`.odt`、`.odp`、
  `.ods`）檔案，可內嵌傳入或來自 Cloud Storage，適用於
  [`GenerateContent` API](/gemini-enterprise-agent-platform/reference/models/inference) 與
  [Interactions API](/gemini-enterprise-agent-platform/models/capabilities/interactions)，包括
  多模態 `FunctionResponse` 部分內部。

**注意：** 為維持平台的可靠性、容量與安全性，
Gemini 4 Neon 僅在特定
區域提供給已驗證的企業客戶。

[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/studio/chat?model=gemini-4-neon)
[部署範例應用程式](https://console.cloud.google.com/agent-platform/studio/chat?suggestedPrompt=How%20does%20AI%20work&deploy=true&model=gemini-4-neon)
[開發人員指南](/gemini-enterprise-agent-platform/models/guides/gemini-4-neon)
[定價](https://cloud.google.com/model-garden/pricing)

注意：「部署範例應用程式」需要一個已啟用計費與 Agent Platform API 的 Google Cloud 專案。

|  |  |  |
| --- | --- | --- |
| 模型 ID | `gemini-4-neon` | |
| 模態 | description  文字    輸入與輸出    photo  圖片    僅輸入    mic  音訊    僅輸入    videocam  影片    僅輸入 | |
| Token 限制 | 上下文視窗 | 1,048,576 |
| 輸出 token 上限 | 1,048,576 |
| 功能 | * [思考](/gemini-enterprise-agent-platform/models/thinking)     支援 * [系統指令](/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction)     支援 * [結構化輸出](/gemini-enterprise-agent-platform/models/capabilities/control-generated-output)     支援 * [上下文快取](/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview)     隱含上下文快取（記憶體內）、隱含上下文快取（持久性）    支援 * [RAG Engine](/gemini-enterprise-agent-platform/build/rag-engine/rag-overview)      支援 * [微調](/gemini-enterprise-agent-platform/models/tuning)     不支援 * [代理式影片理解](/gemini-enterprise-agent-platform/models/capabilities/video-understanding#agentic-video-processing)     支援 | |
| 工具 | * [接地](/gemini-enterprise-agent-platform/models/grounding/overview)     Google Search、Google Maps、Agent Search、Parallel Web Search、Exa Web Search、Web Grounding for Enterprise    支援 * [程式碼執行](/gemini-enterprise-agent-platform/models/tools/code-execution)     支援 * [函式呼叫](/gemini-enterprise-agent-platform/models/tools/function-calling)     支援 * [URL 上下文](/gemini-enterprise-agent-platform/models/url-context)     支援 * [電腦使用](/gemini-enterprise-agent-platform/models/computer-use)     支援 | |
| API | * [GenerateContent API](/gemini-enterprise-agent-platform/reference/models/inference)     支援 * [Interactions API](/gemini-enterprise-agent-platform/models/capabilities/interactions)     支援 * [Gemini Live API](/gemini-enterprise-agent-platform/models/live-api)     不支援 * [Count Tokens API](/gemini-enterprise-agent-platform/models/capabilities/get-token-count)     支援 * [Chat Completions API](/gemini-enterprise-agent-platform/models/migrate/openai/overview)     支援 | |
| 使用選項 | * [Provisioned Throughput](/gemini-enterprise-agent-platform/models/provisioned-throughput)     支援 * [批次推論](/gemini-enterprise-agent-platform/models/capabilities/batch-inference)     支援 * [Pay-as-you-go](/gemini-enterprise-agent-platform/models/deploy/consumption-options)     Standard PayGo（含 Usage Tiers）、Priority PayGo    支援 * [Deferred 層級](/gemini-enterprise-agent-platform/models/deferred-tier)     支援 * [固定配額](/gemini-enterprise-agent-platform/models/quotas)     不支援 | |
| 輸入大小限制 | * GenerateContent API：   500 MiB（壓縮後） * Interactions API：   256 MiB（壓縮後，同步或串流）；9.75 MiB（未壓縮，延後處理，即 background 與 store 皆為 true 時） | |
| Interactions API URI 限制 | 在 [Interactions API](/gemini-enterprise-agent-platform/models/capabilities/interactions) 上，每個請求在所有模態合計最多 100 個不同的 Cloud Storage（`gs://`）URI，包括使用 `previous_interaction_id` 從先前輪次帶入的 URI。`generateContent` 支援的 `gs://` URI 數量以各模態的模型項目限制為準（包含純文字檔案時，最多 6,500 個合併的多模態檔案）。 | |
| 技術規格 | **圖片** photo | * 每個提示詞的圖片數量上限：   3,000（圖片與文件合併計算） * 內嵌部分大小上限（GenerateContent API）：   256 MB * 來自 Cloud Storage 的每個檔案大小上限：   2 GiB 減 500 KiB * 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：   15 MiB * 在主控台直接上傳本機檔案時，每個檔案的大小上限：   7 MiB 內嵌（最多 50 MiB 暫存至 Cloud Storage） * 在主控台透過 Google Drive 匯入時，每個檔案的大小上限：   7 MB（總計 10 MB） * 預設解析度 token：   1,120 * 支援的 MIME 類型： `image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| **文字** description | * 每個提示詞的檔案數量上限：   3,000 份文件（與圖片共用；包含純文字時，檔案總數最多 6,500 個） * 每個檔案的頁數上限：   3,000 * 內嵌部分大小上限（GenerateContent API）：   256 MB * 來自 Cloud Storage 的每個檔案大小上限：   2 GiB 減 500 KiB * 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：   15 MiB * 在主控台直接上傳本機檔案時，每個檔案的大小上限：   7 MiB 內嵌（最多 50 MiB 暫存至 Cloud Storage） * 在主控台透過 Google Drive 匯入時，每個檔案的大小上限：   7 MB（總計 10 MB） * 預設解析度 token：   560 * 掃描 PDF 的 OCR：   預設不使用 * 支援的 MIME 類型： `application/pdf`、`text/plain`、`application/msword`、`application/vnd.openxmlformats-officedocument.wordprocessingml.document`、`application/vnd.openxmlformats-officedocument.wordprocessingml.template`、`application/vnd.oasis.opendocument.text`、`application/vnd.ms-powerpoint`、`application/vnd.openxmlformats-officedocument.presentationml.presentation`、`application/vnd.oasis.opendocument.presentation`、`application/vnd.ms-excel`、`application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`、`application/vnd.oasis.opendocument.spreadsheet` |
| **影片** videocam | * 影片長度上限（含音訊）：   約 45 分鐘 * 影片長度上限（不含音訊）：   約 1 小時 * 每個提示詞的影片數量上限：   10 * 內嵌部分大小上限（GenerateContent API）：   256 MB * 來自 Cloud Storage 的每個檔案大小上限：   2 GiB 減 500 KiB * 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：   15 MiB * 每影格的預設解析度 token：   70 * 支援的 MIME 類型： `video/x-flv`、`video/quicktime`、`video/mpeg`、`video/mpegs`、`video/mpg`、`video/mp4`、`video/webm`、`video/wmv`、`video/3gpp` |
| **音訊** mic | * 每個提示詞的音訊長度上限：   約 8.4 小時，或最多 100 萬個 token * 每個提示詞的音訊檔案數量上限：   1,000 * 內嵌部分大小上限（GenerateContent API）：   256 MB * 來自 Cloud Storage 的每個檔案大小上限：   2 GiB 減 500 KiB * 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：   15 MiB * 語音理解用途：   音訊摘要、轉錄與翻譯 * 支援的 MIME 類型： `audio/x-aac`、`audio/flac`、`audio/mp3`、`audio/m4a`、`audio/mpeg`、`audio/mpga`、`audio/mp4`、`audio/ogg`、`audio/pcm`、`audio/wav`、`audio/webm` |
| **參數預設值** tune | * Temperature：1.0（固定；自訂值會被忽略） * topP：0.95（固定；自訂值會被忽略） * topK：64（固定；自訂值會被忽略） * candidateCount：1（固定） |
| 支援的區域 | **[模型可用性](/gemini-enterprise-agent-platform/resources/locations)** | * Global： `global` * 多區域： `us`、`eu` |
| **[ML 處理](/gemini-enterprise-agent-platform/resources/data-residency)** | * 多區域： `us`、`eu` |
| **[Provisioned Throughput](/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models)** | * Global： `global` * 多區域： `us`、`eu` |
| **[Standard PayGo](/gemini-enterprise-agent-platform/models/standard-paygo)** | * Global： `global` * 多區域： `us`、`eu` |
| **[Priority PayGo](/gemini-enterprise-agent-platform/models/priority-paygo)** | * Global： `global` * 多區域： `us`、`eu` |
| 知識截止日期 | 2026 年 3 月 | |
| 版本 | * `gemini-4-neon`  + 推出階段： GA + 發布日期： 2026 年 11 月 18 日 | |
| 安全性控制 | **線上預測** | * 資料落地 * CMEK * VPC-SC * AXT |
| **批次推論** | * 資料落地 * CMEK * VPC-SC * AXT |
| **上下文快取** | * 資料落地 * CMEK * VPC-SC * AXT |
| 詳情請參閱 [Security controls](/gemini-enterprise-agent-platform/models/security-controls)。 | |

.geap-model-button.pricing { display: none !important; }

## Gemini 4 Neon for cyber

Gemini 4 Neon for cyber 是
Gemini 4 Neon 的一個版本，適用於防禦性網路安全使用案例，例如
弱點發現、逆向工程、漏洞利用驗證與修補程式
生成。Gemini 4 Neon for cyber 是 Google Frontier Cyber
Model，受 [Service Specific
Terms](https://cloud.google.com/terms/service-terms) 第 31 條約束（詳情請參閱[濫用
監控](/gemini-enterprise-agent-platform/models/abuse-monitoring#google-frontier-models)）。

Gemini 4 Neon for cyber 已在
Gemini Enterprise Agent Platform 上正式推出，透過許可清單提供存取。如要申請存取權，請聯絡您的 Google
團隊，或透過
[Fairwind Program](https://deepmind.google/fairwind-program/) 申請。先前 Gemini Cyber 模型的存取權（例如
Gemini 4 Carbon for cyber、
Gemini 4 Argon Cyber Permissive 或 Gemini 3.8 Flash Cyber）
不會自動延續；您必須另外申請。

下表說明 Gemini 4 Neon for cyber 與
Gemini 4 Neon 的差異：

|  | Neon | 4 Neon for cyber |
| --- | --- | --- |
| 模型 ID | `gemini-4-neon` | `gemini-4-neon-cyber-permissive` |
| 存取方式 | 特定區域內已驗證的企業客戶 | 僅限許可清單（[Fairwind Program](https://deepmind.google/fairwind-program/)） |
| 預設思考等級 | `HIGH`（支援 `LOW`、`MEDIUM`、`HIGH`、`XHIGH`） | `HIGH`（支援 `LOW`、`MEDIUM`、`HIGH`、`XHIGH`） |
| 電腦使用 | 支援 | 支援 |
| 支援的區域 | `global`、`us`、`eu` | `global`、`us`、`eu` |




提供意見回饋
