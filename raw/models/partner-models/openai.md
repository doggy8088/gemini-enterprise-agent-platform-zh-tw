> [!NOTE]
>
> **Private Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1), and the
> [Additional Terms for Generative AI
> Preview Products](https://cloud.google.com/trustedtester/aitos).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

OpenAI partner models are available in Private Preview on
Gemini Enterprise Agent Platform. You can call these models through the OpenAI
Responses API.

## Request Private Preview access

To request Private Preview access to OpenAI partner models,
contact your Google Cloud account team. If your organization's policy restricts
model access, [allow the model in that
policy](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/control-model-access).

Before you enable a model, review the [terms](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai.md.txt#terms) for OpenAI
partner models.

## Terms

The following are the default terms for OpenAI partner models on
Agent Platform. Different terms might apply if you have a separate
agreement or a private offer.

- **OpenAI terms:** The [OpenAI Services Agreement - Google
  Cloud](https://terms-gcp.openai.chatgpt.site/) is the default agreement between you and OpenAI for the OpenAI partner models.
- **Google Cloud terms:** Your agreement with Google applies to your use of Agent Platform and other Google Cloud services. This agreement includes the Pre-GA terms that the notice at the top of this document describes.

## Available OpenAI models

Available OpenAI partner models on Gemini Enterprise Agent Platform include flagship
models across the Astra, Sol, Terra, and Luna families. These flagship models
share the following core capabilities:

- **1,050,000-token context window:** Supports up to 922,000 input tokens and 128,000 output tokens.
- **Multimodal input:** Accepts text and image inputs, and returns text outputs.
- **Configurable reasoning effort:** Controls the amount of reasoning tokens generated during inference.
- **Multi-region endpoints:** Supports both the global endpoint (`global`) and the US multi-region endpoint (`us`).
- **Long-context pricing tiers:** Requests that exceed 272,000 input tokens are billed under long-context pricing rates.

### Model families

OpenAI groups these models into four distinct families:

- **GPT Astra family:** Highest-capability partner models for complex multi-step reasoning, difficult engineering tasks, and long-horizon agent workflows.
- **GPT Sol family:** Flagship partner models built for autonomous coding, agentic tool orchestration, and complex analytical workloads.
- **GPT Terra family:** High-throughput, cost-balanced reasoning models built for general enterprise workloads and high-volume automation.
- **GPT Luna family:** Low-latency partner models optimized for fast interactive coding assistants and latency-sensitive enterprise workloads.

## GPT Astra models

[GPT 6.2 Astra](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/gpt-6-2-astra.md.txt) (`gpt-6.2-astra`) High-capability partner model from OpenAI (`gpt-6.2-astra`), built for demanding professional work such as complex coding and template-following deliverables. [GPT 6.0 Astra](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/gpt-6-astra.md.txt) (`gpt-6-astra`) Highest-capability partner model from OpenAI (`gpt-6-astra`), built for complex multi-step reasoning, difficult engineering tasks, and long-horizon agent workflows.

## GPT Sol models

[GPT 6.2 Sol](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/gpt-6-2-sol.md.txt) (`gpt-6.2-sol`) Fast, versatile partner model from OpenAI (`gpt-6.2-sol`), built for everyday professional work such as feature implementation, debugging, code review, and recurring workflows. [GPT 6.1 Sol](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/gpt-6-1-sol.md.txt) (`gpt-6.1-sol`) Flagship partner model from OpenAI (`gpt-6.1-sol`), built for autonomous coding, agentic tool orchestration, and complex analytical workloads.

## GPT Terra models

[GPT 6.1 Terra](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/gpt-6-1-terra.md.txt) (`gpt-6.1-terra`) High-throughput, cost-balanced reasoning model from OpenAI (`gpt-6.1-terra`), built for general enterprise workloads and high-volume automation.

## GPT Luna models

[GPT 6.0 Luna](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/gpt-6-luna.md.txt) (`gpt-6-luna`) Low-latency partner model from OpenAI (`gpt-6-luna`), optimized for fast interactive coding assistants and latency-sensitive enterprise workloads.

## Feature availability

OpenAI models on Agent Platform expose the OpenAI
Responses API while authenticating with Google Cloud Identity and Access Management
(IAM) and OAuth 2.0 credentials. During Private Preview, a
subset of hosted tools, endpoints, and features from the direct OpenAI
API isn't supported on Agent Platform. For a detailed capability
breakdown, see OpenAI's [Private Preview Feature
Availability](https://openai-gcp-preview-feature-guide.openai.chatgpt.site/)
guide.

| Feature or capability | Direct OpenAI API | Agent Platform (Private Preview) | Details |
| API requests and endpoints ||||
|---|---|---|---|
| Responses API | Supported | Supported | Available at `publishers/openai/v1/responses` on the `global` and `us` multi-region endpoints. See [Call Responses API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/responses.md.txt). |
| Streaming responses | Supported | Supported | Streams incremental text and tool events using server-sent events (SSE). |
| Chat Completions, Assistants, Decisions, and Sandbox APIs | Supported | Not supported | Only the Responses API is available in Private Preview. Chat Completions, Assistants, Decisions API, Sandbox API, and remote code execution sandboxes aren't supported. |
| Batch, background, and Realtime (WebSocket) APIs | Supported | Not supported | Asynchronous Batches, background mode, stream resume, input token counting, and the Realtime API (WebSocket connections) aren't supported. |
| Function calling and structured outputs | Supported | Supported | Supports client-side parallel and asynchronous function calling, JSON Schema structured outputs, and JSON mode. |
| Configurable reasoning effort | Supported | Supported | Supports reasoning effort levels and encrypted reasoning tokens across turns. |
| Reasoning summaries | Supported | Supported | Supports summaries of the model's reasoning. |
| Raw reasoning mode | Not supported | Not supported | Raw reasoning mode isn't supported. |
| Client-side tools and search | Supported | Supported | Supports client-side function calling, parallel tool calls, structured function arguments, custom tools, client-side tool search, client-run MCP, and client-side shell tools. |
| Hosted OpenAI tools and Web Search | Supported | Not supported | Hosted Web Search, File Search, Code Interpreter, Vector Stores, and remote MCP servers aren't supported. Tools run client-side. |
| Codex CLI and Codex Desktop App | Supported | Supported (API mode) | Runs locally on developer workstations against Agent Platform endpoints using Google Cloud OAuth credentials. Hosted Codex Cloud isn't supported. |
| Multimodal image and file inputs | Supported | Supported | Supports inline image inputs and direct PDF text extraction. |
| Conversation compaction | Supported | Supported | Supports the standalone `POST .../responses/compact` endpoint to compress conversation history into encrypted compaction items. |
| Prompt caching | Supported | Supported | Supports implicit and explicit prompt caching. See [Prompt caching](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai.md.txt#prompt-caching). |
| Flex mode | Supported | Not supported | OpenAI flex mode pricing and execution aren't supported. |
| Regional availability (APAC and EU) | Supported | Not supported | Only the `global` endpoint and the `us` multi-region endpoint are available in Private Preview. APAC, EU, and single-region endpoints aren't available. |
| Legacy, media, Cyber, and specialty models | Supported | Not supported | Only the GPT 6.0, 6.1, and 6.2 partner models listed on this page are supported. Legacy, image, voice and audio, Cyber, and other specialty models aren't supported. |
| Model Armor | Not applicable | Not supported | Model Armor safety filters aren't available for OpenAI partner models during Private Preview. |
| FedRAMP High | Not applicable | Not supported | FedRAMP High authorization isn't supported for OpenAI partner models during Private Preview. |

## Prompt caching

OpenAI implements prompt caching in the model, not in
Agent Platform. Prompt caching can reduce latency and cost when your
requests reuse the same prompt prefix.

OpenAI models on Agent Platform support the following types of
prompt caching:

- **Implicit caching:** The model automatically caches eligible prompt prefixes. You don't need to change your requests.
- **Explicit caching:** You add prompt-cache controls to your Responses API requests. These controls let you choose which parts of the prompt the model writes to the cache.

By default, a cache entry has a minimum lifetime of 30 minutes. The model might
keep a cache entry for longer. Tokens that the model writes to the cache or
reads from the cache are billed at rates that differ from the standard input
rate. For rates, see [Pricing](https://cloud.google.com/model-garden/partner-models/pricing).

For details about how prompt caching works, the request fields for explicit
caching, and how to structure your prompts, see the OpenAI [Prompt
caching](https://developers.openai.com/api/docs/guides/prompt-caching)
documentation.

## Data logging, data retention, and no human review

By default, Google Cloud logs and retains prompts and responses for up to
30 days for abuse monitoring. During Private Preview, neither Google nor
OpenAI conducts human review of customer prompts or responses.

- **Default 30-day safety retention inside Google Cloud:** OpenAI partner models on Agent Platform are designated as "Advanced AI" models under Google's [Advanced AI Safety
  Addendum](https://cloud.google.com/terms/advanced-ai-safety-addendum). Enabling these models requires one-time project consent in Model Garden. This consent permits Google Cloud to log prompts and responses for up to 30 days in Google-owned US storage solely to detect abuse and policy violations.
- **No human review during Private Preview:** During Private Preview, neither Google nor OpenAI uses human reviewers to assess customer prompts, file inputs, or model responses. Automated classifiers and safety systems evaluate requests within the serving boundary.
- **Zero model training:** Neither Google nor OpenAI uses customer prompts, inputs, or responses to train, fine-tune, or improve any AI/ML models.

For additional details, see
[Abuse monitoring](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt).

## Zero Data Retention (ZDR)

Each partner model provider may define its own scope, eligibility requirements,
and request and approval process for zero data retention. For more information,
see [Partner models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention.md.txt#partner-models).

Google doesn't define Zero Data Retention (ZDR) for OpenAI partner
models. For the OpenAI definition of ZDR, see [How OpenAI
defines ZDR](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai#zdr-definition).

ZDR applies only to OpenAI partner models in an approved
Google Cloud project. It doesn't apply to other models that you use in the same
project.

ZDR is configured at the Google Cloud project level and is off by default for all
OpenAI partner models on Agent Platform. Until ZDR is
approved and active for your project,
requests remain subject to 30-day abuse-monitoring logs under the [Advanced AI
Safety Addendum](https://cloud.google.com/terms/advanced-ai-safety-addendum). In
addition, enabling a model in Model Garden still presents the
Addendum consent prompt. After ZDR is active for your project,
Google Cloud doesn't apply the 30-day abuse-monitoring logging to requests
to OpenAI partner models in that project.

Existing direct OpenAI API ZDR approvals or setting `store: false` in
API requests don't configure ZDR on Agent Platform. Setting
`store: false` configures requests to be stateless, but doesn't grant or
guarantee ZDR. ZDR requires project-level approval from OpenAI and
confirmation during onboarding.

### How OpenAI defines ZDR

OpenAI describes how ZDR works in the following OpenAI
documents:

- [Data controls in the OpenAI
  platform](https://developers.openai.com/api/docs/guides/your-data#zero-data-retention): the OpenAI definition of ZDR and other data retention controls.
- [OpenAI on
  Google Cloud](https://developers.openai.com/api/docs/guides/google-cloud#data-retention): data retention for OpenAI models on Google Cloud.

### Request ZDR and verify activation

To enable ZDR for your Google Cloud projects, follow these steps:

1. Contact your Google Cloud account team and provide the Google Cloud project IDs and project numbers that you want covered by ZDR.
2. Your Google Cloud account team submits your request to OpenAI. OpenAI reviews and decides whether to approve ZDR for your organization and specified projects.
3. After OpenAI approves ZDR and issues confirmation, Google Cloud applies the ZDR configuration to your approved Google Cloud projects. This configuration distributes to all serving infrastructure within 24 hours.
4. After distribution completes, ZDR is active for the approved Google Cloud project. Verify that ZDR is active by checking for the **Zero Data
   Retention active** banner on the model page in Model Garden. The Advanced AI Safety Addendum consent prompt no longer appears when enabling the model.

See also [Agent Platform and zero data
retention](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention).

## What's next

- Learn how to use the [Responses
  API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/responses).
- Configure developer tools in [Connect OpenAI Codex to Google
  Cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/codex).
- Review [Abuse monitoring](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt) and [Zero data
  retention](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention).
- Compare features in OpenAI's [Private Preview Feature
  Availability](https://openai-gcp-preview-feature-guide.openai.chatgpt.site/) guide.
- Explore OpenAI's [OpenAI on Google
  Cloud](https://developers.openai.com/api/docs/guides/google-cloud) and [Connect Codex to Google Cloud Vertex
  AI](https://developers.openai.com/codex/enterprise/connect-to-vertex-ai) guides.