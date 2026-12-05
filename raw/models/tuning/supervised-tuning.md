> [!NOTE]
> To see an example of supervised fine tuning,
> run the "Supervised Fine Tuning with Gemini 2.0 Flash for Article Summarization" notebook in one of the following
> environments:
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/tuning/sft_gemini_summarization.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Ftuning%2Fsft_gemini_summarization.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/tuning/sft_gemini_summarization.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/tuning/sft_gemini_summarization.ipynb)

Supervised fine-tuning is a good option when you have a well-defined task with
available labeled data. It's particularly effective for domain-specific
applications where the language or content significantly differs from the data
the large model was originally trained on. You can tune
[text](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/text.md.txt),
[image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/image.md.txt),
[audio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/audio.md.txt),
[video](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/video.md.txt), and [document](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/document.md.txt) data types. You can also create
Gemini-based applications and agents that can interact with real-time
information and services like databases, customer relationship management
systems, and document repositories.

Supervised fine-tuning adapts model behavior with a labeled dataset. This process
adjusts the model's weights to minimize the difference between its predictions
and the actual labels. For example, it can improve model performance for the
following types of tasks:

- Classification
- Summarization
- Extractive question answering
- Chat

For a discussion of the top tuning use cases, check out the blog post [Hundreds
of organizations are fine-tuning Gemini models. Here's their favorite
use
cases](https://cloud.google.com/transform/top-five-gen-ai-tuning-use-cases-gemini-hundreds-of-orgs).

To learn more, see [When to use supervised fine-tuning for
Gemini](https://cloud.google.com/blog/products/ai-machine-learning/supervised-fine-tuning-for-gemini-llm?e=48754805).

## Supported models

The following Gemini models support supervised fine-tuning:

#### Click to expand supported models

- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

> [!IMPORTANT]
> **Important:** For models that support [thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt), set the thinking budget to `0` (for Gemini 2.5 and earlier models), the thinking level to `LOW` (for Gemini 3.8 Flash), or the thinking level to `MINIMAL` (for other Gemini 3 models). This can improve performance and reduce costs for tuned tasks. During supervised fine-tuning, the model adapts to the training data and omits the thinking process. As a result, the tuned model can perform tuned tasks effectively with little to no thinking budget. To tune multi-step reasoning capabilities with `HIGH` thinking level, use [reinforcement learning fine-tuning](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning.md.txt).

## Limitations

Supervised fine-tuning is not a Covered Service and is excluded from the SLO of
any Service Level Agreement.

> [!NOTE]
> **Note:** The global region does not support Customer-Managed Encryption Keys (CMEK) and does not support Data Residency Zones (DRZ). Tuned model artifacts (adapters) for global models are stored in the US region because Cloud Storage does not offer a global bucket location.

The following table shows the limitations on supervised fine-tuning datasets:

### Gemini 3.8 Flash

| Specification | Value |
|---|---|
| Maximum input and output tokens per training example | 131,072 |
| Maximum input and output serving tokens | Same as base Gemini model |
| Maximum number of examples in a validation dataset | 5000 examples or 30% of the number of training examples if there are more than 1000 validation examples |
| Maximum training dataset file size | 1GB for JSONL |
| Maximum training dataset size | 10M text-only examples or 300K multimodal examples |
| Adapter size | Supported values are 1, 2, 4, 8, and 16 |
| Supported endpoint for model tuning | `us` and `eu` multi-region endpoints only |
| Supported endpoint for tuned model serving | `us` and `eu` multi-region endpoints, and `global` |
| UI support | No |

### Gemini 3.5 Flash
Gemini 3.5 Flash-Lite

| Specification | Value |
|---|---|
| Maximum input and output tokens per training example | 131,072 |
| Maximum input and output serving tokens | Same as base Gemini model |
| Maximum number of examples in a validation dataset | 5000 examples or 30% of the number of training examples if there are more than 1000 validation examples |
| Maximum training dataset file size | 1GB for JSONL |
| Maximum training dataset size | 10M text-only examples or 300K multimodal examples |
| Adapter size | Supported values are 1, 2, 4, 8, and 16 |
| Supported endpoint for model tuning | `us` and `eu` multi-region endpoints only |
| Supported endpoint for tuned model serving | `us` and `eu` multi-region endpoints, and `global` |
| UI support | No |

### Gemini 3.1 Flash-Lite

| Specification | Value |
|---|---|
| Maximum input and output tokens per training example | 131,072 |
| Maximum input and output serving tokens | Same as base Gemini model |
| Maximum number of examples in a validation dataset | 5000 examples or 30% of the number of training examples if there are more than 1000 validation examples |
| Maximum training dataset file size | 1GB for JSONL |
| Maximum training dataset size | 10M text-only examples or 300K multimodal examples |
| Adapter size | Supported values are 1, 2, 4, 8, and 16 |
| Supported endpoint for model tuning | `us` and `eu` multi-region endpoints only |
| Supported endpoint for tuned model serving | `us` and `eu` multi-region endpoints, and `global` |
| UI support | No |

### Gemini 2.5 Flash
Gemini 2.5 Flash-Lite

| Specification | Value |
|---|---|
| Maximum input and output tokens per training example | 131,072 |
| Maximum input and output serving tokens | Same as base Gemini model |
| Maximum number of examples in a validation dataset | 5000 examples or 30% of the number of training examples if there are more than 1000 validation examples |
| Maximum training dataset file size | 1GB for JSONL |
| Maximum training dataset size | 10M text-only examples or 300K multimodal examples |
| Adapter size | Supported values are 1, 2, 4, 8, and 16 |

### Gemini 2.5 Pro

| Specification | Value |
|---|---|
| Maximum input and output tokens per training example | 131,072 |
| Maximum input and output serving tokens | Same as base Gemini model |
| Maximum number of examples in a validation dataset | 5000 examples or 30% of the number of training examples if there are more than 1000 validation examples |
| Maximum training dataset file size | 1GB for JSONL |
| Maximum training dataset size | 10M text-only examples or 300K multimodal examples |
| Adapter size | Supported values are 1, 2, 4, and 8 |

## Known issues

- Applying [controlled generation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) when submitting inference requests to tuned Gemini models can result in decreased model quality due to data misalignment during tuning and inference time. During tuning, controlled generation isn't applied, so the tuned model isn't able to handle controlled generation well at inference time. Supervised fine-tuning effectively customizes the model to generate structured output. Therefore you don't need to apply controlled generation when making inference requests on tuned models.

## Use cases for using supervised fine-tuning

Foundation models work well when the expected output or task can be clearly
and concisely defined in a prompt and the prompt consistently produces the
expected output. If you want a model to learn something niche or specific that
deviates from general patterns, then you might want to consider
tuning that model. For example, you can use model tuning to teach the model the
following:

- Specific structures or formats for generating output.
- Specific behaviors such as when to provide a terse or verbose output.
- Specific customized outputs for specific types of inputs.

The following examples are use cases that are difficult to capture with only
prompt instructions:

- **Classification**: The expected response is a specific word or phrase.

  |---|
  | **Prompt:** Classify the following text into one of the following classes: \[business, entertainment\]. Text: Diversify your investment portfolio **Response:** business |

  Tuning the model can help prevent the model from generating verbose responses.
- **Summarization**: The summary follows a specific format. For example, you
  might need to remove personally identifiable information (PII) in a chat
  summary.

  |---|
  | **Prompt:** Summarize: Jessica: That sounds great! See you in Times Square! Alexander: See you at 10! **Response:** #Person1 and #Person2 agree to meet at Times Square at 10:00 AM. |

  This formatting of replacing the names of the speakers with `#Person1` and
  `#Person2` is difficult to describe and the foundation model might not naturally
  produce such a response.
- **Extractive question answering**: The question is about a context and the
  answer is a substring of the context.

  |---|
  | **Prompt:** Context: There is evidence that there have been significant changes in Amazon rainforest vegetation over the last 21,000 years through the Last Glacial Maximum (LGM) and subsequent deglaciation. Question: What does LGM stand for? **Response:** Last Glacial Maximum |

  The response "Last Glacial Maximum" is a specific phrase from the context.
- **Chat**: You need to customize model response to follow a persona, role,
  or character.

  |---|
  | **Prompt:** User: What's the weather like today? **Response:** Assistant: As the virtual shopkeeper of Example Organization, I can only help you with the purchases and shipping. |

You can also tune a model in the following situations:

- Prompts are not producing the expected results consistently enough.
- The task is too complicated to define in a prompt. For example, you want the model to do behavior cloning for a behavior that's hard to articulate in a prompt.
- You have complex intuitions about a task that are difficult to formalize in a prompt.
- You want to reduce the context length by removing the few-shot examples.

## Configure a tuning job region

User data, such as the transformed dataset and the tuned model, is stored in the
tuning job region. During tuning, computation could be offloaded to other `US` or
`EU` regions for available accelerators. The offloading is transparent to users.

- If you use the Google Gen AI SDK, you can specify the region by setting
  the `GOOGLE_CLOUD_LOCATION` environment variable. For example:

  ```bash
  export GOOGLE_CLOUD_PROJECT=PROJECT_ID
  export GOOGLE_CLOUD_LOCATION=us # Use us-central1 for Gemini 2.5 and earlier models
  export GOOGLE_GENAI_USE_ENTERPRISE=True
  ```
- If you create a supervised fine-tuning job by sending a POST request using
  the
  [`tuningJobs.create`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs/create.md.txt)
  method, then you use the URL to specify the region where the tuning job
  runs. For example, in the following URL, you specify a region by
  replacing both instances of `TUNING_JOB_REGION` with the region
  where the job runs.

  ### Gemini 3 and later

  ```bash
  https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs
  ```

  ### Gemini 2.5 and earlier

  ```bash
  https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs
  ```
- If you use the [Google Cloud console](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt#create_a_text_model_supervised_tuning_job)
  (Gemini 2.5 and earlier models only), you can select the region name in the **Region**
  drop-down field on the **Model details** page. This is the same page
  where you select the base model and a tuned model name.

## Evaluating tuned models

You can evaluate tuned models in the following ways:

- **Tuning and validation metrics** : [Evaluate the tuned model](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt#evaluate-model) using [tuning and validation metrics](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt#tuning-metrics) after the tuning job completes.

- **Integrated evaluation with Gen AI evaluation service** (Preview): [Configure tuning jobs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt#create_a_text_model_supervised_tuning_job) to automatically run evaluations using the [Gen AI evaluation service](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt) during tuning. The following interfaces, models, and regions are supported for the tuning integration with Gen AI evaluation service:

  - **Supported interfaces**: Google Gen AI SDK and REST API.

  - **Supported models** : `gemini-2.5-pro`, `gemini-2.5-flash`, and `gemini-2.5-flash-lite`.

  - **Supported regions** : For a list of supported regions, see [Supported regions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt#supported-regions).

## Quota

Quota is enforced on the number of concurrent tuning jobs. Every project comes
with a default quota to run at least one tuning job. This is a global quota,
shared across all available regions and supported models. If you want to run more jobs concurrently, you need to [request additional quota](https://docs.cloud.google.com/docs/quota_detail/view_manage#requesting_higher_quota) for `Global concurrent tuning jobs`.

If you configure the [Gen AI evaluation service](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt) to run evaluations automatically during tuning, see the [Gen AI evaluation service quotas](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt#eval-quotas).

## Pricing

Pricing for Gemini supervised fine-tuning
can be found here: [Gemini Enterprise Agent Platform pricing](https://cloud.google.com/model-garden/pricing#model-tuning).

The number of training tokens is calculated by multiplying the number of tokens in your training dataset
by the number of epochs. After tuning, inference (prediction request) costs
for the tuned model still apply. Inference pricing is the same for each stable version of Gemini.
For more information, see
[Available Gemini stable model versions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions.md.txt#stable-versions-available).

If you configure the Gen AI evaluation service to run automatically during tuning, evaluations are charged as batch prediction jobs. For more information, see [Pricing](https://cloud.google.com/model-garden/pricing#prediction-prices).

## What's next

- Learn how to [tune a Gemini model by using supervised fine-tuning](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt).
- Learn about [reinforcement learning fine-tuning](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning.md.txt).
- Learn about [deploying a tuned Gemini model](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/overview.md.txt#deploy-a-tuned-model).