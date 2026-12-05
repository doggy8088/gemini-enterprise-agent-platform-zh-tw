Gemini 3 Pro Image (Nano Banana Pro), is
designed to tackle the most challenging image generation by incorporating
state-of-the-art reasoning capabilities. It's the best model for complex and
multi-turn image generation and editing, having improved accuracy and enhanced
image quality.


[Try in Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3-pro-image)
[View in Model Garden](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemini-3-pro-image)
[Deploy example app](https://console.cloud.google.com/agent-platform/studio/multimodal?suggestedPrompt=How+does+AI+work&deploy=true&model=gemini-3-pro-image)

[Pricing](https://cloud.google.com/model-garden/pricing)
Note: "Deploy example app" requires a Google Cloud project with billing and Agent Platform API enabled.

| Model ID | `gemini-3-pro-image` ||
| Modalities | Text Input and output Image Input and output Audio Not supported Video Not supported ||
| Token limits | Maximum input tokens | 65,536 |
| Token limits | Maximum output tokens | 32,768 |
| Capabilities | - [Thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) Supported - [System instructions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction.md.txt) Supported - [Structured output](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) Not supported - [Context caching](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) Implicit context caching (in-memory) Supported - [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt) Not supported - [Tuning](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt) Not supported - [Image generation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation.md.txt) Image generation, Image generation from video input Supported - [Edit images](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-edit-images.md.txt) Edit images, Multi-turn image editing Supported - [Interleaved images and text](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation.md.txt#interleaved-images) Supported - [Content Credentials (C2PA)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/content-credentials.md.txt) Supported - [Virtual try-on](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/generate-virtual-try-on-images.md.txt) Supported - [Person generation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/PersonGeneration.md.txt) Supported ||
| Tools | - [Grounding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt) Google Search, Web Grounding for Enterprise Supported - [Code execution](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt) Not supported - [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) Not supported - [URL context](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/url-context.md.txt) Not supported ||
| APIs | - [GenerateContent API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt) Supported - [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) Not supported - [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) Not supported - [Count Tokens API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count.md.txt) Supported - [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt) Not supported ||
| Consumption options | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) Supported - [Batch inference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) Supported - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) Standard PayGo, Flex PayGo, Priority PayGo Supported - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) Not supported - [Fixed quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) Not supported ||
| Input size limit | 500 MiB compressed ||
| Technical specifications | **Image** | - Maximum images per prompt: 14 - Maximum inline part size: 256 MB - Maximum file size per file from Cloud Storage: 2 GiB minus 500 KiB - Maximum file size per file from public HTTP or HTTPS URLs: 15 MiB - Maximum file size per file for direct local uploads in the console: 7 MiB inline (up to 50 MiB staged to Cloud Storage) - Maximum file size per file for Google Drive imports in the console: 7 MB (10 MB total) - Maximum number of output images per prompt: Limited to 32,768 output tokens - Supported aspect ratios: 1:1, 3:2, 2:3, 3:4, 1:4, 4:1, 4:3, 4:5, 5:4, 1:8, 8:1, 9:16, 16:9, 21:9 - Supported resolutions: 1K, 2K, 4K - Supported MIME types: `image/png`, `image/jpeg`, `image/webp`, `image/heic`, `image/heif` |
| Technical specifications |
| Technical specifications |
|---|---|---|
| **Text** | - Maximum number of files per prompt: As supported by the 65,536 token context window - Maximum number of pages per file: As supported by the 65,536 token context window - Maximum inline part size: 256 MB - Maximum file size per file from Cloud Storage: 2 GiB minus 500 KiB - Maximum file size per file from public HTTP or HTTPS URLs: 15 MiB - Maximum file size per file for direct local uploads in the console: 7 MiB inline (up to 50 MiB staged to Cloud Storage) - Maximum file size per file for Google Drive imports in the console: 7 MB (10 MB total) - Supported MIME types: `application/pdf`, `text/plain` |
| **Parameter defaults** | - Temperature: 0.0-2.0 (default 1.0) - topP: 0.0-1.0 (default 0.95) - candidateCount: 1 |
| **[Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt)** | - Global: `global` |
| **[Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)** | - Global: `global` |
| **[Priority PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt)** | - Global: `global` |
| **Batch inference** | - Data residency - CMEK - VPC-SC - AXT |
| **Context caching** | - Data residency - CMEK - VPC-SC - AXT |
| See [Security controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) for more information. ||


^†^ Listed retirement dates refer to retirement of support in Gemini Enterprise Agent Platform. Models may
remain accessible through the Gemini API after these dates have passed. The
Gemini API is not a Google Cloud offering and is subject to its own terms of service.
For details, see the
[Gemini API documentation](https://ai.google.dev/).

## Image generation specifications

Gemini 3 Pro Image consumes 560 tokens per input image.

Output image token consumption varies based on the generated image resolution:

| Output resolution | Approximate megapixels | Output image tokens |
|---|---|---|
| 1K | 1 | 1,120 |
| 2K | 4 | 1,120 |
| 4K | 16 | 2,000 |

> [!NOTE]
> **Note:** Additional charges apply for input and output tokens for other modalities, such as text and video. Refer to the [pricing page](https://cloud.google.com/model-garden/pricing) for the latest.

Prompts support up to 14 input images. When you pass images by using HTTP or
HTTPS URLs in the `Part.from_uri` method, requests are limited to a maximum of
10 image links. To include up to 14 images, pass images as Cloud Storage URIs
(`gs://`) or as inline data.

For more information about image generation using Gemini 3 Pro Image,
see [Generate and edit images with
Gemini](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation).

## Thinking

Gemini 3 Pro Image always uses thinking at the `HIGH` thinking level to
process prompts before generating final images. You can't turn off thinking or
lower the `thinking_level` on this model.

During the thinking process, the model generates intermediate text and image
thoughts, which are included in the response by default as `Part` objects
labeled with `thought: true`. To omit intermediate thought parts from the
response, set `include_thoughts` to `false` in `ThinkingConfig` (or
`includeThoughts` to `false` in REST).

To maintain context across multi-turn image editing requests, pass the
`thought_signature` values from previous responses back in later turns. For more
information, see [Thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt#image-generation-models) and
[Thought signatures](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/thought-signatures.md.txt#multi-turn-image-editing).