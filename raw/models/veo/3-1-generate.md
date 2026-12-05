Veo 3.1 is our latest line of video generation models. This page
documents the capabilities and features of Veo 3.1.

## 3.1 Generate


[Try in Agent Studio](https://console.cloud.google.com/agent-platform/studio/media/video)


[Pricing](https://cloud.google.com/model-garden/pricing)

| Model ID | `veo-3.1-generate-001` ||
| Modalities | Text Input only Image Input only Audio Not supported Video Output only ||
| Capabilities | - [Video generation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-text.md.txt) Text to video, image to video, from first and last frame Supported - [Extend videos](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/extend-videos.md.txt) Supported - [Use reference images](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-references.md.txt) Asset images Supported - [Sound generation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide.md.txt#audio) Supported - [Content Credentials (C2PA)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/content-credentials.md.txt) Supported ||
| Consumption options | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) Supported - [Batch inference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) Not supported - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) Not supported - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) Not supported - [Fixed quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) Supported ||
| Technical specifications | **Video** | - Video lengths: 4, 6, or 8 seconds; reference image to video only supports 8 seconds. - Maximum number of output videos per prompt: 4 - Image-to-video maximum input image size: 20 MB - Supported aspect ratios: 9:16, 16:9 - Supported input resolutions: 720p, 1080p - Supported output resolutions: 720p, 1080p, 4K - Supported framerates: 24 FPS - Supported MIME types: `video/mp4` |
| Prompt languages | - English ||
| Supported regions | **[Model availability](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)** | - United States: `us-central1` |
| Quotas | - **Regional online prediction requests per base model per minute per base model**: 50 tokens per minute ||
| Versions | - `veo-3.1-generate-001` - Launch stage: GA - Release date: November 17, 2025 - Retirement date^[†](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#retirement-date)^: May 4, 2027 or later ||
| Security controls | **Online prediction** | - Data residency - CMEK - VPC-SC - AXT |
| Security controls |
|---|---|---|
| See [Security controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) for more information. ||


^†^ Listed retirement dates refer to retirement of support in Gemini Enterprise Agent Platform. Models may
remain accessible through the Gemini API after these dates have passed. The
Gemini API is not a Google Cloud offering and is subject to its own terms of service.
For details, see the
[Gemini API documentation](https://ai.google.dev/).

## 3.1 Fast Generate


[Try in Agent Studio](https://console.cloud.google.com/agent-platform/studio/media/video)


[Pricing](https://cloud.google.com/model-garden/pricing)

| Model ID | `veo-3.1-fast-generate-001` ||
| Modalities | Text Input only Image Input only Audio Not supported Video Output only ||
| Capabilities | - [Video generation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-text.md.txt) Text to video, image to video, from first and last frame Supported - [Extend videos](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/extend-videos.md.txt) Supported - [Use reference images](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-references.md.txt) Asset images Supported - [Sound generation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide.md.txt#audio) Supported - [Content Credentials (C2PA)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/content-credentials.md.txt) Supported ||
| Consumption options | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) Supported - [Batch inference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) Not supported - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) Not supported - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) Not supported - [Fixed quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) Supported ||
| Technical specifications | **Video** | - Video lengths: 4, 6, or 8 seconds. - Maximum number of output videos per prompt: 4 - Image-to-video maximum input image size: 20 MB - Supported aspect ratios: 9:16, 16:9 - Supported input resolutions: 720p, 1080p - Supported output resolutions: 720p, 1080p - Supported framerates: 24 FPS - Supported MIME types: `video/mp4` |
| Prompt languages | - English ||
| Supported regions | **[Model availability](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)** | - United States: `us-central1` |
| Quotas | - **Regional online prediction requests per base model per minute per base model**: 50 tokens per minute ||
| Versions | - `veo-3.1-fast-generate-001` - Launch stage: GA - Release date: November 17, 2025 - Retirement date^[†](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#retirement-date)^: May 4, 2027 or later ||
| Security controls | **Online prediction** | - Data residency - CMEK - VPC-SC - AXT |
| Security controls |
|---|---|---|
| See [Security controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) for more information. ||


^†^ Listed retirement dates refer to retirement of support in Gemini Enterprise Agent Platform. Models may
remain accessible through the Gemini API after these dates have passed. The
Gemini API is not a Google Cloud offering and is subject to its own terms of service.
For details, see the
[Gemini API documentation](https://ai.google.dev/).

> [!WARNING]
> **Preview**
>
>
> This product or feature is a Generative AI Preview offering, subject to the
> "Pre-GA Offerings Terms" of the
> [Google Cloud Service Specific Terms](https://cloud.google.com/terms/service-terms). For this Generative AI Preview
> offering, Customers may elect to use it for production or commercial
> purposes, or disclose Generated Output to third-parties, and may process
> personal data as outlined in the
> [Cloud Data Processing Addendum](https://cloud.google.com/terms/data-processing-addendum), subject to the obligations and
> restrictions described in the agreement under which you access Google
> Cloud.

## 3.1 Lite Generate


[Try in Agent Studio](https://console.cloud.google.com/agent-platform/studio/media/video)


[Pricing](https://cloud.google.com/model-garden/pricing)

| Model ID | `veo-3.1-lite-generate-001` ||
| Modalities | Text Input only Image Not supported Audio Not supported Video Output only ||
| Capabilities | - [Video generation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-text.md.txt) Text to video, image to video, from first and last frame Supported - [Extend videos](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/extend-videos.md.txt) Supported - [Use reference images](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-references.md.txt) Not supported - [Sound generation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide.md.txt#audio) Supported - [Content Credentials (C2PA)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/content-credentials.md.txt) Supported ||
| Consumption options | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) Supported - [Batch inference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) Not supported - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) Not supported - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) Not supported - [Fixed quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) Supported ||
| Technical specifications | **Video** | - Video lengths: 4, 6, or 8 seconds. - Maximum number of output videos per prompt: 4 - Image-to-video maximum input image size: 20 MB - Supported aspect ratios: 9:16, 16:9 - Supported input resolutions: 720p, 1080p - Supported output resolutions: 720p, 1080p - Supported framerates: 24 FPS - Supported MIME types: `video/mp4` |
| Prompt languages | - English Preview feature ||
| Supported regions | **[Model availability](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)** | - United States: `us-central1` |
| Quotas | - **Regional online prediction requests per base model per minute per base model**: 50 tokens per minute ||
| Versions | - `veo-3.1-lite-generate-001` - Launch stage: Preview - Release date: April 2, 2026 ||
|---|---|---|


^†^ Listed retirement dates refer to retirement of support in Gemini Enterprise Agent Platform. Models may
remain accessible through the Gemini API after these dates have passed. The
Gemini API is not a Google Cloud offering and is subject to its own terms of service.
For details, see the
[Gemini API documentation](https://ai.google.dev/).

For Veo pricing information, see the
[Veo](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#veo)
section of the [Cost of building and deploying AI models in Agent Platform](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)
page.