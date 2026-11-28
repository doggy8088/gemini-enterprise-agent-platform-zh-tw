You can use context caching for your fine-tuned Gemini models to improve performance and reduce costs for prompts that include large amounts of context. By caching frequently used context, you avoid re-sending large amounts of data with each request to your fine-tuned model.

The management operations (`Read`, `Update`, `Delete`) of the context cache for tuned Gemini models remain consistent with base models. Only cached content creation and inference require specific adjustment, which is detailed in the following sections.

## Prerequisites

**Fine-tuning a Gemini Model:** You need a deployed fine-tuned
Gemini model based on a supported base model (see [Context caching
overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview#supported_models)).
For details on how to fine-tune a Gemini model, see [Fine-tune a
Gemini model](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use).
To get the endpoint for your deployed tuned model, see [Deploy a tuned model](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/overview.md.txt#deploy_a_tuned_model).

Make sure that you have the following information:

- The ID and the version of the tuned Gemini model
- The endpoint resource name for the deployed fine-tuned model

## Supported versions

Fine-tuned Gemini models support implicit caching for specific versions. For a list of supported models and their capabilities, see [Google models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt).

Explicit caching is not supported for fine-tuned models.