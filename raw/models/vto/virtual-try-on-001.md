The Virtual Try-On model (`virtual-try-on-001`) lets you generate virtual try-on
images from an image of a person and product photos that you provide.


[Try in Agent Studio](https://console.cloud.google.com/agent-platform/studio/media/generate;tab=image)


[Pricing](https://cloud.google.com/model-garden/pricing)

| Model ID | `virtual-try-on-001` ||
| Modalities | Text Not supported Image Input and output Audio Not supported Video Not supported ||
| Capabilities | - [Thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) Not supported - [System instructions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction.md.txt) Not supported - [Structured output](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) Not supported - [Context caching](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) Not supported - [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt) Not supported - [Tuning](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt) Not supported - [Virtual try-on](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/generate-virtual-try-on-images.md.txt) Supported - [Content Credentials (C2PA)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/content-credentials.md.txt) Supported - [Person generation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/PersonGeneration.md.txt) Supported ||
| APIs | - [GenerateContent API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt) Supported - [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) Not supported - [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) Not supported - [Count Tokens API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count.md.txt) Not supported - [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt) Not supported ||
| Consumption options | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) Supported - [Batch inference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) Not supported - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) Standard PayGo Supported - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) Not supported - [Fixed quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) Not supported ||
| Technical specifications | **Image** | - Maximum images per prompt: 2 - Maximum file size per file for inline data or direct uploads through the console: 7 MB - Maximum number of output images per prompt: 4 - Supported aspect ratios: Same as input image - Supported resolutions: Same as input image - Supported MIME types: `image/png`, `image/jpeg` |
| Technical specifications |
|---|---|---|
| **Parameter defaults** | - candidateCount: 1-4 |
| **[Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)** | - United States: `us-central1`, `us-east1`, `us-east4`, `us-east5`, `us-south1`, `us-west1`, `us-west4` - Canada: `northamerica-northeast1` - Europe: `europe-west1`, `europe-west4`, `europe-west8`, `europe-west9`, `europe-southwest1`, `europe-north1` - Asia Pacific: `asia-northeast1`, `asia-southeast1` - Middle East: `me-central1` |
| **[Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt)** | - United States: `us-central1`, `us-east1`, `us-east4`, `us-east5`, `us-south1`, `us-west1`, `us-west4` - Canada: `northamerica-northeast1` - Europe: `europe-west1`, `europe-west4`, `europe-west8`, `europe-west9`, `europe-southwest1`, `europe-north1` - Asia Pacific: `asia-northeast1`, `asia-southeast1` - Middle East: `me-central1` |


^†^ Listed retirement dates refer to retirement of support in Gemini Enterprise Agent Platform. Models may
remain accessible through the Gemini API after these dates have passed. The
Gemini API is not a Google Cloud offering and is subject to its own terms of service.
For details, see the
[Gemini API documentation](https://ai.google.dev/).