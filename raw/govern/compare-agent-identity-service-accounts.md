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
* [Agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents)

Send feedback

# Compare Agent Identity and service accounts Stay organized with collections Save and categorize content based on your preferences.



Traditional cloud workloads typically rely on
[service accounts](/iam/docs/service-account-overview) to
authenticate deterministic applications, batch jobs, and backend services.
Generative AI agents introduce distinct security and governance requirements
because they act like *digital workers* rather than static workloads.

An agent can plan, reason dynamically, execute multi-step workflows, and call
external tools either on its own authority or on behalf of human users. Reusing
shared, long-lived service account credentials for agents increases the risk of
credential exfiltration, over-permissioned workloads, and ambiguous audit
trails.

[Agent Identity](/iam/docs/agent-identity-overview) provisions a
dedicated, lifecycle-bound cryptographic identity for each agent. The following
table compares standard service accounts and agent identities:

| Characteristic | Service accounts | Agent identities (Agent Identity) |
| --- | --- | --- |
| Identity model | Shared workload identity that is often reused across multiple instances or microservices. | Unique, cryptographically attested [SPIFFE ID](/iam/docs/agent-identity-overview#spiffe-identity) provisioned for each deployed agent. |
| Workload role | Designed for deterministic backend services, background batch processing, and server-to-server APIs. | Designed for autonomous agents that perform reasoning, multi-turn conversations, and external tool execution. |
| Credential security | Relies on bearer tokens or downloadable, long-lived service account keys that can be intercepted or exfiltrated. | Uses ephemeral, certificate-bound tokens protected by Context-Aware Access policies for Google Cloud APIs and OpenID Connect (OIDC) ID tokens for external services, preventing token replay outside the trusted runtime environment. |
| Human user delegation | Frequently relies on [service account impersonation](/iam/docs/service-account-impersonation), which grants broad privileges and can obscure the initiating user in audit trails. | Uses explicit user-delegated authority through 3-legged OAuth (3LO) brokered by [Agent Identity auth manager](/iam/docs/auth-manager-overview). Avoids impersonation and preserves the user's identity. |
| Tool credential mediation | Applications manage API keys, client secrets, and third-party tokens directly within application code, environment variables, or secret vaults. | Agent Identity auth manager stores and brokers API keys and OAuth tokens, and [Agent Gateway](/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview) enforces outbound access policies, keeping raw secrets and refresh tokens out of the model runtime. |
| Auditability and governance | Audit logs record the service account as the principal, requiring manual correlation to determine which user or request initiated an action. | Audit logs record the agent's unique SPIFFE identity for autonomous actions and capture dual attribution for delegated actions, logging both the agent identity and the delegating user. |
| Access boundaries | Grants Identity and Access Management (IAM) roles to a shared service account across all workloads that attach or impersonate that account. | Enforces least privilege by granting IAM roles to each specific agent identity, integrated with Principal Access Boundary (PAB) policies and [Agent Registry](/agent-registry/overview). |

## What's next

* Learn more about the [Agent Identity overview](/gemini-enterprise-agent-platform/govern/agent-identity-overview).
* Learn more about the [identity delegation architecture](/gemini-enterprise-agent-platform/govern/identity-delegation-architecture).
* Learn more about [service accounts](/iam/docs/service-account-overview).
* Learn more about [Agent Gateway](/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview).




Send feedback
