OpenAI gpt-oss 120B is a 120B open-weight language model
released under the Apache
2.0 license. It is well-suited for reasoning and function calling use cases. The
model is optimized for deployment on consumer hardware.

The 120B model achieves near-parity with OpenAI o4-mini on core reasoning
benchmarks, while running on a single 80GB GPU.

## Managed API (MaaS) specifications


[Pricing](https://cloud.google.com/model-garden/partner-models/pricing)

| Model ID | `gpt-oss-120b-maas` ||
| Modalities | Text Input and output Image Not supported Audio Not supported Video Not supported ||
| Capabilities | - [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) Supported - [Structured output](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) Supported - [Thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/thinking.md.txt) Not supported ||
| Consumption options | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) Not supported - [Batch inference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) Supported - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) Standard PayGo Supported - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) Not supported - [Fixed quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) Not supported ||
| Supported regions | **[Model availability](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)** | - Global: `global` |
| Supported regions |
|---|---|---|
| **[ML processing](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt)** | - Multi-region: `us` |

## Deploy as a self-deployed model

To self-deploy the model, navigate to the [gpt-oss 120B model card](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss) in the Model Garden
console and click **Deploy model** . For more information about deploying and
using partner models, see [Deploy a partner model and make prediction
requests](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/use-models#deploy_a_partner_model_and_make_prediction_requests).