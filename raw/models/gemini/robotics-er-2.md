> [!WARNING]
> **Preview**
>
>
> This feature is a Generative AI Preview offering, subject to the "Pre-GA
> Offerings Terms" of the
> [Service Specific Terms](https://docs.cloud.google.com/terms/service-terms#1) and the
> [Additional Terms for Generative AI Preview Products](https://cloud.google.com/terms/genai-preview-products). Pre-GA features
> are available "as is" and might have limited support. For more information,
> see the [launch
> stage descriptions](https://cloud.google.com/products/#product-launch-stages).
>
>
> For this Generative AI Preview offering, Customers may elect to use it for
> production or commercial purposes, or disclose Generated Output to
> third-parties, and may process personal data as outlined in the
> [Cloud Data Processing Addendum](https://cloud.google.com/terms/data-processing-addendum), subject to the obligations and
> restrictions described in the agreement under which you access Google
> Cloud.

<br />

Gemini Robotics ER 2 (`gemini-robotics-er-2-preview`) is a
*vision-language model* (VLM) available on Gemini Enterprise Agent Platform that delivers
precise reasoning about a robot's physical environment. Built on
Gemini 3.5 Flash, it specializes in embodied reasoning capabilities
such as spatial reasoning, pointing, instrument reading, robot video
understanding (including moment finding and progress classification), and
multi-step robot and tool orchestration.

For setup instructions, code samples, and capability guides, see the
[Gemini Robotics ER 2 overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er.md.txt).


[Try in Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal?mode=prompt&model=gemini-robotics-er-2-preview)
[View in Model Garden](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemini-robotics-er-2-preview-info)
[Deploy example app](https://console.cloud.google.com/agent-platform/studio/multimodal?mode=prompt&model=gemini-robotics-er-2-preview&deploy=true)
[Developer guide](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er.md.txt)
[Pricing](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#gemini-robotics)
Note: "Deploy example app" requires a Google Cloud project with billing and Agent Platform API enabled.

| Model ID | `gemini-robotics-er-2-preview` ||
| Modalities | Text Input and output Image Input only Audio Input only Video Input only ||
| Token limits | Input token limit | 131,072 |
| Token limits | Output token limit | 65,536 |
| Capabilities | - [Thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) Supported - [System instructions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction.md.txt) Supported - [Structured output](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) Supported - [Context caching](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) Implicit context caching (in-memory) Supported - [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt) Not supported - [Tuning](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt) Not supported - [Agentic video understanding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt#agentic-video-processing) Not supported ||
| Tools | - [Grounding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt) Google Search, Google Maps Supported - [Code execution](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt) Supported - [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) Supported - [URL context](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/url-context.md.txt) Supported - [Computer use](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt) Not supported ||
| APIs | - [GenerateContent API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt) Supported - [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) Not supported - [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) Not supported - [Count Tokens API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count.md.txt) Supported - [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt) Not supported ||
| Consumption options | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) Not supported - [Batch inference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) Not supported - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) Standard PayGo Supported - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) Not supported - [Fixed quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) Not supported ||
| Supported regions | **[Model availability](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)** | - Global: `global` |
| Supported regions |
|---|---|---|
| **[Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)** | - Global: `global` |