> [!NOTE]
> To see an example of video generation in Agent Platform,
> run the "Gemini Omni 1.2 Flash Video Generation" notebook in one of the following
> environments:
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fvision%2Fgetting-started%2Fgemini_omni_1_2_flash_video_gen.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb)

You can use Gemini Enterprise Agent Platform to generate videos, using either
Gemini Omni or Veo on Gemini Enterprise Agent Platform models in [Agent Platform Media
Studio](https://console.cloud.google.com/agent-platform/studio/media/video) or using
their respective APIs.

## Model versions

There are multiple video generation models that you can use. For more
information, see [Google models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt).

## Key features

Gemini Omni and Veo excel at a wide range of
visual and cinematic styles with the following capabilities:

- [Text to video](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-text.md.txt)

- [First frame image to video](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-an-image.md.txt)

- [First and last frames to video](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-first-and-last-frames.md.txt)

- [Generate videos from references](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-references.md.txt)

- [Extend videos](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/extend-videos.md.txt)

- [Edit videos](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/edit-videos.md.txt)

- [Upscale videos](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/upscale-videos.md.txt)

With `gemini-omni-1.2-flash`, you can generate or edit videos from 3 to
15 seconds in length at 360p, 720p, 1080p, or 4K resolution, specify
`generation_config.seed` for reproducible video outputs, and attach custom
metadata [labels](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/add-labels-to-api-calls.md.txt) (`labels`) to
organize requests and track billing costs.

For more information about writing effective text prompts for video generation,
see the [Video generation prompt guide](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide.md.txt) and [Veo best
practices](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice).

## Locations

For more information about where Google models are available, see
[Deployments and endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt).

## Responsible AI

Gemini Omni and Veo are designed with Google's
[AI Principles](https://ai.google/principles/) in mind. However, it's important
to understand how to test and deploy Google's models safely and responsibly. For
more information, see [Responsible AI for
Veo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/responsible-ai-and-usage-guidelines).