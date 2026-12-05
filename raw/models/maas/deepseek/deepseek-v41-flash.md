DeepSeek-V4.1-Flash is a multimodal Mixture-of-Experts (MoE) model from
DeepSeek built for agentic and coding tasks. It accepts text and image
input and has a context window of up to 1M tokens. It activates 8B of its 552B
backbone parameters per token during prefill, which keeps input-heavy agentic
workloads cost-efficient.

The `deepseek-v4.1-flash-maas` endpoint is available until at least
November 28, 2026. Availability might be extended based on usage and demand.
For more information, see [Minimum availability for Preview
models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deprecations/open-models#minimum-availability).

## Managed API (MaaS) specifications


[Pricing](https://cloud.google.com/model-garden/partner-models/pricing)

| Model ID | `deepseek-v4.1-flash-maas` ||
| Modalities | Text Input and output Image Input only Audio Not supported Video Not supported ||
| Capabilities | - [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) Supported - [Structured output](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) Supported - [Thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/thinking.md.txt) Supported ||
| Consumption options | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) Not supported - [Batch inference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) Not supported - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) Standard PayGo Supported - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) Not supported - [Fixed quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) Not supported ||
| Supported regions | **[Model availability](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)** | - Global: `global` |
| Supported regions |
|---|---|---|
| **[ML processing](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt)** | - Global: `global` |

## Deploy as a self-deployed model

To self-deploy the model, navigate to the [DeepSeek-V4.1-Flash model card](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1) in the Model Garden
console and click **Deploy model** . For more information about deploying and
using partner models, see [Deploy a partner model and make prediction
requests](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/use-models#deploy_a_partner_model_and_make_prediction_requests).