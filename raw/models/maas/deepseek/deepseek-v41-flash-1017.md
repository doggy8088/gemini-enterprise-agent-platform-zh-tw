DeepSeek-V4.1-Flash-1017 is a minor update to
[DeepSeek-V4.1-Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/deepseek/deepseek-v41-flash.md.txt) from
DeepSeek. It uses the same multimodal Mixture-of-Experts (MoE)
architecture, accepts text and image input, and has a context window of up to 1M
tokens. DeepSeek reports improved results on reasoning, coding,
agentic, and visual benchmarks compared to DeepSeek-V4.1-Flash, along
with shorter outputs and faster task completion.

The `deepseek-v4.1-flash-1017-maas` endpoint is available until at
least December 31, 2026. Availability might be extended based on usage and
demand. For more information, see [Minimum availability for Preview
models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deprecations/open-models#minimum-availability).

## Managed API (MaaS) specifications


[View in Model Garden](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas)


[Pricing](https://cloud.google.com/model-garden/partner-models/pricing)

| Model ID | `deepseek-v4.1-flash-1017-maas` ||
| Modalities | Text Input and output Image Input only Audio Not supported Video Not supported ||
| Capabilities | - [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) Supported - [Structured output](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) Supported - [Thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/thinking.md.txt) Supported ||
| Consumption options | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) Not supported - [Batch inference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) Not supported - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) Standard PayGo Supported - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) Not supported - [Fixed quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) Not supported ||
| Supported regions | **[Model availability](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)** | - Global: `global` |
| Supported regions |
|---|---|---|
| **[ML processing](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt)** | - Global: `global` |

## Deploy as a self-deployed model

To self-deploy the model, go to the
[DeepSeek-V4.1-Flash-1017 model card](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1;publisherModelVersion=deepseek-v4.1-flash-1017) in the
Model Garden console and click **Deploy model** . For more information
about deploying open models, see [Deploy open models from
Model Garden](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-model-garden).

## What's next

- Before you use the model, [grant user access to open
  models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/grant-access-open-models).
- Learn how to [call MaaS APIs for open
  models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis).
- Learn how to use [function calling for open
  models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/function-calling).
- Learn how to use [structured output for open
  models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/structured-output).