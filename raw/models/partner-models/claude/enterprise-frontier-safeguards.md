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

# Enterprise Frontier Safeguards for Claude Stay organized with collections Save and categorize content based on your preferences.



**Preview
— Customer-managed storage and encryption**

This feature is
subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
[Service Specific
Terms](/terms/service-terms#1).
Pre-GA features are available "as is" and might have limited support.
For more information, see the
[launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

**Note:** Claude models aren't a Google product, and their availability on
Google Cloud is subject to the terms for "Separate Offerings" in the AI/ML
Services section of the
[Service Specific Terms](https://cloud.google.com/terms/service-terms). EFS
eligibility, approval, and program rules are governed by your applicable
agreement with Anthropic.

[Enterprise Frontier Safeguards](https://www.anthropic.com/news/enterprise-frontier-safeguards)
(EFS), built by Anthropic and tailored in collaboration with Google Cloud,
is for eligible enterprises. It combines data privacy and customer
infrastructure control with automated misuse detection on frontier Claude
models.

Google Cloud supports EFS for Google-managed Claude models in
Model Garden, keeping inference and your inputs and outputs within your
Google Cloud environment. For Anthropic-managed endpoints, see
[Use Claude models on Google Cloud (Anthropic managed)](/gemini-enterprise-agent-platform/models/partner-models/claude/anthropic-managed).

This document describes how EFS works, which Claude models are supported, and
how to enroll your Google Cloud projects.

## How EFS works on Google-managed Claude models

EFS applies the following controls to enrolled Google Cloud projects:

* **Project-level enrollment.** After your organization is approved, your
  Google Cloud projects are enrolled in EFS. For enrolled projects,
  you don't need to accept the
  [Advanced AI Safety Addendum](https://cloud.google.com/terms/advanced-ai-safety-addendum)
  or set the `dataSharingEnabledProvider` field for
  [request-response log sharing](/gemini-enterprise-agent-platform/models/capabilities/request-response-logging#share-requests-responses-with-maas-partners).
* **Zero data retention.** Neither Anthropic nor Google retains your data.
  With EFS ZDR, you bring your own storage and store your own data. Neither
  Anthropic nor Google keeps a copy of your inputs and outputs once they're
  written to your storage. You configure your own access policies and audit
  logging, and encrypt safety data with your own keys.
* **No operator human review.** Neither Anthropic nor Google personnel access
  your inputs and outputs. Only automated safety monitoring accesses this
  data.
* **Your data is never used for training.** Neither Google nor Anthropic
  trains models or classifiers on your inputs and outputs, whether or not you
  use EFS. Under EFS, inputs and outputs are used only for automated safety
  monitoring.
* **Safety Cases.** When automated safety monitoring finds a risk, it creates
  a Safety Case for you to review. You can read these cases from your
  Cloud Storage bucket and integrate them with security information and
  event management (SIEM) systems. Safety Cases don't include inputs and
  outputs.
* **Storage billing.** You can use Cloud Storage in your
  Google Cloud project for your storage. Google bills you for that
  storage as usual, including reads, writes, and key operations, plus any
  applicable network transfer.

### Safeguard options

Two options are available for enrolled Google Cloud projects:
**Legacy Zero data retention (ZDR)** and **EFS ZDR** (Preview). The following
table compares how these options handle data retention, encryption, and
governance:

| Aspect | Legacy ZDR | EFS ZDR (Preview) |
| --- | --- | --- |
| **Input and output retention** | Neither Google nor Anthropic retains inputs or outputs for abuse monitoring. See [Zero data retention](/gemini-enterprise-agent-platform/resources/zero-data-retention). | Neither Anthropic nor Google retains your data. You bring your own storage and store your own data. Inputs and outputs are deleted promptly after they're written to your own storage. You configure your own access policies and audit logging, and encrypt safety data with your own keys. |
| **Data storage and encryption** | None. | Inputs and outputs are stored in a bucket in your Google Cloud project and encrypted with customer-managed encryption keys (CMEK) in Cloud Key Management Service (Cloud KMS). |
| **Governance and auditability** | Runs within your Google Cloud project boundary without partner log-sharing egress. | Runs within your Google Cloud project boundary without partner log-sharing egress.  Governed by your Identity and Access Management (IAM) policies and VPC Service Controls perimeters. Operations appear in Cloud Audit Logs when Data Access audit logs are enabled, and you can revoke bucket or key access at any time. |
| **Setup** | Currently the default for all EFS-eligible customers. | Configured using the onboarding guide and Terraform module provided by your Google Cloud and Anthropic account teams. |
| **Availability and duration** | Available for current Claude models. For Covered Models (such as Claude Fable 5.2) and models accessed through the [Cyber Verification Program (CVP)](/gemini-enterprise-agent-platform/models/partner-models/claude/cyber-verification-program) only, available to eligible customers through June 30, 2027. The date doesn't apply to other current Claude models. | Available in Preview for current Claude Fable and Mythos models as an optional alternative to Legacy ZDR. When Legacy ZDR coverage ends for these models, you will need EFS ZDR to maintain zero data retention. |

## Supported models

EFS supports the following Claude model families on Google Cloud.
EFS-enrolled projects don't require the Advanced AI Safety Addendum or the
`dataSharingEnabledProvider` field.

* **Claude Mythos models:** All current versions.
* **Claude Fable models:** All current versions.

Future Claude models might require EFS ZDR rather than Legacy ZDR.

For platform data retention conditions, see
[Zero data retention](/gemini-enterprise-agent-platform/resources/zero-data-retention).

## Get started

Enrolled projects receive Legacy ZDR by default for current supported Claude
models through June 30, 2027. To get started with EFS, complete the following
steps:

1. Contact your Google Cloud account team with the Google Cloud
   project numbers that call Claude, or submit Anthropic's
   [Enterprise Frontier Safeguards form](https://claude.com/form/enterprise-frontier-safeguards).
   If you apply through Anthropic's form, your Anthropic or Google Cloud
   account team collects your Google Cloud project numbers after
   confirming your organization's eligibility.
2. Optional: To use customer-managed Cloud Storage buckets and
   Cloud KMS keys instead of Legacy ZDR, request the onboarding guide
   and Terraform module from your Google Cloud and Anthropic account
   teams. After Anthropic approves your organization, use the module to create
   the buckets and access grants. Verify your projects in Anthropic's
   verification portal, and enable customer-managed storage and keys using
   Anthropic's API.
3. After your account team confirms that your project is enrolled, in the
   Google Cloud console, go to the **Model Garden** page.

   [Go to Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
4. Enable the Claude models that you want to use, and then
   [send online prediction requests](/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude).
   You don't need to accept the Advanced AI Safety Addendum or set the
   `dataSharingEnabledProvider` field.

## Limitations

* **Online prediction only.** EFS controls apply to online prediction
  methods, such as `rawPredict` and `streamRawPredict`.
  [Batch predictions](/gemini-enterprise-agent-platform/models/partner-models/claude/batch) aren't supported
  with EFS controls during Preview.
* **Endpoints and VPC Service Controls.** Customer-managed storage applies only
  on the endpoints listed in your onboarding guide. If you use
  VPC Service Controls, the perimeter must allow the EFS service accounts.

## What's next

* [Request predictions with Claude
  models](/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude).
* Learn about the
  [Cyber Verification Program for Claude](/gemini-enterprise-agent-platform/models/partner-models/claude/cyber-verification-program).
* Read about [Abuse monitoring](/gemini-enterprise-agent-platform/models/abuse-monitoring).
* Read about [Zero data retention](/gemini-enterprise-agent-platform/resources/zero-data-retention).
* Read about [Safety classifiers for
  Claude](/gemini-enterprise-agent-platform/models/partner-models/claude/safety).




Send feedback
