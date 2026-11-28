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

# DeepSeek-V4.1-Flash-1017 Stay organized with collections Save and categorize content based on your preferences.



DeepSeek-V4.1-Flash-1017 is a minor update to
[DeepSeek-V4.1-Flash](/gemini-enterprise-agent-platform/models/maas/deepseek/deepseek-v41-flash) from
DeepSeek. It uses the same multimodal Mixture-of-Experts (MoE)
architecture, accepts text and image input, and has a context window of up to 1M
tokens. DeepSeek reports improved results on reasoning, coding,
agentic, and visual benchmarks compared to DeepSeek-V4.1-Flash, along
with shorter outputs and faster task completion.

The `deepseek-v4.1-flash-1017-maas` endpoint is available until at
least December 31, 2026. Availability might be extended based on usage and
demand. For more information, see [Minimum availability for Preview
models](/gemini-enterprise-agent-platform/models/deprecations/open-models#minimum-availability).

## Managed API (MaaS) specifications

[View in Model Garden](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas)
[Pricing](https://cloud.google.com/model-garden/partner-models/pricing)

|  |  |  |
| --- | --- | --- |
| Model ID | `deepseek-v4.1-flash-1017-maas` | |
| Modalities | description  Text    Input and output    photo  Image    Input only    mic\_off  Audio    Not supported    videocam\_off  Video    Not supported | |
| Capabilities | * [Function calling](/gemini-enterprise-agent-platform/models/tools/function-calling)     Supported * [Structured output](/gemini-enterprise-agent-platform/models/capabilities/control-generated-output)     Supported * [Thinking](/gemini-enterprise-agent-platform/models/maas/capabilities/thinking)     Supported | |
| Consumption options | * [Provisioned Throughput](/gemini-enterprise-agent-platform/models/provisioned-throughput)     Not supported * [Batch inference](/gemini-enterprise-agent-platform/models/capabilities/batch-inference)     Not supported * [Pay-as-you-go](/gemini-enterprise-agent-platform/models/deploy/consumption-options)     Standard PayGo    Supported * [Deferred tier](/gemini-enterprise-agent-platform/models/deferred-tier)     Not supported * [Fixed quota](/gemini-enterprise-agent-platform/models/quotas)     Not supported | |
| Supported regions | **[Model availability](/gemini-enterprise-agent-platform/resources/locations)** | * Global: `global` |
| **[ML processing](/gemini-enterprise-agent-platform/resources/data-residency)** | * Global: `global` |
| Quotas | * **`global`**: 1,048,576 maximum output, 1,048,576 context length | |
| Versions | * `deepseek-v4.1-flash-1017-maas`  + Launch stage: Preview + Release date: November 16, 2026 | |

## Deploy as a self-deployed model

To self-deploy the model, go to the
[DeepSeek-V4.1-Flash-1017 model card](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1;publisherModelVersion=deepseek-v4.1-flash-1017) in the
Model Garden console and click **Deploy model**. For more information
about deploying open models, see [Deploy open models from
Model Garden](/gemini-enterprise-agent-platform/models/open-models/deploy-model-garden).

## What's next

* Before you use the model, [grant user access to open
  models](/gemini-enterprise-agent-platform/models/maas/grant-access-open-models).
* Learn how to [call MaaS APIs for open
  models](/gemini-enterprise-agent-platform/models/maas/call-open-model-apis).
* Learn how to use [function calling for open
  models](/gemini-enterprise-agent-platform/models/maas/capabilities/function-calling).
* Learn how to use [structured output for open
  models](/gemini-enterprise-agent-platform/models/maas/capabilities/structured-output).




Send feedback
