> [!NOTE]
> **Note:** OpenAI models are not a Google product, and its availability in Gemini Enterprise Agent Platform is subject to the terms for "Separate Offerings" in the AI/ML Services section of the [Service Specific
> Terms](https://cloud.google.com/terms/service-terms), and separate terms found in the relevant model card.

OpenAI models are available for use as managed APIs and self-deployed
models on Gemini Enterprise Agent Platform. You can stream your responses to reduce the
end-user latency perception. A streamed response uses *server-sent events* (SSE)
to incrementally stream the response.

### gpt-oss 120B


OpenAI gpt-oss 120B is a 120B open-weight language model
released under the Apache 2.0 license. It is well-suited for reasoning and
function calling use cases. The model is optimized for deployment on
consumer hardware.


The 120B model achieves near-parity with OpenAI o4-mini on core reasoning
benchmarks, while running on a single 80GB GPU.

<br />

[Go to the gpt-oss 120B model card](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas)

## Use OpenAI models


For managed models, you can use curl commands to send requests to the
Gemini Enterprise Agent Platform endpoint using the following model names:

- For gpt-oss 120B, use `gpt-oss-120b-maas`


To learn how to make streaming and non-streaming calls to OpenAI models, see
[Call open model APIs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis.md.txt).

To use a self-deployed Gemini Enterprise Agent Platform model:

1. Navigate to the [Model Garden console](https://console.cloud.google.com/agent-platform/model-garden).
2. Find the relevant Gemini Enterprise Agent Platform model.
3. Click **Enable** and complete the provided form to get the necessary commercial use licenses.


For more information about deploying and using partner models, see
[Deploy a partner model and make prediction requests](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/use-models.md.txt#deploy_a_partner_model_and_make_prediction_requests).

## OpenAI model region availability


OpenAI models are available in the following regions:

| Model | Regions |
|---|---|
| gpt-oss 120B | - `global` |

## What's next


Learn how to [Call open model APIs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis.md.txt).