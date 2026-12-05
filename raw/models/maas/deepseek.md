DeepSeek models are available for use as managed APIs and
self-deployed models on Gemini Enterprise Agent Platform. You can stream your responses to
reduce the end-user latency perception. A streamed response uses *server-sent
events* (SSE) to incrementally stream the response.

## Managed DeepSeek models

> [!NOTE]
> **Note:** DeepSeek models are not Google products, and their availability in Gemini Enterprise Agent Platform is subject to the terms for "Separate Offerings" in the AI/ML Services section of the [Service Specific
> Terms](https://cloud.google.com/terms/service-terms), and separate terms found in the relevant model card.

DeepSeek models offer fully managed and serverless models as APIs. To
use a DeepSeek model on Agent Platform, send a request directly
to the Agent Platform API endpoint. When using DeepSeek models as a
managed API, there's no need to provision or manage infrastructure.

The following models are available from DeepSeek to use in
Gemini Enterprise Agent Platform. To access a DeepSeek model, go to its
Model Garden model card.

### DeepSeek-V4.1-Flash-1017


DeepSeek-V4.1-Flash-1017 is an update to DeepSeek-V4.1-Flash
with improved reasoning, coding, agentic, and visual performance and shorter
outputs. It accepts text and image input and has a context window of up to 1M
tokens.
[Go to DeepSeek-V4.1-Flash-1017 model card](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas)

### DeepSeek-V4.1-Flash


DeepSeek-V4.1-Flash is a multimodal Mixture-of-Experts (MoE) model from
DeepSeek built for agentic and coding tasks. It accepts text and image
input and has a context window of up to 1M tokens.
[Go to DeepSeek-V4.1-Flash model card](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-maas)

## Use DeepSeek models


For managed models, you can use curl commands to send requests to the
Gemini Enterprise Agent Platform endpoint using the following model names:

- For DeepSeek-V4.1-Flash-1017, use `deepseek-v4.1-flash-1017-maas`
- For DeepSeek-V4.1-Flash, use `deepseek-v4.1-flash-maas`


To learn how to make streaming and non-streaming calls to DeepSeek models, see
[Call open model APIs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis.md.txt).

To use a self-deployed Gemini Enterprise Agent Platform model:

1. Navigate to the [Model Garden console](https://console.cloud.google.com/agent-platform/model-garden).
2. Find the relevant Gemini Enterprise Agent Platform model.
3. Click **Enable** and complete the provided form to get the necessary commercial use licenses.


For more information about deploying and using partner models, see
[Deploy a partner model and make prediction requests](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/use-models.md.txt#deploy_a_partner_model_and_make_prediction_requests).

## DeepSeek model region availability


DeepSeek models are available in the following regions:

| Model | Regions |
|---|---|
| DeepSeek-V4.1-Flash-1017 | - `global` |
| DeepSeek-V4.1-Flash | - `global` |

## What's next


Learn how to [Call open model APIs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis.md.txt).