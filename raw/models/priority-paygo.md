Priority pay-as-you-go (Priority PayGo) is a consumption option
that provides more consistent performance than
Standard PayGo without the upfront commitment of
Provisioned Throughput.

When using Priority PayGo, you're charged per token usage at a higher
rate than Standard PayGo. For information about pricing, see the
[Gemini Enterprise Agent Platform pricing page](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing).

## When to use Priority PayGo

Priority PayGo is ideal for business critical workloads with
fluctuating or unpredictable traffic patterns. The following are example use
cases:

- Customer-facing virtual assistants
- Agentic workflows and cross-agent interactions
- Research simulations

## Supported models and locations

In general, Priority PayGo is supported on the `global`, `us`,
and `eu` endpoints. However, some models (such as Gemini 2.5 models) may not
support all three endpoints. Check the individual model pages linked from
[Google models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt) to see what endpoints are supported
when using Priority PayGo.

When you send Priority PayGo requests to a `us` or `eu`
multi-region endpoint, machine learning (ML) processing stays within that
endpoint's jurisdiction under the
[Data residency](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt#ml-processing)
commitment. This commitment also applies when:

- Requests are downgraded to Standard PayGo (`trafficType:
  ON_DEMAND`) because spare priority capacity isn't available in that multi-region.
- Provisioned Throughput spillover traffic is sent with the `X-Vertex-AI-LLM-Shared-Request-Type: priority` header.

For a list of features that support regional and multi-region ML processing, see
[Supported capabilities](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/supported-capabilities.md.txt).

The following models support Priority PayGo:

- [`gemini-4-neon`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)
- [`gemini-4-neon-cyber-permissive`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber)
- [`gemini-4-hydrogen`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt)
- [`gemini-4-carbon`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt)
- [`gemini-4-carbon-cyber-permissive`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber)
- [`gemini-4-argon`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt)
- [`gemini-4-argon-cyber-permissive`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber)
- [`gemini-3.8-flash-cyber`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt)
- [`gemini-3.8-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [`gemini-3.7-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt)
- [`gemini-3.6-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt)
- [`gemini-3.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [`gemini-3.1-flash-lite-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt)
- [`gemini-3-pro-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt)
- [`gemini-nano-banana-2.1`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt)
- [`gemini-3.1-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt)
- [`gemini-3.5-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [`gemini-3.1-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [`gemini-3.1-pro-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt)
- [`gemini-3-flash-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt)
- [`gemini-2.5-pro`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [`gemini-2.5-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)
- [`gemini-2.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)

## Use Priority PayGo

To send requests to the Gemini API using Priority PayGo,
you must include the `X-Vertex-AI-LLM-Shared-Request-Type` header in your
request. You can use Priority PayGo in two ways:

- Use Provisioned Throughput quota (if available) and spill over to Priority PayGo.

- Use only Priority PayGo.

The following samples use the `global` endpoint. To send your requests to a
multi-region endpoint instead, replace `global` with `us` or `eu`. For REST
requests, you must also replace the `aiplatform.googleapis.com` hostname with
`aiplatform.us.rep.googleapis.com` or `aiplatform.eu.rep.googleapis.com`. For
more information, see
[Multi-region endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#multi-region_endpoints).

### Use Priority PayGo while using Provisioned Throughput as default

To utilize any available Provisioned Throughput quota before using
Priority PayGo, include the header
`X-Vertex-AI-LLM-Shared-Request-Type: priority` in your requests, as shown in the
following samples.

### Python

#### Install

```
pip install --upgrade google-genai
```


To learn more, see the
[SDK reference documentation](https://googleapis.github.io/python-genai/).


Set environment variables to use the Google Gen AI SDK with Vertex AI:

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

Initialize your GenAI client to use Priority PayGo. After performing
this step, you won't need to make further adjustments to your code to interact
with the Gemini API using Priority PayGo on the same
client.

<br />

```python
from google import genai
from google.genai.types import HttpOptions
client = genai.Client(
  vertexai=True, project='your_project_id', location='global',
  http_options=HttpOptions(
    api_version="v1",
      headers={
        "X-Vertex-AI-LLM-Shared-Request-Type": "priority"
      },
  )
)
```

### REST


After you set up your environment, you can use REST to test a text prompt. The
following sample sends a request to the publisher model endpoint.

Before using any of the request data, make the following replacements:

<br />

- `PROJECT_ID`: Your [project ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers). .
- `MODEL_ID`: The model ID of the model for which you want to initialize Priority PayGo. For a list of models that support Priority PayGo, see [Model versions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt#supported-models).
- `PROMPT_TEXT`: The text instructions to include in the prompt. JSON.

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json; charset=utf-8" \
  -H "X-Vertex-AI-LLM-Shared-Request-Type: priority" \
  "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/MODEL_ID:generateContent" -d \
  $'{
      "contents": {
        "role": "model",
        "parts": { "text": "PROMPT_TEXT" }
    }
  }'
```

You should receive a JSON response similar to the following.

```bash
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "Response to sample request."
          }
        ]
      },
      "finishReason": "STOP"
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 3,
    "candidatesTokenCount": 900,
    "totalTokenCount": 1957,
    "trafficType": "ON_DEMAND_PRIORITY",
    "thoughtsTokenCount": 1054
  }
}
```

- Use the [`generateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/generateContent.md.txt) method to request that the response is returned after it's fully generated. To reduce the perception of latency to a human audience, stream the response as it's being generated by using the [`streamGenerateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md.txt) method.
- The multimodal model ID is located at the end of the URL before the method (for example, `gemini-3.5-flash`). This sample might support other models as well.

### Use only Priority PayGo

To use only Priority PayGo, include the headers
`X-Vertex-AI-LLM-Request-Type: shared` and
`X-Vertex-AI-LLM-Shared-Request-Type: priority` in your requests, as shown in the
following samples.

### Python

#### Install

```
pip install --upgrade google-genai
```


To learn more, see the
[SDK reference documentation](https://googleapis.github.io/python-genai/).


Set environment variables to use the Google Gen AI SDK with Vertex AI:

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

Initialize your GenAI client to use Priority PayGo. After performing
this step, you won't need to make further adjustments to your code to interact
with the Gemini API using Priority PayGo on the same
client.

<br />

```python
from google import genai
from google.genai.types import HttpOptions
client = genai.Client(
  vertexai=True, project='your_project_id', location='global',
  http_options=HttpOptions(
    api_version="v1",
      headers={
        "X-Vertex-AI-LLM-Request-Type": "shared",
        "X-Vertex-AI-LLM-Shared-Request-Type": "priority"
      },
  )
)
```

### REST

Before using any of the request data, make the following replacements:

<br />

- `PROJECT_ID`: Your [project ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers). .
- `MODEL_ID`: The model ID of the model for which you want to initialize Priority PayGo. For a list of models that support Priority PayGo, see [Model versions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt#supported-models).
- `PROMPT_TEXT`: The text instructions to include in the prompt. JSON.

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json; charset=utf-8" \
  -H "X-Vertex-AI-LLM-Request-Type: shared" \
  -H "X-Vertex-AI-LLM-Shared-Request-Type: priority" \
  "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/MODEL_ID:generateContent" -d \
  $'{
      "contents": {
        "role": "model",
        "parts": { "text": "PROMPT_TEXT" }
    }
  }'
```

You should receive a JSON response similar to the following.

```bash
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "Response to sample request."
          }
        ]
      },
      "finishReason": "STOP"
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 3,
    "candidatesTokenCount": 900,
    "totalTokenCount": 1957,
    "trafficType": "ON_DEMAND_PRIORITY",
    "thoughtsTokenCount": 1054
  }
}
```

- Use the [`generateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/generateContent.md.txt) method to request that the response is returned after it's fully generated. To reduce the perception of latency to a human audience, stream the response as it's being generated by using the [`streamGenerateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md.txt) method.
- The multimodal model ID is located at the end of the URL before the method (for example, `gemini-3.5-flash`). This sample might support other models as well.

## Verify Priority PayGo usage

You can verify whether a request utilized Priority PayGo from the
traffic type in the response, as shown in the following examples.


### Python

You can verify whether
Priority PayGo was utilized for a request from the `traffic_type`
field in the response. If your request was processed using
Priority PayGo, the `traffic_type` field is set to
`ON_DEMAND_PRIORITY`.

```python
sdk_http_response=HttpResponse(
  headers=<dict len=9>
) candidates=[Candidate(
  avg_logprobs=-0.539712212302468,
  content=Content(
    parts=[
      Part(
        text="""Response to sample request.
        """
      ),
    ],
    role='model'
  ),
  finish_reason=<FinishReason.STOP: 'STOP'>
)] create_time=datetime.datetime(2025, 12, 3, 20, 32, 55, 916498, tzinfo=TzInfo(0)) model_version='gemini-2.5-flash' prompt_feedback=None response_id='response_id' usage_metadata=GenerateContentResponseUsageMetadata(
  candidates_token_count=1408,
  candidates_tokens_details=[
    ModalityTokenCount(
      modality=<MediaModality.TEXT: 'TEXT'>,
      token_count=1408
    ),
  ],
  prompt_token_count=5,
  prompt_tokens_details=[
    ModalityTokenCount(
      modality=<MediaModality.TEXT: 'TEXT'>,
      token_count=5
    ),
  ],
  thoughts_token_count=1356,
  total_token_count=2769,
  traffic_type=<TrafficType.ON_DEMAND_PRIORITY: 'ON_DEMAND_PRIORITY'>
) automatic_function_calling_history=[] parsed=None
```

### REST

You can verify whether
Priority PayGo was utilized for a request from the `trafficType`
field in the response. If your request was processed using
Priority PayGo, the `trafficType` field is set to
`ON_DEMAND_PRIORITY`.

```json
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "Response to sample request."
          }
        ]
      },
      "finishReason": "STOP"
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 3,
    "candidatesTokenCount": 900,
    "totalTokenCount": 1957,
    "trafficType": "ON_DEMAND_PRIORITY",
    "thoughtsTokenCount": 1054
  }
}
```

<br />

## Throughput limits

Priority PayGo provides a baseline throughput limit at the
organization level for each model, measured in burndown-adjusted tokens per
minute (TPM):

- **Gemini Pro, Neon, Carbon, and Argon models**: 10,000,000 tokens per minute
- **Gemini Flash, Flash-Lite, and Hydrogen models**: 50,000,000 tokens per minute

These limits are available to your organization immediately. There's no ramp-up
period, and no need to build sustained usage before you can reach them. Similar
to [Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt#usage-tiers-and-throughput),
the throughput limit shown for a model family applies independently to each
model within that family.

These TPM limits measure *burndown-adjusted* tokens, not raw token counts.
Agent Platform calculates token usage with the same per-model
[burndown rates](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/measure-provisioned-throughput.md.txt#gsu-burndown-rate)
used by Provisioned Throughput:

- **Cached input tokens** : Reads from implicit or explicit [context caching](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) count at a discounted rate using the model's cache burndown rate. For example, with a 95% caching discount, each cached input token counts as 0.05 tokens toward your TPM limit. Cache hits let you process more raw input tokens within the same limit.
- **Output and multimodal tokens**: Output tokens, including thinking tokens, and non-text input tokens count using the model's burndown multipliers.

For exact per-model multipliers and caching discounts, see
[Supported models and burndown rates](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt).

Traffic above your limit isn't automatically downgraded. When capacity is
available, Agent Platform continues to serve that traffic at priority,
and it's billed at Priority PayGo rates. Requests are downgraded
to Standard PayGo only when there isn't spare capacity to serve
them at priority, and those requests are billed at
Standard PayGo rates.

You can verify whether a request was downgraded from the response. For
requests downgraded to Standard PayGo, the traffic type is set
to `ON_DEMAND`. For more information, see
[Verify Priority PayGo usage](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt#verify-usage).

To reduce the chance of a downgrade, smooth traffic across each minute rather
than sending sharp, second-level spikes. If your workload requires a higher
limit, contact your sales team. For workloads that need dedicated, assured
capacity, see
[Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt).

## What's next

- To learn more about Provisioned Throughput, see [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt).
- To learn about quotas and limits for Agent Platform, see [Gemini Enterprise Agent Platform quotas and limits](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt).
- To learn more about Google Cloud quotas and system limits, see the [Cloud Quotas documentation](https://docs.cloud.google.com/docs/quotas/overview.md.txt).