Data stored at rest in the customer selected location remains at rest in that [location](https://cloud.google.com/about/locations), independent of the Gemini Enterprise Agent Platform endpoint called by that customer's request.

<br />

Global endpoints are listed on the
[Deployments and endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt) page. Requests
submitted to a `global` endpoint may be processed in any Google Cloud location
around the world, and therefore don't provide any data residency guarantees. See
[Cloud locations](https://cloud.google.com/about/locations) for a list of
Google Cloud data center locations.

## Where your data lives and is processed

Gemini Enterprise Agent Platform provides transparency on where your data is stored ("at rest")
and where the actual model computation ("ML processing") happens.

### 1. Data-at-rest (storage)

When you store data on Agent Platform (such as custom model weights or
metadata), it remains physically stored in the specific Google Cloud location
you chose. This residency is maintained regardless of which endpoint you use to
call the model.

### 2. ML processing (in-use)

*ML processing* is the method by which data is processed such that it produces
model weights (tuning \& training) or applies the model to the data for model
inference. The geographic location of this processing is determined by your
choice of endpoint:

- **Jurisdictional multi-region endpoints**: When you use jurisdictional
  endpoints, ML processing stays within that specific geographical region
  (such as the United States or the European Union).

  > [!NOTE]
  > **Note:** The European Union multi-region (`eu`) endpoint strictly covers data residency within EU member states. Geographies outside the European Union political boundary, including the United Kingdom and Switzerland, are excluded from this endpoint.

  - **Operational efficiency (unified capacity)** : Multi-region endpoints
    eliminate regional resource siloes. Instead of purchasing and managing
    separate Provisioned Throughput allocations for individual regions
    (such as `us-central1` and `us-east4`), you can deploy a single
    Provisioned Throughput commitment that covers your entire
    jurisdictional boundary (such as the United States).

  - **Priority pay-as-you-go and Provisioned Throughput spillover** :
    When you send [Priority pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt)
    requests to a `us` or `eu` multi-region endpoint, ML processing stays
    within that endpoint's jurisdiction. This commitment also applies when:

    - Requests are downgraded to Standard PayGo (`ON_DEMAND`) because spare priority capacity isn't available.
    - Provisioned Throughput spillover traffic is sent with the `X-Vertex-AI-LLM-Shared-Request-Type: priority` header.

    For a list of features that support regional and multi-region ML
    processing, see [Supported
    capabilities](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/supported-capabilities).
  - **Compliance enablement**: Multi-region endpoints provide the
    data-in-use isolation controls required to help satisfy stringent
    regulatory frameworks. While multi-region endpoints serve as a
    foundational technical capability for complying with Department of
    Defense (DoD) Impact Level 5 (IL5) or International Traffic in Arms
    Regulations (ITAR) requirements, fully achieving compliance also
    requires broader customer-managed architecture, identity, and access
    controls.

    > [!IMPORTANT]
    > **Important:** Models not explicitly listed as supporting US multi-regions don't meet DoD IL5 commitments. IL5 customers are responsible for restricting access to these models on Global endpoints by configuring [organizational
    > policies](https://docs.cloud.google.com/docs/security/compliance/restrict-endpoint-usage) to block global endpoint traffic.

- **Locational endpoints** : These endpoints (like `us-central1`,
  `europe-west1`) ensure that ML processing remains entirely within the
  broader multi-regional or country jurisdiction associated with that region
  (for example, requests to us-central1 are processed within the United
  States).

  For European regions, local in-country processing varies by model type (for
  example, specific models may have local processing in France or Germany,
  while others are processed within the broader EU multi-region boundary). See
  the [following section](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt#supported-models) for the exact ML processing
  commitments for each model and location.
  - **Compliance alignment**: While locational endpoints meet standard enterprise data governance and sovereign requirements (such as GDPR and HIPAA), workloads requiring specialized government isolation frameworks like DoD IL5 or ITAR should be deployed on jurisdictional endpoints as part of a broader compliant architecture.
- **Global endpoints** : Global endpoints route and process data anywhere
  globally, without restricting it to a specific geographic region. These
  endpoints (like `https://aiplatform.googleapis.com`) don't specify a region
  in the hostname. They are designed to maximize availability and minimize
  latency by terminating TLS sessions as close to the client as possible, but
  they don't provide regional isolation or data residency guarantees.

## Supported models

The tables in this section cover the regional support for ML processing at a
per-model basis for the following model categories:

- [Google models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt#ml-processing-google-models)
- [Partner models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt#ml-processing-partner-models)
- [Open models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt#ml-processing-open-models)

> [!NOTE]
> **Note:** Checkmarks in the following tables indicate the geographic boundary where ML processing occurs, not which endpoint types a model supports. A checkmark under **US multi-region** or **EU multi-region** applies when you call a supported `us` or `eu` multi-region endpoint or a supported US or EU single-region endpoint. For example, `gemini-embedding-001` doesn't support the `us` or `eu` multi-region endpoints, but requests to US or EU single-region endpoints such as `us-central1` or `europe-west4` are processed within that multi-region. For a list of supported endpoints for each model, see [Deployments and endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt).

### Google models

To learn what Gemini generative model capabilities support data
residency, see
[Supported capabilities](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/supported-capabilities.md.txt).

[Supported capabilities](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/supported-capabilities.md.txt) applies to
Gemini generative models, where regional online ML processing outside
the US and EU requires Single Zone Provisioned Throughput. Legacy text embedding models
(`text-embedding-004`, `text-embedding-005`, and
`text-multilingual-embedding-002`) follow the per-model online and
batch ML processing locations in the following table until their April 1, 2027
retirement. `gemini-embedding-001` and
`gemini-embedding-2` provide ML processing data residency
commitments only in the US and EU multi-regions.


| Model | US multi-region | EU multi-region | Brazil (southamerica-east1) | Canada (northamerica-northeast1) | France (europe-west9) | Germany (europe-west3) | Netherlands (europe-west4) | United Kingdom (europe-west2) | Australia (australia-southeast1) | India (asia-south1) | Japan (asia-northeast1) | Singapore (asia-southeast1) | South Korea (asia-northeast3) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gemini 4 Neon (`gemini-4-neon`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 4 Neon for cyber (`gemini-4-neon-cyber-permissive`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 4 Hydrogen (`gemini-4-hydrogen`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 4 Carbon (`gemini-4-carbon`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 4 Argon (`gemini-4-argon`) | Yes | Yes |   |   |   |   |   | Yes |   |   |   | Yes |   |
| Gemini 4 Argon Cyber Permissive (`gemini-4-argon-cyber-permissive`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 3.8 Live (`gemini-3.8-live`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 3.8 Flash (`gemini-3.8-flash`) | Yes | Yes |   | Yes |   |   |   |   |   |   | Yes |   |   |
| Gemini 3.8 Flash Cyber (`gemini-3.8-flash-cyber`) | Yes |   |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 3.7 Flash (`gemini-3.7-flash`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 3.6 Flash (`gemini-3.6-flash`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 3.5 Flash-Lite (`gemini-3.5-flash-lite`) | Yes | Yes |   |   |   |   |   |   |   | Yes |   |   |   |
| Gemini 3.5 Flash (`gemini-3.5-flash`) | Yes | Yes |   | Yes |   | Yes |   | Yes | Yes | Yes | Yes | Yes |   |
| Gemini 3.5 Transcribe (`gemini-3.5-transcribe, gemini-3.5-transcribe-live`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 3.1 Flash Image (`gemini-3.1-flash-image`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 3.1 Flash-Lite (`gemini-3.1-flash-lite`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 2.5 Flash Live API Native Audio (`gemini-live-2.5-flash-native-audio`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 2.5 Flash, 128k (`gemini-2.5-flash`) | Yes | Yes | Yes | Yes | Yes | Yes |   | Yes | Yes | Yes | Yes | Yes | Yes |
| Gemini 2.5 Flash, 1M (`gemini-2.5-flash`) | Yes | Yes |   | Yes |   |   |   |   |   |   |   | Yes |   |
| Gemini 2.5 Flash Image (`gemini-2.5-flash-image`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 2.5 Flash-Lite (`gemini-2.5-flash-lite`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 2.5 Pro, 1M (`gemini-2.5-pro`) | Yes | Yes |   | Yes |   |   |   |   |   |   |   |   |   |
| Gemini 2.5 Pro, 64k (`gemini-2.5-pro`) | Yes | Yes |   | Yes |   |   |   |   |   |   | Yes |   |   |
| Tuning for Gemini 2.5 Flash (`gemini-2.5-flash`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Tuning for Gemini 2.5 Flash-Lite (`gemini-2.5-flash-lite`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Tuning for Gemini 2.5 Pro (`gemini-2.5-pro`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini Embeddings (`gemini-embedding-001`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini Embedding 2 (`gemini-embedding-2`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Chirp 2: Transcription (`chirp_2`) |   |   |   |   |   |   | Yes |   |   |   |   | Yes |   |
| Chirp 3: Transcription (`chirp_3`) | Yes | Yes |   |   |   |   |   |   |   |   | Yes | Yes |   |
| Chirp 3: HD Voices | Yes | Yes |   |   | Yes |   |   |   |   |   | Yes | Yes |   |
| Chirp 3: Instant Custom Voice | Yes | Yes |   |   | Yes |   |   |   |   |   | Yes | Yes |   |
| Embeddings for Multimodal | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Embeddings for Text (004) (`text-embedding-004`) | Yes | Yes |   | Yes |   |   |   | Yes | Yes |   | Yes |   |   |
| Embeddings for Text (005) (`text-embedding-005`) | Yes | Yes |   |   |   |   |   |   |   | Yes |   |   |   |
| Embeddings for Text (Multilingual) (`text-multilingual-embedding-002`) | Yes | Yes |   | Yes |   |   |   | Yes |   |   | Yes |   |   |

<br />

### Google Cloud partner model support

| Model | US multi-region | EU multi-region | Belgium (europe-west1) | Netherlands (europe-west4) | Singapore (asia-southeast1) | Taiwan (asia-east1) |
|---|---|---|---|---|---|---|
| Anthropic's Anthropic's Claude Haiku 5.5 on Google Cloud | Yes | Yes |   |   |   |   |
| Anthropic's Anthropic's Claude Opus 5.5 on Google Cloud | Yes | Yes |   |   | Yes |   |
| Anthropic's Anthropic's Claude Sonnet 5.5 on Google Cloud | Yes | Yes |   |   | Yes |   |
| Anthropic's Anthropic's Claude Sonnet 5 on Google Cloud | Yes | Yes |   |   | Yes |   |
| Anthropic's Anthropic's Claude Opus 5 on Google Cloud | Yes | Yes |   |   | Yes |   |
| Anthropic's Claude Fable 5.2 on Google Cloud | Yes | Yes |   |   |   |   |
| Anthropic's Anthropic's Claude Fable 5.1 on Google Cloud | Yes | Yes |   |   | Yes |   |
| Anthropic's Anthropic's Claude Fable 5 on Google Cloud | Yes | Yes |   |   | Yes |   |
| Anthropic's Anthropic's Claude Haiku 4.5 on Google Cloud | Yes | Yes | Yes |   |   |   |
| Anthropic's Claude Opus 4.5 on Google Cloud (deprecated) | Yes | Yes | Yes |   | Yes |   |
| Anthropic's Anthropic's Claude Opus 4.8 on Google Cloud | Yes | Yes |   |   |   |   |
| Anthropic's Anthropic's Claude Opus 4.7 on Google Cloud | Yes | Yes |   |   |   |   |
| Anthropic's Anthropic's Claude Opus 4.6 on Google Cloud | Yes | Yes | Yes |   | Yes |   |
| Anthropic's Claude Sonnet 4.5 on Google Cloud (deprecated) | Yes | Yes | Yes |   | Yes |   |
| Anthropic's Anthropic's Claude Sonnet 4.6 on Google Cloud | Yes | Yes | Yes |   |   |   |
| Anthropic's Claude 3.5 Haiku on Google Cloud (deprecated) | Yes | Yes | Yes |   |   |   |
| Anthropic's Claude 3 Haiku on Google Cloud (deprecated) | Yes | Yes | Yes |   | Yes |   |
| Anthropic's Claude 3.7 Sonnet on Google Cloud (deprecated) | Yes | Yes | Yes |   |   |   |
| Codestral 2 | Yes | Yes |   | Yes |   |   |
| Mistral Medium 3 | Yes | Yes |   | Yes |   |   |
| Mistral OCR (25.05) | Yes | Yes |   | Yes |   |   |
| Mistral Small 3.1 (25.03) | Yes | Yes |   | Yes |   |   |

### Google Cloud open model support

| Model | US multi-region | EU multi-region | Singapore (asia-southeast1) |
|---|---|---|---|
| DeepSeek-V4.1-Flash |   |   |   |
| DeepSeek-V4.1-Flash-1017 |   |   |   |
| Gemma 4 26B A4B IT | Yes |   |   |
| GLM 5.2 |   |   |   |
| gpt-oss 120B | Yes |   |   |
| Llama 4 Maverick 17B-128E (Preview) | Yes |   |   |
| Llama 4 Scout 17B-16E (Preview) | Yes |   |   |

## What's next

- Learn about [Google Cloud regions](https://docs.cloud.google.com/docs/geography-and-regions.md.txt).
- Learn more about
  [security controls by feature](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt).

- Learn about [Gemini Enterprise Agent Platform locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt).