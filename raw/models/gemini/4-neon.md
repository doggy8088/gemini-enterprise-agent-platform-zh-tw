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

* [Home](https://docs.cloud.google.com/)
* [Documentation](https://docs.cloud.google.com/docs)
* [AI and ML](https://docs.cloud.google.com/docs/ai-ml)
* [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
* [Models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models)

Send feedback

# Gemini 4 Neon Stay organized with collections Save and categorize content based on your preferences.



Gemini 4 Neon delivers high-performance coding, multi-step reasoning,
and multimodal understanding at low latency for agentic enterprise workflows.
Gemini 4 Neon is a Google Frontier Model subject to Section 34 of the
[Service Specific Terms](https://cloud.google.com/terms/service-terms) (for
details, see
[Abuse monitoring](/gemini-enterprise-agent-platform/models/abuse-monitoring#google-frontier-models)).

Neon differs from earlier Gemini models in the
following ways:

* **Unified input and output token limit and long decodes**:
  Neon shares a unified 1,048,576-token limit across
  input and output tokens on the
  [`GenerateContent` API](/gemini-enterprise-agent-platform/reference/models/inference), the
  [Interactions API](/gemini-enterprise-agent-platform/models/capabilities/interactions), and the
  [OpenAI compatibility Chat Completions API](/gemini-enterprise-agent-platform/models/start/openai).
  Output tokens include thinking, function calls, and the final response, and
  a single foreground segment generates up to 65,536 output tokens. On the
  Interactions API and `GenerateContent` (`v1beta1`), long decodes
  extend output up to 1,048,576 tokens minus your input tokens. The
  Google Gen AI SDK and Agent Studio follow `continuation_token`
  automatically across segments (`v1beta1` by default). You can also run
  `background=true` on the Interactions API or pass
  `continuation_token` in a custom loop. For details, see the
  [developer's guide to Gemini 4 Neon](/gemini-enterprise-agent-platform/models/guides/gemini-4-neon#long-decodes).
* **Thinking levels**: Neon supports [thinking
  levels](/gemini-enterprise-agent-platform/models/thinking) `LOW`, `MEDIUM`, `HIGH` (default), and `XHIGH`.
  Setting `thinking_budget` or `thinking_level="MINIMAL"` returns an HTTP
  `400` validation error.
* **Sampling parameters**: Custom values for [sampling
  parameters](/gemini-enterprise-agent-platform/models/capabilities/content-generation-parameters)
  (`temperature`, `top_p`, and `top_k`) are ignored.
* **Context caching**: Neon supports [implicit
  caching](/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview) only
  (4,096-token minimum), with durable caching enabled by default. Explicit
  context caching isn't supported. Starting on January 12, 2027,
  Gemini 4 Hydrogen and later models support cache control
  features with TTL configuration. You choose what to cache and how long
  cached content stays valid through TTL configuration. Cache writes are
  billed at 1.25x the standard input token price by default, and longer
  retention costs more. For details, see
  [Gemini 4 pricing](https://cloud.google.com/model-garden/pricing#gemini-4).
* **Office and OpenDocument file inputs**: In addition to PDF
  (`application/pdf`) and plain text (`text/plain`),
  Neon accepts Microsoft Office (`.docx`, `.dotx`,
  `.doc`, `.pptx`, `.ppt`, `.xlsx`, `.xls`) and OpenDocument (`.odt`, `.odp`,
  `.ods`) files inline or from Cloud Storage on both the
  [`GenerateContent` API](/gemini-enterprise-agent-platform/reference/models/inference) and the
  [Interactions API](/gemini-enterprise-agent-platform/models/capabilities/interactions), including
  inside multimodal `FunctionResponse` parts.

**Note:** To maintain platform reliability, capacity, and security,
Gemini 4 Neon is available to verified enterprise customers in select
regions.

[Try in Agent Studio](https://console.cloud.google.com/agent-platform/studio/chat?model=gemini-4-neon)
[Deploy example app](https://console.cloud.google.com/agent-platform/studio/chat?suggestedPrompt=How%20does%20AI%20work&deploy=true&model=gemini-4-neon)
[Developer guide](/gemini-enterprise-agent-platform/models/guides/gemini-4-neon)
[Pricing](https://cloud.google.com/model-garden/pricing)

Note: "Deploy example app" requires a Google Cloud project with billing and Agent Platform API enabled.

|  |  |  |
| --- | --- | --- |
| Model ID | `gemini-4-neon` | |
| Modalities | description  Text    Input and output    photo  Image    Input only    mic  Audio    Input only    videocam  Video    Input only | |
| Token limits | Context window | 1,048,576 |
| Maximum output tokens | 1,048,576 |
| Capabilities | * [Thinking](/gemini-enterprise-agent-platform/models/thinking)     Supported * [System instructions](/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction)     Supported * [Structured output](/gemini-enterprise-agent-platform/models/capabilities/control-generated-output)     Supported * [Context caching](/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview)     Implicit context caching (in-memory), implicit context caching (durable)    Supported * [RAG Engine](/gemini-enterprise-agent-platform/build/rag-engine/rag-overview)      Supported * [Tuning](/gemini-enterprise-agent-platform/models/tuning)     Not supported * [Agentic video understanding](/gemini-enterprise-agent-platform/models/capabilities/video-understanding#agentic-video-processing)     Supported | |
| Tools | * [Grounding](/gemini-enterprise-agent-platform/models/grounding/overview)     Google Search, Google Maps, Agent Search, Parallel Web Search, Exa Web Search, Web Grounding for Enterprise    Supported * [Code execution](/gemini-enterprise-agent-platform/models/tools/code-execution)     Supported * [Function calling](/gemini-enterprise-agent-platform/models/tools/function-calling)     Supported * [URL context](/gemini-enterprise-agent-platform/models/url-context)     Supported * [Computer use](/gemini-enterprise-agent-platform/models/computer-use)     Supported | |
| APIs | * [GenerateContent API](/gemini-enterprise-agent-platform/reference/models/inference)     Supported * [Interactions API](/gemini-enterprise-agent-platform/models/capabilities/interactions)     Supported * [Gemini Live API](/gemini-enterprise-agent-platform/models/live-api)     Not supported * [Count Tokens API](/gemini-enterprise-agent-platform/models/capabilities/get-token-count)     Supported * [Chat Completions API](/gemini-enterprise-agent-platform/models/migrate/openai/overview)     Supported | |
| Consumption options | * [Provisioned Throughput](/gemini-enterprise-agent-platform/models/provisioned-throughput)     Supported * [Batch inference](/gemini-enterprise-agent-platform/models/capabilities/batch-inference)     Supported * [Pay-as-you-go](/gemini-enterprise-agent-platform/models/deploy/consumption-options)     Standard PayGo with Usage Tiers, Priority PayGo    Supported * [Deferred tier](/gemini-enterprise-agent-platform/models/deferred-tier)     Supported * [Fixed quota](/gemini-enterprise-agent-platform/models/quotas)     Not supported | |
| Input size limit | * GenerateContent API:   500 MiB compressed * Interactions API:   256 MiB compressed (synchronous or streaming); 9.75 MiB uncompressed (deferred, when background and store are true) | |
| Interactions API URI limit | Up to 100 distinct Cloud Storage (`gs://`) URIs per request across all modalities on the [Interactions API](/gemini-enterprise-agent-platform/models/capabilities/interactions), including URIs carried forward from earlier turns using `previous_interaction_id`. `generateContent` supports `gs://` URIs up to the per-modality model item limits (up to 6,500 combined multimodal files when including plain-text files). | |
| Technical specifications | **Image** photo | * Maximum images per prompt:   3,000 (images and documents combined) * Maximum inline part size (GenerateContent API):   256 MB * Maximum file size per file from Cloud Storage:   2 GiB minus 500 KiB * Maximum file size per file from public HTTP or HTTPS URLs:   15 MiB * Maximum file size per file for direct local uploads in the console:   7 MiB inline (up to 50 MiB staged to Cloud Storage) * Maximum file size per file for Google Drive imports in the console:   7 MB (10 MB total) * Default resolution tokens:   1,120 * Supported MIME types: `image/png`, `image/jpeg`, `image/webp`, `image/heic`, `image/heif` |
| **Text** description | * Maximum number of files per prompt:   3,000 documents (shared with images; up to 6,500 total files when including plain text) * Maximum number of pages per file:   3,000 * Maximum inline part size (GenerateContent API):   256 MB * Maximum file size per file from Cloud Storage:   2 GiB minus 500 KiB * Maximum file size per file from public HTTP or HTTPS URLs:   15 MiB * Maximum file size per file for direct local uploads in the console:   7 MiB inline (up to 50 MiB staged to Cloud Storage) * Maximum file size per file for Google Drive imports in the console:   7 MB (10 MB total) * Default resolution tokens:   560 * OCR for scanned PDFs:   Not used by default * Supported MIME types: `application/pdf`, `text/plain`, `application/msword`, `application/vnd.openxmlformats-officedocument.wordprocessingml.document`, `application/vnd.openxmlformats-officedocument.wordprocessingml.template`, `application/vnd.oasis.opendocument.text`, `application/vnd.ms-powerpoint`, `application/vnd.openxmlformats-officedocument.presentationml.presentation`, `application/vnd.oasis.opendocument.presentation`, `application/vnd.ms-excel`, `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`, `application/vnd.oasis.opendocument.spreadsheet` |
| **Video** videocam | * Maximum video length (with audio):   Approximately 45 minutes * Maximum video length (without audio):   Approximately 1 hour * Maximum number of videos per prompt:   10 * Maximum inline part size (GenerateContent API):   256 MB * Maximum file size per file from Cloud Storage:   2 GiB minus 500 KiB * Maximum file size per file from public HTTP or HTTPS URLs:   15 MiB * Default resolution tokens per frame:   70 * Supported MIME types: `video/x-flv`, `video/quicktime`, `video/mpeg`, `video/mpegs`, `video/mpg`, `video/mp4`, `video/webm`, `video/wmv`, `video/3gpp` |
| **Audio** mic | * Maximum audio length per prompt:   Approximately 8.4 hours, or up to 1 million tokens * Maximum number of audio files per prompt:   1,000 * Maximum inline part size (GenerateContent API):   256 MB * Maximum file size per file from Cloud Storage:   2 GiB minus 500 KiB * Maximum file size per file from public HTTP or HTTPS URLs:   15 MiB * Speech understanding for:   Audio summarization, transcription, and translation * Supported MIME types: `audio/x-aac`, `audio/flac`, `audio/mp3`, `audio/m4a`, `audio/mpeg`, `audio/mpga`, `audio/mp4`, `audio/ogg`, `audio/pcm`, `audio/wav`, `audio/webm` |
| **Parameter defaults** tune | * Temperature: 1.0 (fixed; custom values ignored) * topP: 0.95 (fixed; custom values ignored) * topK: 64 (fixed; custom values ignored) * candidateCount: 1 (fixed) |
| Supported regions | **[Model availability](/gemini-enterprise-agent-platform/resources/locations)** | * Global: `global` * Multi-region: `us`, `eu` |
| **[ML processing](/gemini-enterprise-agent-platform/resources/data-residency)** | * Multi-region: `us`, `eu` |
| **[Provisioned Throughput](/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models)** | * Global: `global` * Multi-region: `us`, `eu` |
| **[Standard PayGo](/gemini-enterprise-agent-platform/models/standard-paygo)** | * Global: `global` * Multi-region: `us`, `eu` |
| **[Priority PayGo](/gemini-enterprise-agent-platform/models/priority-paygo)** | * Global: `global` * Multi-region: `us`, `eu` |
| Knowledge cutoff date | March 2026 | |
| Versions | * `gemini-4-neon`  + Launch stage: GA + Release date: November 18, 2026 | |
| Security controls | **Online prediction** | * Data residency * CMEK * VPC-SC * AXT |
| **Batch inference** | * Data residency * CMEK * VPC-SC * AXT |
| **Context caching** | * Data residency * CMEK * VPC-SC * AXT |
| See [Security controls](/gemini-enterprise-agent-platform/models/security-controls) for more information. | |

.geap-model-button.pricing { display: none !important; }

## Gemini 4 Neon for cyber

Gemini 4 Neon for cyber is a version of
Gemini 4 Neon for defensive cybersecurity use cases, such as
vulnerability discovery, reverse engineering, exploit verification, and patch
generation. Gemini 4 Neon for cyber is a Google Frontier Cyber
Model subject to Section 31 of the [Service Specific
Terms](https://cloud.google.com/terms/service-terms) (for details, see [Abuse
monitoring](/gemini-enterprise-agent-platform/models/abuse-monitoring#google-frontier-models)).

Gemini 4 Neon for cyber is generally available on
Gemini Enterprise Agent Platform behind an allowlist. To request access, contact your Google
team or apply through the
[Fairwind Program](https://deepmind.google/fairwind-program/). Access to
earlier Gemini Cyber models (such as
Gemini 4 Carbon for cyber,
Gemini 4 Argon Cyber Permissive, or Gemini 3.8 Flash Cyber)
doesn't carry over; you must apply separately.

The following table shows how Gemini 4 Neon for cyber differs
from Gemini 4 Neon:

|  | Neon | 4 Neon for cyber |
| --- | --- | --- |
| Model ID | `gemini-4-neon` | `gemini-4-neon-cyber-permissive` |
| Access | Verified enterprise customers in select regions | Allowlist only ([Fairwind Program](https://deepmind.google/fairwind-program/)) |
| Default thinking level | `HIGH` (supports `LOW`, `MEDIUM`, `HIGH`, `XHIGH`) | `HIGH` (supports `LOW`, `MEDIUM`, `HIGH`, `XHIGH`) |
| Computer use | Supported | Supported |
| Supported regions | `global`, `us`, `eu` | `global`, `us`, `eu` |




Send feedback
