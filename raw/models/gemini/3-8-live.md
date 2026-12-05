Gemini 3.8 Live is a real-time conversational model for low-latency,
bidirectional voice and video interactions through the
[Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt). 3.8 Live supports
dynamic multilingual switching, affective dialogue, proactive audio, function
calling, and synchronized [Live Avatar](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-live-avatars.md.txt)
video synthesis.

You can configure speech output using any of the 30 prebuilt HD voices
(`prebuilt_voice_config`) or a per-session custom voice sample
(`replicated_voice_config`). For the list of supported voices and languages, see
[Configure language and voice](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-language-voice.md.txt#voices-supported).


[Try in Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal-live?model=gemini-3.8-live)


[Developer guide](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-3-8-live.md.txt)
[Pricing](https://cloud.google.com/model-garden/pricing)

| Model ID | `gemini-3.8-live` ||
| Modalities | Text Input and output Image Input only Audio Input and output Video Input and output ||
| Token limits | Maximum input tokens | 128K |
| Token limits | Maximum output tokens | 64K |
| Maximum concurrent sessions | [Concurrent session quotas](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt#concurrent-session-quotas) apply to Gemini Live API sessions and Live Avatar sessions. ||
| Capabilities | - [Thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) Not supported - [System instructions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction.md.txt) Supported - [Structured output](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) Not supported - [Context caching](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) Not supported - [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt) Not supported - [Tuning](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt) Not supported - [Agentic video understanding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt#agentic-video-processing) Not supported ||
| Tools | - [Grounding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt) Google Search, Web Grounding for Enterprise Supported - [Code execution](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt) Not supported - [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) Supported - [URL context](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/url-context.md.txt) Not supported - [Computer use](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt) Not supported ||
| APIs | - [GenerateContent API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt) Not supported - [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) Not supported - [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) Supported - [Count Tokens API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count.md.txt) Not supported - [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt) Not supported ||
| Consumption options | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) Supported - [Batch inference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) Not supported - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) Standard PayGo Supported - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) Not supported - [Fixed quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) Not supported ||
| Technical specifications | **Text** | - Supported MIME types: `text/plain` |
| Technical specifications |
| Technical specifications |
| Technical specifications |
|---|---|---|
| **Image** | - Standard input resolution: 768 x 768 - Minimum custom avatar reference image resolution: 704 x 1280 (portrait) or 1280 x 704 (landscape) - Supported MIME types: `image/png`, `image/jpeg`, `image/webp`, `image/heic`, `image/heif` |
| **Audio** | - Maximum number of audio files per prompt: 1-stream - Required audio input format: Raw 16-bit PCM audio at 16kHz, little-endian - Required audio output format: Raw 16-bit PCM audio at 24kHz, little-endian - Supported MIME types: `audio/x-aac`, `audio/flac`, `audio/mp3`, `audio/m4a`, `audio/mpeg`, `audio/mpga`, `audio/mp4`, `audio/ogg`, `audio/pcm`, `audio/wav`, `audio/webm`, `audio/mpa` |
| **Video** | - Standard input resolution: 768 x 768 (1 FPS) - Minimum Live Avatar output resolution: 704 x 1280 (portrait) or 1280 x 704 (landscape) at 24 FPS - Supported MIME types: `video/x-flv`, `video/quicktime`, `video/mpeg`, `video/mpegs`, `video/mpg`, `video/mp4`, `video/webm`, `video/wmv`, `video/3gpp` |
| **[ML processing](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt)** | - Multi-region: `us`, `eu` |
| **[Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt)** | - Multi-region: `us`, `eu` - United States: `us-central1` - Asia Pacific: `asia-south1` |
| **[Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)** | - Multi-region: `us`, `eu` - United States: `us-central1` - Asia Pacific: `asia-south1` |
| See [Security controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) for more information. ||


^†^ Listed retirement dates refer to retirement of support in Gemini Enterprise Agent Platform. Models may
remain accessible through the Gemini API after these dates have passed. The
Gemini API is not a Google Cloud offering and is subject to its own terms of service.
For details, see the
[Gemini API documentation](https://ai.google.dev/).

## Concurrent session quotas

When you use Gemini 3.8 Live (`gemini-3.8-live`),
concurrent session quotas apply to both Gemini Live API sessions and Live
Avatar sessions. Concurrent session quotas are checked when a session starts,
so these limits apply whether you use [Standard pay-as-you-go
(Standard PayGo)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo) or
[Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt).

To view the specific concurrent session limits for your project, do the
following:

1. In the Google Cloud console, go to the **Quotas and System Limits** page.

   [Go to Quotas and System Limits](https://console.cloud.google.com/iam-admin/quotas)
2. In the **Filter** field, enter `gemini-3.8-live` and press
   <kbd>Enter</kbd> to view the concurrent session limits for your project.