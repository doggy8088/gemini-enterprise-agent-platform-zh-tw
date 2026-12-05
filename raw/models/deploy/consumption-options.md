Gemini Enterprise Agent Platform offers multiple options for getting and using compute resources
when using generative models. These *consumption options* are designed to meet
the needs of any workload, from initial prototyping to production deployments.
Selecting the right option is critical for balancing performance, reliability,
and cost.

This guide details the available consumption options, helps you map them to your
specific workload requirements, and provides strategies for optimizing latency,
availability, and cost.

## Consumption options

Gemini Enterprise Agent Platform provides six consumption options tailored to different traffic
patterns and business needs:

| Consumption option || Description | Ideal for | Pricing |
|---|---|---|---|---|
| [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) || Provides guaranteed throughput for a commitment period | Critical, steady-state, always-on workloads where an SLA is needed | Commitment-based (available in 1-week, 1-month, 3-month, and 1-year plans) |
| PayGo | [Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt) | Flexible, pay-per-use option with no upfront commitment. Spend-based [usage tiers](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt#usage-tiers-and-throughput) apply only to the `global` endpoint; `us` and `eu` multi-region endpoints and single-region endpoints operate without usage tiers. | Default option for everyday use cases with flexibility for variable traffic demand | Per-token (standard rate) |
| PayGo | [Priority](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt) | Delivers higher reliability through priority processing while maintaining PayGo flexibility | Important workloads that require higher reliability and limits than Standard PayGo | Per-token (premium rate) |
| PayGo | [Flex](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/flex-paygo.md.txt) | Cost-effective option for latency-tolerant workloads | Tasks that can tolerate slower response times and higher throttling in exchange for lower pricing | Per-token (discounted rate) |
| [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) || Stateful, asynchronous execution on the Interactions API | Multi-turn custom and third-party agent loops that tolerate up to a 24-hour turnaround | Per-token (discounted rate) |
| [Batch inference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) || Cost-optimized for high-volume, asynchronous processing | Large-scale jobs where results are needed within a longer timeframe | Per-token (discounted rate) |

For information on pricing, see the [pricing
page](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing).

## Choose the right option for your workload

The following sections provide guidance on selecting the most suitable consumption option based on your workload's specific requirements and characteristics.

### Latency-sensitive workloads

Organizations often have to make tradeoffs between reliability and cost while
choosing the right consumption models. While [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) offers the highest reliability, it
can cause underutilization if your traffic has spikes. Similarly, PayGo might
offer the maximum flexibility but cannot guarantee a quality of service. The
following section describes how to best combine these mechanisms to achieve the
optimal outcome:

1. **Cover baseline traffic with Provisioned Throughput.** This improves utilization of your reserved capacity, making it economical while providing guaranteed reliability for the core of your traffic. To achieve this, do the following:
   - Analyze your minute- or second-level traffic patterns.
   - Determine the amount of traffic to be covered by Provisioned Throughput. It should cover your highest priority traffic.
2. **Manage spillover traffic with Standard pay-as-you-go or Priority pay-as-you-go** : By default, traffic that exceeds your Provisioned Throughput baseline (called *spillover traffic* ) is handled by [Standard pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt). If you observe higher variance in performance for requests above the TPM limit, you can mitigate that variance through [optimization](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt#optimization-strategies). [Priority PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt) gives you the option to achieve reliable performance at a premium price, subject to the ramp limit.

### Asynchronous, high-volume workloads

If you have a large backlog of requests (for example, if you have millions of
documents to summarize), and immediate latency is not a concern, you should
submit a [batch job](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) by formulating requests into a
JSON file or spreadsheet. This is useful for use cases like image labeling, bulk
document processing, or sentiment analysis on historical data.

This is the most cost-effective option for high-volume inference.

### Latency-tolerant, cost-sensitive workloads

If you need to process requests where the application can wait for a response
but cost reduction is a priority, you should use [Flex pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/flex-paygo.md.txt). Flex PayGo offers reduced per-token pricing for
requests that don't require immediate execution. This option is useful for use
cases such as offline analysis, data annotation, product catalog building, or
translation.

### Asynchronous, multi-turn agentic workloads

Choose the [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) when custom or
third-party agents run multi-step workflows that tolerate up to 24 hours
of turnaround time. Unlike batch inference, this tier doesn't require input
files, and it supports `previous_interaction_id` state chaining on the
[Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt). Unlike
Flex PayGo, it supports Gemini 4 models. For
billing details, see [Pricing and billing](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt#pricing).

## Optimization strategies

Once you have selected your consumption model, use the following strategies to
further optimize for latency, availability, and cost.

### Latency

When you build interactive applications, latency plays a crucial role in the user
experience. *Latency* refers to the time it takes for a model to process your
input prompt and generate a corresponding output response. When examining
latency with a model, consider the following:

- *Time to first token (TTFT)*: The time it takes for the model to produce the first token of the response after receiving the prompt. TTFT is particularly relevant for streaming applications, where providing immediate feedback is crucial.
- *Time to last token (TTLT)*: The overall time the model takes to process the prompt and generate the response.

To optimize for latency:

- **Select the right model for your use case** : Gemini Enterprise Agent Platform provides a diverse range of models with varying capabilities and performance characteristics. Carefully evaluate your requirements regarding speed and output quality to choose the model that best aligns with your use case. For a list of available models, see [Gemini Enterprise Agent Platform Model Garden](https://console.cloud.google.com/agent-platform/model-garden).
- **Reduce prompt size**: Craft clear and concise prompts that effectively convey your intent without unnecessary details or redundancy. Shorter prompts reduce your time to first token.
- **Limit output tokens** :
  - Use system instructions to control the length of the response. Instruct the model to provide concise answers or limit the output to a specific number of sentences or paragraphs. This strategy can reduce your time to last token.
  - Restrict output by setting a limit. Use the `max_output_tokens` parameter to set a maximum limit on the length of the generated response, preventing overly long output. Latency is directly proportional to the number of tokens generated; generating fewer tokens results in faster responses. However, be cautious as this might cut off responses mid-sentence.
- **Use Provisioned Throughput**: For the most consistent performance, use Provisioned Throughput. This eliminates the variability caused by "cold starts" or queuing that can occasionally occur in PayGo models during high traffic.
- **Limit the thinking budget** : If you're using a model that supports [Thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt), you can reduce the latency by reducing the [thinking
  budget](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking#budget). By limiting the internal reasoning tokens that the model generates before answering, you reduce the overall processing time. However, you must ensure the budget remains sufficient for the complexity of the task to avoid degrading answer quality.
- **Use streaming for your responses** : [Streaming](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md.txt) enhances perceived responsiveness and creates a more interactive user experience. With streaming, the model starts sending its response before it generates the complete output. This enables real-time processing of the output, so you can immediately update your user interface and perform other concurrent tasks.

### Availability

To optimize for availability:

- **Implement retry logic**: Implement exponential backoff for 429 errors, particularly when using Standard PayGo.
- **Use a hybrid implementation** : As detailed in [Choose the right option for your workload](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt#hybrid-strategy), don't rely solely on PayGo for critical production apps. Combining Provisioned Throughput and PayGo provides the highest assurance against resource exhaustion (429 errors).
- **Manage your Provisioned Throughput quota** : Regularly monitor your TPM consumption and increase PT GSUs before anticipated traffic events (such as product launches). You can use an [alert policy](https://docs.cloud.google.com/monitoring/alerts.md.txt) to automate monitoring.
- **Use the global endpoint** : Use the [global endpoint](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#global-endpoint) to access Google's global capacity pool and minimize throttling from regional capacity constraints. Spend-based [Standard PayGo usage tiers](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt#usage-tiers-and-throughput) also apply only to the `global` endpoint.
- **Smooth your traffic to reduce spikes whenever possible**: Higher PayGo traffic rates (TPM) tend to be associated with higher throttling rates.
- **Shift traffic to off-peak hours**: Model usage in aggregate generally follows a diurnal pattern. Time-shifting your workload to off-peak hours or weekends can significantly improve availability.

### Cost

To optimize for cost:

- **Right-size your Provisioned Throughput**: You generally don't need to provision PT to cover peak demand. Provisioning for peak demand reduces overall utilization and drives up costs. Aim to cover a specific percentile of your traffic depending on your risk tolerance, and let Standard PayGo and Priority PayGo handle the rest.
- **Purchase longer-term Provisioned Throughput**: A 1-year PT commitment is priced at a 26% discount compared to 1-month PT, leading to significant cost savings. You can always change the model associated with your purchased Provisioned Throughput GSUs to take advantage of our latest model capabilities.
- **Use Flex PayGo**: Identify any part of your pipeline that is not latency sensitive (e.g., background summarization, data extraction) and move it to Flex PayGo to cut costs by \~50%.
- **Use batch processing**: For asynchronous jobs such as processing large datasets, batch processing is significantly cheaper (50%) than processing requests sequentially using Standard PayGo.
- **Use the Deferred tier** : Route asynchronous, multi-turn agent and background calls to the [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) to reduce token costs without preparing batch input files.
- **Use context caching** : [Context
  caching](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview) helps reduce the cost and latency of requests that contain repeated content. Increase cache hit rates by placing large and common content at the beginning of your prompt, and sending requests with a similar prefix in a short amount of time.
- **Select a lower-priced model**: If your use case allows for it, use one of our smaller models like Gemini Flash-Lite, which has a lower per-token price point than our heavy-duty, full-featured models.