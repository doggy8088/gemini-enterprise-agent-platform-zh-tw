Gemini Enterprise Agent Platform provides a suite of advanced features for the Gemini
model family. To help you meet specific regulatory and architectural needs, we
distinguish between capabilities supported on standard regional endpoints and
those supported on jurisdictional multi-region endpoints.

## Which models are supported?

Model and capability availability support depends on the endpoint you use:

- **Standard regional endpoints** : For the complete list of models available on standard regional endpoints, see [Deployment and endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt).
- **Jurisdictional multi-region endpoints**: These are designed exclusively for the Gemini 3 family and future versions. Older models (like Gemini 2.5 and earlier) are not supported on these endpoints.
- **Global endpoints** : Most models are supported on global endpoints. For the complete list of models available on global endpoint, see [Deployment and
  endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations).

For more information on the different kinds of available endpoints, see
[Deployment and endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt).

## ML processing commitments

ML processing for Gemini models have the following per-capability
commitments:

- **Guaranteed support**: The capabilities listed in the following sections are guaranteed to have ML processing support within the specified regional or jurisdictional boundary.
- **Non-Listed capabilities**: If a capability is not explicitly listed, ML processing is not guaranteed to occur in a specific location.

For more information about ML processing in Agent Platform, see [Data residency](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt).

## Endpoint support

The following sections cover the endpoint support for the following model aspects:

- [Model availability](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/supported-capabilities.md.txt#model-availability)
- [Capabilities, consumption options, and features](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/supported-capabilities.md.txt#capabilities-and-features)
- [Known constraints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/supported-capabilities.md.txt#known-constraints)

### Model availability

Model availability covers whether or not a particular model can be used on a
specific kind of endpoint. The following table covers which model families are
supported for each type of endpoint. For per-model information, see
[Locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt).

In case of multi-region endpoints, for workloads requiring strictly
jurisdictional ML processing, you must use the Gemini 3 or newer
family. Models older than Gemini 3 are not supported on jurisdictional
multi-region endpoints and will continue to be served using standard regional
endpoints.

| Model family | Standard regional endpoints (US and EU) | Jurisdictional multi-region endpoints |
|---|---|---|
| Gemini 3.x (Pro and Flash) |   |   |
| Gemini 2 (all versions) |   |   |

### Capabilities, consumption options, and features

The following table covers the availability of different model capabilities
across locational endpoints and jurisdictional multi-region endpoints. If a
capability or feature is not explicitly listed as supported, localized ML
processing is not guaranteed.

| Capability, feature, or consumption option | Standard regional endpoints (outside US and EU) | Standard regional endpoints (US and EU) | Jurisdictional multi-region endpoints |
|---|---|---|---|
| Capabilities, tools, and features ||||
| [Chat completions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt) |   |   |   |
| [Code execution](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt) |   |   |   |
| [Controllable parameters](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/adjust-parameter-values.md.txt) |   |   |   |
| [Context caching](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) |   |   |   |
| [Count tokens](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/list-token.md.txt) |   |   |   |
| [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) |   |   |   |
| [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) |   |   |   |
| [Grounding with Agent Platform Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-vertex-ai-search.md.txt) |   |   |   |
| [Grounding with Google Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search.md.txt) |   |   |   |
| [Long context](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/long-context.md.txt) |   |   |   |
| [Model tuning](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt) |   |   |   |
| [RAG Engine on Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt) |   |   |   |
| [Structured output](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) |   |   |   |
| [System instructions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instructions.md.txt) |   |   |   |
| [Thinking budget](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) |   |   |   |
| [Thought summaries](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) |   |   |   |
| Consumption options ||||
| [Batch inference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/batch-prediction-api.md.txt) |   |   |   |
| [Standard PayGo (without usage tiers)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt) |   |   |   |
| [Standard PayGo with Usage Tiers](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt) |   |   |   |
| [Priority PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt) |   |   |   |
| [Flex PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt) |   |   |   |
| [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) |   |   |   |
| [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) |   |   |   |
| [Single Zone PT (SZPT)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/szpt.md.txt) |   | N/A | N/A |
| Platform features ||||
| [Private Google Access](https://docs.cloud.google.com/vpc/docs/configure-private-google-access.md.txt) |   |   |   |
| [Security controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) |   |   |   |
| [computer use](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt) |   |   |   |

For instructions on disabling unsupported capabilities in Gemini Enterprise Agent Platform,
see [organization policy constraints](https://docs.cloud.google.com/resource-manager/docs/organization-policy/overview).

### Known constraints

The following features are either out of scope or involve global infrastructure
that cannot be localized to a jurisdictional boundary:

- **UI console (Agent Studio)**: Not supported
- **Evaluation service (SxS)**: No plan

## What's next

- To improve model performance by customizing models, see [Tune
  models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning).
- To learn about regional data handling, see [Data residency](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt).
- To understand how to secure your generative AI applications, see [Security
  controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls).
- To discover and explore various models, see [Explore models in Gemini Enterprise Agent Platform Model Garden](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models.md.txt).