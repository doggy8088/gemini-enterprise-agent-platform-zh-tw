> [!NOTE]
> To see an example of context caching,
> run the "Intro to context caching" notebook in one of the following
> environments:
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/context-caching/intro_context_caching.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fcontext-caching%2Fintro_context_caching.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/context-caching/intro_context_caching.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/context-caching/intro_context_caching.ipynb)

Context caching helps reduce the cost and latency of requests to Gemini
that contain repeated content. Gemini Enterprise Agent Platform offers two types of caching:

- **Implicit caching**: Automatic caching enabled by default that provides cost savings when cache hits occur. Implicit caching includes in-memory caching and durable caching.
- **Explicit caching**: Manual caching enabled using the Agent Platform API, where you explicitly declare the content you want to cache and whether or not your prompts should refer to the cached content.

For both implicit and explicit caching, the [`cachedContentTokenCount`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GenerateContentResponse.md.txt)
field in your response's metadata indicates the number of tokens in the cached
part of your input.

## Caching storage costs

Unless cache write pricing applies (see the following note), you're billed for
the input tokens used to create an implicit or explicit cache at the standard
input token price. For explicit caching, there are also storage costs based on
how long caches are stored. There are no separate storage costs for implicit
caching. For more information, see [Agent Platform pricing](https://cloud.google.com/model-garden/pricing#context-caching).

> [!NOTE]
> **Note:** Starting on January 12, 2027, [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) and later models support cache control features with TTL configuration. You choose what to cache and how long cached content stays valid through TTL configuration. For these models, cache writes are billed at 1.25x the standard input token price by default, and longer retention costs more. For details, see [Pricing](https://cloud.google.com/model-garden/pricing#gemini-4).

## Implicit caching

All Google Cloud projects have implicit caching enabled by default. Implicit
caching provides a discount on cached tokens compared to standard input tokens.
The amount discounted depends on the model used:

- **Gemini 4 and later models**: 95% discount
- **Gemini 3 and Gemini 2.5 models**: 90% discount
- **Gemini 2 and earlier models**: 75% discount

When enabled, implicit cache hit cost savings are automatically passed on to
you.

Implicit caching stores prefixes in two storage tiers:

- **In-memory caching**: Cached prefixes are kept in memory. Memory capacity is limited, so prefixes are evicted as capacity is reclaimed.
- **Durable caching**: When a prefix is evicted from in-memory storage, it moves to durable storage instead of being discarded. A later request that reuses the prefix can still get a cache hit, which raises cache hit rates for workloads that reuse the same context over longer intervals.

Both tiers are enabled by default. A cached prefix expires no later than 24
hours after it's created, and most entries are evicted earlier. You can disable
durable caching and keep in-memory caching, or you can disable implicit caching
entirely. If you have data retention concerns, see [Zero data retention](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention.md.txt#controlling-data-caching),
which describes how cached data is handled and how to disable each tier.

To increase the likelihood of an implicit cache hit, do the following:

- Place large and common contents at the beginning of your prompt.
- Send requests with a similar prefix in a short amount of time.

### Supported models

Implicit caching is available on supported Gemini models, and
durable caching is available on a subset of those models.

#### In-memory caching

In-memory caching is supported when using the following models:

#### Click to expand supported models

- [Gemini Robotics ER 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2.md.txt) preview
- [Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt)
- [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber)
- [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)
- [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt)
- [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber)
- [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt)
- [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber)
- [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt)
- [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt)
- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt)
- [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt)
- [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview
- [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt)
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt)
- [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt)
- [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) preview
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

#### Durable caching

Durable caching is supported when using the following models:

#### Click to expand supported models

- [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber)
- [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)
- [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt)
- [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber)
- [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt)
- [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber)
- [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt)
- [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt)
- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)

Implicit caching also supports open models. For more information, see
[Agent Platform open models for
MaaS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/use-open-models#context-caching).

## Explicit caching

Explicit caching offers more control and ensures a discount on input tokens that
reference an existing context cache. The amount discounted depends on the model
used:

- **Gemini 3 and Gemini 2.5 models**: 90% discount
- **Gemini 2 and earlier models**: 75% discount

Using the Agent Platform API, you can perform the following tasks:

- [Create context caches](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-create.md.txt) and control them more effectively.
- [Use a context cache](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-use.md.txt) by referencing its contents in a prompt request with its resource name.
- [Update a context cache's expiration time (Time to Live, or TTL)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-update.md.txt) past the default 60 minutes.
- [Delete a context cache](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-delete.md.txt) when no longer needed.

You can also use the Agent Platform API to [retrieve information about a context
cache](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-getinfo).

Explicit caches interact with implicit caching, potentially leading to
additional caching beyond the specified contents when [creating a cache](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-create.md.txt). To
prevent cache data retention, disable implicit caching and avoid creating
explicit caches. For more information, see [Enable and disable caching](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention.md.txt#enabling-disabling-caching).

### Supported models

Explicit caching is supported when using the following models:

#### Click to expand supported models

- [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt)
- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt)
- [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt)
- [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) preview
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

## When to use context caching

Context caching is particularly well suited to scenarios where a substantial
initial context is referenced repeatedly by subsequent requests.

Cached context items, such as a large amount of text, an audio file, or a video
file, can be used in prompt requests to the Gemini API to
generate output. Requests that use the same cache in the prompt also include
text unique to each prompt. For example, each prompt request that composes a
chat conversation might include the same context cache that references a video
along with unique text that comprises each turn in the chat.

Consider using context caching for the following use cases:

- Chatbots with extensive system instructions
- Repetitive analysis of lengthy video files
- Recurring queries against large document sets
- Frequent code repository analysis or bug fixing

Implicit and explicit caching are supported with Provisioned Throughput in
[Preview](https://cloud.google.com/products#product-launch-stages). Refer to the [Provisioned Throughput guide](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/measure-provisioned-throughput.md.txt#context_caching) for more
details. Caches work across traffic types. For example, a cache created while
using Provisioned Throughput also works with pay-as-you-go
(PayGo).

## Availability

Context caching is available in regions where Generative AI on
Agent Platform is available. For more information, see [Generative AI on
Agent Platform locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations).

## Limits

Context caching adheres to the limits in the following table:

| Context caching limits ||
|---|---|
| Minimum cache token count for implicit and explicit caching | - **Gemini 3 (with exceptions) and Gemini 4 models (implicit caching only):** 4,096 tokens - **Gemini 3.0 Flash Preview, 3.1 Pro Preview, 3.7 Flash, and 3.8 Flash (implicit caching only):** 6,144 tokens - **Gemini 2 family models:** 2,048 tokens |
| Maximum size of content you can cache using a blob or text | 10 MB |
| Minimum time before a cache expires after it's created | 1 minute |
| Maximum time before a cache expires after it's created | There isn't a maximum cache duration |
| Maximum lifetime of an implicitly cached prefix | Up to 24 hours |

> [!IMPORTANT]
> **Important:** When caching objects that are stored in a Cloud Storage bucket, don't make changes to objects until the cached contents are expired or deleted. Updates to Cloud Storage objects can cause the associated cached contents to be unusable.

## Cache data isolation and security for agentic workloads

Google Cloud uses your project number to isolate cached data, and cached
content is never shared across projects.

To prevent cross-user data leakage in agentic workloads, scope cached prompt
data and outputs to each user session. When you run background agents or
multi-tenant proxies, align cache boundaries with end-user permissions so an
agent can't reuse cached credentials or data across users.

## VPC Service Controls support

Context caching supports VPC Service Controls, meaning your cache cannot be
exfiltrated beyond your service perimeter. If you use Cloud Storage to
build your cache, include your bucket in your service perimeter as well to
protect your cache content.

For more information, see [VPC Service Controls with Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt) in
the Agent Platform documentation.

## What's next

- Learn about [the Gemini API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models.md.txt).
- Learn how to [use multimodal prompts](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/design-multimodal-prompts.md.txt).