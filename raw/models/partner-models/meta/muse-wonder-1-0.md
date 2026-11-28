> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

Muse Wonder from Meta is a high-capability reasoning model built
for complex software engineering and long-horizon agentic work. In multi-step
coding, autonomous agent, and computer-use workflows, it plans tasks, delegates
to sub-agents, calls tools in parallel, and recovers from errors. It accepts
text and image inputs with a 1M-token context window.

Requests on the global `/locations/global/publishers/meta/v1/responses` endpoint
pass the bare model ID `muse-wonder-1.0` in the `model`
field. For an example request, see
[Use Meta models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta.md.txt#use-meta-models).


[View model card in Model Garden](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/muse-wonder-1.0)

| Model ID | `meta/muse-wonder-1.0` ||
| Launch stage | Preview ||
| Supported inputs \& outputs | - Inputs: Text, Image - Outputs: Text ||
| Token limits | - Maximum input tokens: 1,048,576 ||
| Capabilities | - Supported - [Responses API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta.md.txt#use-meta-models) Preview feature - [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta.md.txt#use-meta-models) Preview feature - [Structured output](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta.md.txt#use-meta-models) Preview feature - [Reasoning](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta.md.txt#use-meta-models) Preview feature - Not supported - [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta.md.txt#use-meta-models) Preview feature - [Batch predictions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/batch-prediction.md.txt) Preview feature ||
| Usage types | - Supported - [Standard pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt) Preview feature - [Fixed quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) Preview feature - Not supported - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) Preview feature ||
| Versions | - `meta/muse-wonder-1.0` - **Launch stage:** Preview - **Release date:** November 9, 2026 ||
| Supported regions |
| Supported regions |
|---|---|---|
| Model availability | - Global - `global endpoint` |

## Inference parameters and limitations

Keep the following inference parameters and limitations in mind when sending
requests:

- **Reasoning effort:** Set `reasoning.effort` to `minimal`, `low`, `medium`, `high`, or `xhigh`. `max` isn't available on Google Cloud, and `none` isn't supported. Pricing is the same at every effort level.
- **Reasoning output:** Reasoning summaries aren't returned. Reasoning content is returned only in encrypted form for multi-turn replay.
- **Tool calling:** Supports built-in tool calling with parallel tool calls. `tool_choice` supports `auto` only (`none`, `required`, and named-function choices aren't supported).
- **Recommended sampling:** `temperature` `1.0`, `top_p` `1.0` (`top_k` disabled).
- **Known limitations:** Audio, video, and PDF inputs, chat completions, and stateful response storage (`store: true`) aren't supported. The model has limited visual and spatial reasoning, especially for 3D tasks. For the full capability list, see the table earlier on this page.
- **Usage restriction:** Muse Wonder isn't intended for use by individuals under the age of 18.

## What's next

- Send requests using [Use Meta models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta.md.txt#use-meta-models).
- View [Muse Wonder on Google Cloud Marketplace](https://console.cloud.google.com/marketplace/product/meta/muse-wonder-1-0).
- Read the [Muse Wonder model card](https://research.meta.ai/static/muse-wonder-model-card) and explore the [Meta Model API documentation](https://dev.meta.ai/docs).
- Review the [Meta Model API Terms of Service](https://dev.meta.ai/legal/terms-of-service) and [Acceptable Use Policy](https://dev.meta.ai/legal/acceptable-use-policy), which apply alongside the Google Cloud Marketplace Terms of Service.