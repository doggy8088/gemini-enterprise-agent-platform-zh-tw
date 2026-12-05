This page lists the supported locations for Google and Partner models and generative AI features on Gemini Enterprise Agent Platform.

<br />

To see supported locations for Google agents and agent infrastructure features,
see [Supported locations for agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt).

Google and Partner models and generative AI features on Agent Platform are
exposed as specific [regional endpoints](https://cloud.google.com/about/locations) and a global
endpoint. Global endpoints cover the entire world and provide higher
availability and reliability than single regions.

> [!IMPORTANT]
> **Important:** Endpoints don't guarantee data residency or in-region ML processing. For information about data residency, see [Data residency](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt).

## Specify an endpoint

For standard regional endpoints (such as `us-central`) and the global endpoint:

### Python

```python
# google-cloud-aiplatform >= 1.79.0 is required
import vertexai
from vertexai.generative_models import GenerativeModel

vertexai.init(project='GOOGLE_CLOUD_PROJECT', location='GOOGLE_CLOUD_LOCATION')
```

### Python

```python
client = genai.Client(
    enterprise=True,
    project='GOOGLE_CLOUD_PROJECT',
    location='GOOGLE_CLOUD_LOCATION'
)
```

### REST

```sh
GOOGLE_CLOUD_PROJECT="GOOGLE_CLOUD_PROJECT"
GOOGLE_CLOUD_LOCATION="GOOGLE_CLOUD_LOCATION"
MODEL_ID="MODEL_ID"

curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://${GOOGLE_CLOUD_LOCATION}-aiplatform.googleapis.com/v1/projects/${GOOGLE_CLOUD_PROJECT}/locations/${GOOGLE_CLOUD_LOCATION}/publishers/google/models/${MODEL_ID}:generateContent" \
  -d '{
    "contents": {
      "role": "user",
      "parts": {
        "text": "Explain how AI works in a few words."
      }
    }
  }'
```

> [!NOTE]
> **Note:** When using the global endpoint, use `https://aiplatform.googleapis.com/v1/projects/${GOOGLE_CLOUD_PROJECT}/locations/global/publishers/google/models/${MODEL_ID}:generateContent` instead of a service endpoint prepended with `https://${GOOGLE_CLOUD_LOCATION}-aiplatform.googleapis.com`.

### Multi-region endpoints

Multi-region endpoints let you ensure that machine learning processing of
Customer Data by the service stays within a specific jurisdictional boundary,
such as the United States or the European Union.

The following table lists the hostnames for multi-region endpoints:

| Multi-region | Location | Hostname |
|---|---|---|
| United States | `us` | `https://aiplatform.us.rep.googleapis.com` |
| European Union | `eu` | `https://aiplatform.eu.rep.googleapis.com` |

### Python

> [!NOTE]
> **Note:** Agent Development Kit (ADK) agents automatically use the location specified when initializing the environment using `vertexai.init()` or by creating a `vertexai.Client()`.

```python
import vertexai
from google.adk.agents import Agent

# Set the multi-region location on the client
client = vertexai.Client(
    project='GOOGLE_CLOUD_PROJECT',
    location='GOOGLE_CLOUD_LOCATION'
)

# The agent will use this configuration
agent = Agent(
    model="gemini-3.5-flash",
    name='my_agent'
)
```

### Python

```python
from google import genai

# location must be set to 'us' or 'eu' for multi-region routing
client = genai.Client(
    enterprise=True,
    project='GOOGLE_CLOUD_PROJECT',
    location='GOOGLE_CLOUD_LOCATION'
)
```

### REST

```sh
GOOGLE_CLOUD_PROJECT="GOOGLE_CLOUD_PROJECT"
MODEL_ID="gemini-3.5-flash"
GOOGLE_CLOUD_LOCATION="GOOGLE_CLOUD_LOCATION" # Must be 'us' or 'eu'
# Explicitly use the .rep. hostname for multi-region endpoints
API_ENDPOINT="https://aiplatform.${GOOGLE_CLOUD_LOCATION}.rep.googleapis.com"

curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "${API_ENDPOINT}/v1/projects/${GOOGLE_CLOUD_PROJECT}/locations/${GOOGLE_CLOUD_LOCATION}/publishers/google/models/${MODEL_ID}:generateContent" \
  -d '{
    "contents": {
      "role": "user",
      "parts": {
        "text": "Explain how AI works in a few words"
      }
    }
  }'
```

#### Private connectivity to multi-region endpoints

Private Google Access isn't supported for multi-region endpoints. If you
attempt to connect to a multi-region endpoint using
Private Google Access, you might experience connectivity issues, SSL/TLS
handshake errors, or certificate mismatch warnings.

To establish private connectivity to multi-region endpoints, use
[Private Service Connect](https://docs.cloud.google.com/vpc/docs/private-service-connect.md.txt), a
Google Cloud networking capability that lets you access Google-managed services
privately from within your Virtual Private Cloud (VPC) network. Depending on your
organization's compliance, security, and traffic management requirements, you
can choose between a direct endpoint connection or a load balancer architecture:

- **Private Service Connect endpoints** : provide a direct connection by mapping an internal IP address in your VPC network to the target multi-region endpoint. For configuration instructions, see [Access regional and multi-regional Google APIs through
  endpoints](https://docs.cloud.google.com/vpc/docs/access-regional-google-apis-endpoints).
- **Private Service Connect backends** : use a load balancer with a Private Service Connect network endpoint group (NEG) for advanced traffic management, custom TLS certificates, or policy enforcement. For configuration instructions, see [About
  Private Service Connect
  backends](https://docs.cloud.google.com/vpc/docs/private-service-connect-backends#multiregional-google-apis) and [Create a Private Service Connect
  backend](https://docs.cloud.google.com/vpc/docs/access-apis-managed-services-private-service-connect-backends#neg-multiregional-api).

For a complete list of supported locations and hostnames, see [Regional and
multi-regional service endpoints](https://docs.cloud.google.com/vpc/docs/regional-service-endpoints).

## Global endpoint

Selecting a global endpoint for your requests can improve overall availability
and reduce resource exhausted (429) errors. Don't use the global endpoint if
you have ML processing requirements, because you can't control or know which
region your ML processing requests are sent to when a request is made.

### Supported models

To see which models support the global endpoint, check the **Global** tab in the
following tables:

- [Google model endpoint locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#google-models)
- [Google Cloud partner model endpoint locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#genai-partner-models)
- [Google Cloud open model endpoint locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#genai-open-models)

### Limitations

The following capabilities are not available when using the global endpoint:

- Tuning
- Batch prediction for Anthropic and OpenMaaS models
- Retrieval-augmented generation (RAG) corpus (RAG requests are supported)

Usage of the global endpoint with Provisioned Throughput is
available only for the following models:

#### Click to view supported models for the global endpoint when using Provisioned Throughput

| Model | Latest supported model version |
|---|---|
| [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt) | `gemini-4-neon` |
| [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber) | `gemini-4-neon-cyber-permissive` |
| [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) | `gemini-4-hydrogen` |
| [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt) | `gemini-4-carbon` |
| [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber) | `gemini-4-carbon-cyber-permissive` |
| [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt) | `gemini-4-argon` |
| [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber) | `gemini-4-argon-cyber-permissive` |
| [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt) | `gemini-3.8-flash-cyber` |
| [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt) | `gemini-3.8-flash` |
| [Gemini Omni 1.2 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt) | `gemini-omni-1.2-flash` |
| [Gemini Omni 1.1 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-1-flash.md.txt) preview | `gemini-omni-1.1-flash-preview` |
| [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt) | `gemini-3.7-flash` |
| [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt) | `gemini-3.6-flash` |
| [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt) | `gemini-3.5-flash-lite` |
| [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt) | `gemini-3.1-flash-lite-image` |
| [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt) | `gemini-3-pro-image` |
| [Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt) | `gemini-nano-banana-2.1` |
| [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt) | `gemini-3.1-flash-image` |
| [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt) | `gemini-3.5-flash` |
| [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt) | `gemini-3.1-flash-lite` |
| [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview | `gemini-3.1-pro-preview` |
| [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) preview | `gemini-3-flash-preview` |
| [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt) | `gemini-2.5-pro` |
| [Gemini 2.5 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) | `gemini-2.5-flash-image` |
| [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) | `gemini-2.5-flash` |
| [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) | `gemini-2.5-flash-lite` |

## Google model endpoint locations

Google models in Agent Platform are available for the following endpoints:

<br />

### Global

|   | Global (global) |
|---|---|
| Gemini models ||
| [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt) <br /> `(gemini-4-neon)` |   |
| [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber) <br /> `(gemini-4-neon-cyber-permissive)` |   |
| [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) <br /> `(gemini-4-hydrogen)` |   |
| [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt) <br /> `(gemini-4-carbon)` |   |
| [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber) <br /> `(gemini-4-carbon-cyber-permissive)` |   |
| [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt) <br /> `(gemini-4-argon)` |   |
| [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber) <br /> `(gemini-4-argon-cyber-permissive)` |   |
| [Gemini 3.8 Live](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt) <br /> `(gemini-3.8-live)` |   |
| [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt) <br /> `(gemini-3.8-flash-cyber)` |   |
| [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt) <br /> `(gemini-3.8-flash)` |   |
| [Gemini Omni 1.2 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt) <br /> `(gemini-omni-1.2-flash)` |   |
| [Gemini Omni 1.1 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-1-flash.md.txt) preview <br /> `(gemini-omni-1.1-flash-preview)` |   |
| [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt) <br /> `(gemini-3.7-flash)` |   |
| [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt) <br /> `(gemini-3.6-flash)` |   |
| [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt) <br /> `(gemini-3.5-flash-lite)` |   |
| [Gemini Omni Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-flash-preview.md.txt) preview <br /> `(gemini-omni-flash-preview)` |   |
| [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt) <br /> `(gemini-3.1-flash-lite-image)` |   |
| [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt) <br /> `(gemini-3-pro-image)` |   |
| [Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt) <br /> `(gemini-nano-banana-2.1)` |   |
| [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt) <br /> `(gemini-3.1-flash-image)` |   |
| [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt) <br /> `(gemini-3.5-flash)` |   |
| [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt) <br /> `(gemini-3.1-flash-lite)` |   |
| [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview <br /> `(gemini-3.1-pro-preview)` |   |
| [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) preview <br /> `(gemini-3-flash-preview)` |   |
| [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt) <br /> `(gemini-2.5-pro)` |   |
| [Gemini 2.5 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) <br /> `(gemini-2.5-flash-image)` |   |
| [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) <br /> `(gemini-2.5-flash)` |   |
| [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) <br /> `(gemini-2.5-flash-lite)` |   |
| [Gemini 2.5 Flash with Gemini Live API native audio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-live-api.md.txt) <br /> `(gemini-live-2.5-flash-native-audio)` |   |
| [Virtual Try-On](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/vto/virtual-try-on-001.md.txt) <br /> `(virtual-try-on-001)` |   |
| [Gemini 3.5 Transcribe](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-transcribe.md.txt) <br /> `(['gemini-3.5-transcribe', 'gemini-3.5-transcribe-live'])` |   |
| [Gemini 3.5 Live Translate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-live-translate.md.txt) preview <br /> `(['gemini-3.5-live-translate-preview'])` |   |
| [Gemini 3.8 Flash TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts.md.txt) <br /> `(gemini-3.8-flash-tts)` |   |
| [Gemini 3.8 Flash-Lite TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts.md.txt) <br /> `(gemini-3.8-flash-lite-tts)` |   |
| [Gemini Robotics ER 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2.md.txt) preview <br /> `(gemini-robotics-er-2-preview)` |   |
| Embeddings models ||
| [Gemini Embedding 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/embedding-2.md.txt) <br /> `(gemini-embedding-2)` |   |
| [Gemini Embedding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) <br /> `(gemini-embedding-001)` |   |
| Embeddings for Text |   |
| Embeddings for Multimodal |   |
| Veo on Gemini Enterprise Agent Platform models ||
| [Veo 3.1 Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001) <br /> `(veo-3.1-generate-001)` |   |
| [Veo 3.1 Fast Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001) <br /> `(veo-3.1-fast-generate-001)` |   |
| [Veo 3.1 Lite Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-lite-generate-001-preview) preview <br /> `(veo-3.1-lite-generate-001)` |   |
| Speech-to-Text and Text-to-Speech models ||
| [Chirp 3: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3.md.txt) <br /> `(chirp_3)` |   |
| [Chirp 3: HD Voices](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd.md.txt) |   |
| [Chirp 3: Instant Custom Voice](https://docs.cloud.google.com/text-to-speech/docs/chirp3-instant-custom-voice.md.txt) |   |
| [Chirp 2: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-2.md.txt) <br /> `(chirp_2)` |   |
| Gemini 2.5 Pro TTS <br /> `(gemini-2.5-pro-tts)` |   |
| Gemini 2.5 Flash TTS <br /> `(gemini-2.5-flash-tts)` |   |
| Gemini 2.5 Flash Lite Preview TTS preview <br /> `(gemini-2.5-flash-lite-preview-tts)` |   |

### Multi-region

|   | United States multi-region (us) | European Union multi-region (eu) |
|---|---|---|
| Gemini models |||
| [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt) <br /> `(gemini-4-neon)` |   |   |
| [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber) <br /> `(gemini-4-neon-cyber-permissive)` |   |   |
| [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) <br /> `(gemini-4-hydrogen)` |   |   |
| [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt) <br /> `(gemini-4-carbon)` |   |   |
| [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber) <br /> `(gemini-4-carbon-cyber-permissive)` |   |   |
| [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt) <br /> `(gemini-4-argon)` |   |   |
| [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber) <br /> `(gemini-4-argon-cyber-permissive)` |   |   |
| [Gemini 3.8 Live](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt) <br /> `(gemini-3.8-live)` |   |   |
| [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt) <br /> `(gemini-3.8-flash-cyber)` |   |   |
| [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt) <br /> `(gemini-3.8-flash)` |   |   |
| [Gemini Omni 1.2 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt) <br /> `(gemini-omni-1.2-flash)` |   |   |
| [Gemini Omni 1.1 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-1-flash.md.txt) preview <br /> `(gemini-omni-1.1-flash-preview)` |   |   |
| [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt) <br /> `(gemini-3.7-flash)` |   |   |
| [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt) <br /> `(gemini-3.6-flash)` |   |   |
| [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt) <br /> `(gemini-3.5-flash-lite)` |   |   |
| [Gemini Omni Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-flash-preview.md.txt) preview <br /> `(gemini-omni-flash-preview)` |   |   |
| [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt) <br /> `(gemini-3.1-flash-lite-image)` |   |   |
| [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt) <br /> `(gemini-3-pro-image)` |   |   |
| [Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt) <br /> `(gemini-nano-banana-2.1)` |   |   |
| [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt) <br /> `(gemini-3.1-flash-image)` |   |   |
| [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt) <br /> `(gemini-3.5-flash)` |   |   |
| [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt) <br /> `(gemini-3.1-flash-lite)` |   |   |
| [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview <br /> `(gemini-3.1-pro-preview)` |   |   |
| [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) preview <br /> `(gemini-3-flash-preview)` |   |   |
| [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt) <br /> `(gemini-2.5-pro)` |   |   |
| [Gemini 2.5 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) <br /> `(gemini-2.5-flash-image)` |   |   |
| [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) <br /> `(gemini-2.5-flash)` |   |   |
| [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) <br /> `(gemini-2.5-flash-lite)` |   |   |
| [Gemini 2.5 Flash with Gemini Live API native audio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-live-api.md.txt) <br /> `(gemini-live-2.5-flash-native-audio)` |   |   |
| [Virtual Try-On](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/vto/virtual-try-on-001.md.txt) <br /> `(virtual-try-on-001)` |   |   |
| [Gemini 3.5 Transcribe](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-transcribe.md.txt) <br /> `(['gemini-3.5-transcribe', 'gemini-3.5-transcribe-live'])` |   |   |
| [Gemini 3.5 Live Translate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-live-translate.md.txt) preview <br /> `(['gemini-3.5-live-translate-preview'])` |   |   |
| [Gemini 3.8 Flash TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts.md.txt) <br /> `(gemini-3.8-flash-tts)` |   |   |
| [Gemini 3.8 Flash-Lite TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts.md.txt) <br /> `(gemini-3.8-flash-lite-tts)` |   |   |
| [Gemini Robotics ER 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2.md.txt) preview <br /> `(gemini-robotics-er-2-preview)` |   |   |
| Embeddings models |||
| [Gemini Embedding 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/embedding-2.md.txt) <br /> `(gemini-embedding-2)` |   |   |
| [Gemini Embedding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) <br /> `(gemini-embedding-001)` |   |   |
| Embeddings for Text |   |   |
| Embeddings for Multimodal |   |   |
| Veo on Gemini Enterprise Agent Platform models |||
| [Veo 3.1 Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001) <br /> `(veo-3.1-generate-001)` |   |   |
| [Veo 3.1 Fast Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001) <br /> `(veo-3.1-fast-generate-001)` |   |   |
| [Veo 3.1 Lite Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-lite-generate-001-preview) preview <br /> `(veo-3.1-lite-generate-001)` |   |   |
| Speech-to-Text and Text-to-Speech models |||
| [Chirp 3: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3.md.txt) <br /> `(chirp_3)` |   |   |
| [Chirp 3: HD Voices](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd.md.txt) |   |   |
| [Chirp 3: Instant Custom Voice](https://docs.cloud.google.com/text-to-speech/docs/chirp3-instant-custom-voice.md.txt) |   |   |
| [Chirp 2: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-2.md.txt) <br /> `(chirp_2)` |   |   |
| Gemini 2.5 Pro TTS <br /> `(gemini-2.5-pro-tts)` |   |   |
| Gemini 2.5 Flash TTS <br /> `(gemini-2.5-flash-tts)` |   |   |
| Gemini 2.5 Flash Lite Preview TTS preview <br /> `(gemini-2.5-flash-lite-preview-tts)` |   |   |

### United States

|   | Oregon (us-west1) | Las Vegas (us-west4) | Iowa (us-central1) | South Carolina (us-east1) | N. Virginia (us-east4) | Columbus (us-east5) | Dallas (us-south1) |
|---|---|---|---|---|---|---|---|
| Gemini models ||||||||
| [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt) <br /> `(gemini-4-neon)` |   |   |   |   |   |   |   |
| [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber) <br /> `(gemini-4-neon-cyber-permissive)` |   |   |   |   |   |   |   |
| [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) <br /> `(gemini-4-hydrogen)` |   |   |   |   |   |   |   |
| [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt) <br /> `(gemini-4-carbon)` |   |   |   |   |   |   |   |
| [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber) <br /> `(gemini-4-carbon-cyber-permissive)` |   |   |   |   |   |   |   |
| [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt) <br /> `(gemini-4-argon)` |   |   |   |   |   |   |   |
| [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber) <br /> `(gemini-4-argon-cyber-permissive)` |   |   |   |   |   |   |   |
| [Gemini 3.8 Live](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt) <br /> `(gemini-3.8-live)` |   |   |   |   |   |   |   |
| [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt) <br /> `(gemini-3.8-flash-cyber)` |   |   |   |   |   |   |   |
| [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt) <br /> `(gemini-3.8-flash)` |   |   |   |   |   |   |   |
| [Gemini Omni 1.2 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt) <br /> `(gemini-omni-1.2-flash)` |   |   |   |   |   |   |   |
| [Gemini Omni 1.1 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-1-flash.md.txt) preview <br /> `(gemini-omni-1.1-flash-preview)` |   |   |   |   |   |   |   |
| [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt) <br /> `(gemini-3.7-flash)` |   |   |   |   |   |   |   |
| [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt) <br /> `(gemini-3.6-flash)` |   |   |   |   |   |   |   |
| [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt) <br /> `(gemini-3.5-flash-lite)` |   |   |   |   |   |   |   |
| [Gemini Omni Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-flash-preview.md.txt) preview <br /> `(gemini-omni-flash-preview)` |   |   |   |   |   |   |   |
| [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt) <br /> `(gemini-3.1-flash-lite-image)` |   |   |   |   |   |   |   |
| [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt) <br /> `(gemini-3-pro-image)` |   |   |   |   |   |   |   |
| [Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt) <br /> `(gemini-nano-banana-2.1)` |   |   |   |   |   |   |   |
| [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt) <br /> `(gemini-3.1-flash-image)` |   |   |   |   |   |   |   |
| [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt) <br /> `(gemini-3.5-flash)` |   |   |   |   |   |   |   |
| [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt) <br /> `(gemini-3.1-flash-lite)` |   |   |   |   |   |   |   |
| [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview <br /> `(gemini-3.1-pro-preview)` |   |   |   |   |   |   |   |
| [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) preview <br /> `(gemini-3-flash-preview)` |   |   |   |   |   |   |   |
| [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt) <br /> `(gemini-2.5-pro)` |   |   |   |   |   |   |   |
| [Gemini 2.5 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) <br /> `(gemini-2.5-flash-image)` |   |   |   |   |   |   |   |
| [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) <br /> `(gemini-2.5-flash)` |   |   |   |   |   |   |   |
| [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) <br /> `(gemini-2.5-flash-lite)` |   |   |   |   |   |   |   |
| [Gemini 2.5 Flash with Gemini Live API native audio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-live-api.md.txt) <br /> `(gemini-live-2.5-flash-native-audio)` |   |   |   |   |   |   |   |
| [Virtual Try-On](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/vto/virtual-try-on-001.md.txt) <br /> `(virtual-try-on-001)` |   |   |   |   |   |   |   |
| [Gemini 3.5 Transcribe](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-transcribe.md.txt) <br /> `(['gemini-3.5-transcribe', 'gemini-3.5-transcribe-live'])` |   |   |   |   |   |   |   |
| [Gemini 3.5 Live Translate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-live-translate.md.txt) preview <br /> `(['gemini-3.5-live-translate-preview'])` |   |   |   |   |   |   |   |
| [Gemini 3.8 Flash TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts.md.txt) <br /> `(gemini-3.8-flash-tts)` |   |   |   |   |   |   |   |
| [Gemini 3.8 Flash-Lite TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts.md.txt) <br /> `(gemini-3.8-flash-lite-tts)` |   |   |   |   |   |   |   |
| [Gemini Robotics ER 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2.md.txt) preview <br /> `(gemini-robotics-er-2-preview)` |   |   |   |   |   |   |   |
| Embeddings models ||||||||
| [Gemini Embedding 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/embedding-2.md.txt) <br /> `(gemini-embedding-2)` |   |   |   |   |   |   |   |
| [Gemini Embedding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) <br /> `(gemini-embedding-001)` |   |   |   |   |   |   |   |
| Embeddings for Text |   |   |   |   |   |   |   |
| Embeddings for Multimodal |   |   |   |   |   |   |   |
| Veo on Gemini Enterprise Agent Platform models ||||||||
| [Veo 3.1 Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001) <br /> `(veo-3.1-generate-001)` |   |   |   |   |   |   |   |
| [Veo 3.1 Fast Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001) <br /> `(veo-3.1-fast-generate-001)` |   |   |   |   |   |   |   |
| [Veo 3.1 Lite Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-lite-generate-001-preview) preview <br /> `(veo-3.1-lite-generate-001)` |   |   |   |   |   |   |   |
| Speech-to-Text and Text-to-Speech models ||||||||
| [Chirp 3: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3.md.txt) <br /> `(chirp_3)` |   |   |   |   |   |   |   |
| [Chirp 3: HD Voices](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd.md.txt) |   |   |   |   |   |   |   |
| [Chirp 3: Instant Custom Voice](https://docs.cloud.google.com/text-to-speech/docs/chirp3-instant-custom-voice.md.txt) |   |   |   |   |   |   |   |
| [Chirp 2: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-2.md.txt) <br /> `(chirp_2)` |   |   |   |   |   |   |   |
| Gemini 2.5 Pro TTS <br /> `(gemini-2.5-pro-tts)` |   |   |   |   |   |   |   |
| Gemini 2.5 Flash TTS <br /> `(gemini-2.5-flash-tts)` |   |   |   |   |   |   |   |
| Gemini 2.5 Flash Lite Preview TTS preview <br /> `(gemini-2.5-flash-lite-preview-tts)` |   |   |   |   |   |   |   |

### Americas

|   | Montréal (northamerica-northeast1) | São Paulo (southamerica-east1) |
|---|---|---|
| Gemini models |||
| [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt) <br /> `(gemini-4-neon)` |   |   |
| [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber) <br /> `(gemini-4-neon-cyber-permissive)` |   |   |
| [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) <br /> `(gemini-4-hydrogen)` |   |   |
| [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt) <br /> `(gemini-4-carbon)` |   |   |
| [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber) <br /> `(gemini-4-carbon-cyber-permissive)` |   |   |
| [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt) <br /> `(gemini-4-argon)` |   |   |
| [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber) <br /> `(gemini-4-argon-cyber-permissive)` |   |   |
| [Gemini 3.8 Live](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt) <br /> `(gemini-3.8-live)` |   |   |
| [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt) <br /> `(gemini-3.8-flash-cyber)` |   |   |
| [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt) <br /> `(gemini-3.8-flash)` |   |   |
| [Gemini Omni 1.2 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt) <br /> `(gemini-omni-1.2-flash)` |   |   |
| [Gemini Omni 1.1 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-1-flash.md.txt) preview <br /> `(gemini-omni-1.1-flash-preview)` |   |   |
| [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt) <br /> `(gemini-3.7-flash)` |   |   |
| [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt) <br /> `(gemini-3.6-flash)` |   |   |
| [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt) <br /> `(gemini-3.5-flash-lite)` |   |   |
| [Gemini Omni Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-flash-preview.md.txt) preview <br /> `(gemini-omni-flash-preview)` |   |   |
| [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt) <br /> `(gemini-3.1-flash-lite-image)` |   |   |
| [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt) <br /> `(gemini-3-pro-image)` |   |   |
| [Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt) <br /> `(gemini-nano-banana-2.1)` |   |   |
| [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt) <br /> `(gemini-3.1-flash-image)` |   |   |
| [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt) <br /> `(gemini-3.5-flash)` |   |   |
| [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt) <br /> `(gemini-3.1-flash-lite)` |   |   |
| [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview <br /> `(gemini-3.1-pro-preview)` |   |   |
| [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) preview <br /> `(gemini-3-flash-preview)` |   |   |
| [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt) <br /> `(gemini-2.5-pro)` |   |   |
| [Gemini 2.5 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) <br /> `(gemini-2.5-flash-image)` |   |   |
| [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) <br /> `(gemini-2.5-flash)` |   |   |
| [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) <br /> `(gemini-2.5-flash-lite)` |   |   |
| [Gemini 2.5 Flash with Gemini Live API native audio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-live-api.md.txt) <br /> `(gemini-live-2.5-flash-native-audio)` |   |   |
| [Virtual Try-On](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/vto/virtual-try-on-001.md.txt) <br /> `(virtual-try-on-001)` |   |   |
| [Gemini 3.5 Transcribe](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-transcribe.md.txt) <br /> `(['gemini-3.5-transcribe', 'gemini-3.5-transcribe-live'])` |   |   |
| [Gemini 3.5 Live Translate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-live-translate.md.txt) preview <br /> `(['gemini-3.5-live-translate-preview'])` |   |   |
| [Gemini 3.8 Flash TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts.md.txt) <br /> `(gemini-3.8-flash-tts)` |   |   |
| [Gemini 3.8 Flash-Lite TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts.md.txt) <br /> `(gemini-3.8-flash-lite-tts)` |   |   |
| [Gemini Robotics ER 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2.md.txt) preview <br /> `(gemini-robotics-er-2-preview)` |   |   |
| Embeddings models |||
| [Gemini Embedding 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/embedding-2.md.txt) <br /> `(gemini-embedding-2)` |   |   |
| [Gemini Embedding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) <br /> `(gemini-embedding-001)` |   |   |
| Embeddings for Text |   |   |
| Embeddings for Multimodal |   |   |
| Veo on Gemini Enterprise Agent Platform models |||
| [Veo 3.1 Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001) <br /> `(veo-3.1-generate-001)` |   |   |
| [Veo 3.1 Fast Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001) <br /> `(veo-3.1-fast-generate-001)` |   |   |
| [Veo 3.1 Lite Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-lite-generate-001-preview) preview <br /> `(veo-3.1-lite-generate-001)` |   |   |
| Speech-to-Text and Text-to-Speech models |||
| [Chirp 3: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3.md.txt) <br /> `(chirp_3)` |   |   |
| [Chirp 3: HD Voices](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd.md.txt) |   |   |
| [Chirp 3: Instant Custom Voice](https://docs.cloud.google.com/text-to-speech/docs/chirp3-instant-custom-voice.md.txt) |   |   |
| [Chirp 2: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-2.md.txt) <br /> `(chirp_2)` |   |   |
| Gemini 2.5 Pro TTS <br /> `(gemini-2.5-pro-tts)` |   |   |
| Gemini 2.5 Flash TTS <br /> `(gemini-2.5-flash-tts)` |   |   |
| Gemini 2.5 Flash Lite Preview TTS preview <br /> `(gemini-2.5-flash-lite-preview-tts)` |   |   |

### Europe

|   | London (europe-west2) | Belgium (europe-west1) | Netherlands (europe-west4) | Zürich (europe-west6) | Frankfurt (europe-west3) | Finland (europe-north1) | Warsaw (europe-central2) | Milan (europe-west8) | Madrid (europe-southwest1) | Paris (europe-west9) |
|---|---|---|---|---|---|---|---|---|---|---|
| Gemini models |||||||||||
| [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt) <br /> `(gemini-4-neon)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber) <br /> `(gemini-4-neon-cyber-permissive)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) <br /> `(gemini-4-hydrogen)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt) <br /> `(gemini-4-carbon)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber) <br /> `(gemini-4-carbon-cyber-permissive)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt) <br /> `(gemini-4-argon)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber) <br /> `(gemini-4-argon-cyber-permissive)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 3.8 Live](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt) <br /> `(gemini-3.8-live)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt) <br /> `(gemini-3.8-flash-cyber)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt) <br /> `(gemini-3.8-flash)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini Omni 1.2 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt) <br /> `(gemini-omni-1.2-flash)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini Omni 1.1 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-1-flash.md.txt) preview <br /> `(gemini-omni-1.1-flash-preview)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt) <br /> `(gemini-3.7-flash)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt) <br /> `(gemini-3.6-flash)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt) <br /> `(gemini-3.5-flash-lite)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini Omni Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-flash-preview.md.txt) preview <br /> `(gemini-omni-flash-preview)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt) <br /> `(gemini-3.1-flash-lite-image)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt) <br /> `(gemini-3-pro-image)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt) <br /> `(gemini-nano-banana-2.1)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt) <br /> `(gemini-3.1-flash-image)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt) <br /> `(gemini-3.5-flash)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt) <br /> `(gemini-3.1-flash-lite)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview <br /> `(gemini-3.1-pro-preview)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) preview <br /> `(gemini-3-flash-preview)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt) <br /> `(gemini-2.5-pro)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 2.5 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) <br /> `(gemini-2.5-flash-image)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) <br /> `(gemini-2.5-flash)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) <br /> `(gemini-2.5-flash-lite)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 2.5 Flash with Gemini Live API native audio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-live-api.md.txt) <br /> `(gemini-live-2.5-flash-native-audio)` |   |   |   |   |   |   |   |   |   |   |
| [Virtual Try-On](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/vto/virtual-try-on-001.md.txt) <br /> `(virtual-try-on-001)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 3.5 Transcribe](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-transcribe.md.txt) <br /> `(['gemini-3.5-transcribe', 'gemini-3.5-transcribe-live'])` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 3.5 Live Translate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-live-translate.md.txt) preview <br /> `(['gemini-3.5-live-translate-preview'])` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 3.8 Flash TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts.md.txt) <br /> `(gemini-3.8-flash-tts)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini 3.8 Flash-Lite TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts.md.txt) <br /> `(gemini-3.8-flash-lite-tts)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini Robotics ER 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2.md.txt) preview <br /> `(gemini-robotics-er-2-preview)` |   |   |   |   |   |   |   |   |   |   |
| Embeddings models |||||||||||
| [Gemini Embedding 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/embedding-2.md.txt) <br /> `(gemini-embedding-2)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini Embedding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) <br /> `(gemini-embedding-001)` |   |   |   |   |   |   |   |   |   |   |
| Embeddings for Text |   |   |   |   |   |   |   |   |   |   |
| Embeddings for Multimodal |   |   |   |   |   |   |   |   |   |   |
| Veo on Gemini Enterprise Agent Platform models |||||||||||
| [Veo 3.1 Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001) <br /> `(veo-3.1-generate-001)` |   |   |   |   |   |   |   |   |   |   |
| [Veo 3.1 Fast Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001) <br /> `(veo-3.1-fast-generate-001)` |   |   |   |   |   |   |   |   |   |   |
| [Veo 3.1 Lite Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-lite-generate-001-preview) preview <br /> `(veo-3.1-lite-generate-001)` |   |   |   |   |   |   |   |   |   |   |
| Speech-to-Text and Text-to-Speech models |||||||||||
| [Chirp 3: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3.md.txt) <br /> `(chirp_3)` |   |   |   |   |   |   |   |   |   |   |
| [Chirp 3: HD Voices](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd.md.txt) |   |   |   |   |   |   |   |   |   |   |
| [Chirp 3: Instant Custom Voice](https://docs.cloud.google.com/text-to-speech/docs/chirp3-instant-custom-voice.md.txt) |   |   |   |   |   |   |   |   |   |   |
| [Chirp 2: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-2.md.txt) <br /> `(chirp_2)` |   |   |   |   |   |   |   |   |   |   |
| Gemini 2.5 Pro TTS <br /> `(gemini-2.5-pro-tts)` |   |   |   |   |   |   |   |   |   |   |
| Gemini 2.5 Flash TTS <br /> `(gemini-2.5-flash-tts)` |   |   |   |   |   |   |   |   |   |   |
| Gemini 2.5 Flash Lite Preview TTS preview <br /> `(gemini-2.5-flash-lite-preview-tts)` |   |   |   |   |   |   |   |   |   |   |

### Asia Pacific

|   | Mumbai (asia-south1) | Singapore (asia-southeast1) | Hong Kong (asia-east2) | Taiwan (asia-east1) | Tokyo (asia-northeast1) | Sydney (australia-southeast1) | Seoul (asia-northeast3) |
|---|---|---|---|---|---|---|---|
| Gemini models ||||||||
| [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt) <br /> `(gemini-4-neon)` |   |   |   |   |   |   |   |
| [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber) <br /> `(gemini-4-neon-cyber-permissive)` |   |   |   |   |   |   |   |
| [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) <br /> `(gemini-4-hydrogen)` |   |   |   |   |   |   |   |
| [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt) <br /> `(gemini-4-carbon)` |   |   |   |   |   |   |   |
| [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber) <br /> `(gemini-4-carbon-cyber-permissive)` |   |   |   |   |   |   |   |
| [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt) <br /> `(gemini-4-argon)` |   |   |   |   |   |   |   |
| [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber) <br /> `(gemini-4-argon-cyber-permissive)` |   |   |   |   |   |   |   |
| [Gemini 3.8 Live](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt) <br /> `(gemini-3.8-live)` |   |   |   |   |   |   |   |
| [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt) <br /> `(gemini-3.8-flash-cyber)` |   |   |   |   |   |   |   |
| [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt) <br /> `(gemini-3.8-flash)` |   |   |   |   |   |   |   |
| [Gemini Omni 1.2 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt) <br /> `(gemini-omni-1.2-flash)` |   |   |   |   |   |   |   |
| [Gemini Omni 1.1 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-1-flash.md.txt) preview <br /> `(gemini-omni-1.1-flash-preview)` |   |   |   |   |   |   |   |
| [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt) <br /> `(gemini-3.7-flash)` |   |   |   |   |   |   |   |
| [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt) <br /> `(gemini-3.6-flash)` |   |   |   |   |   |   |   |
| [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt) <br /> `(gemini-3.5-flash-lite)` |   |   |   |   |   |   |   |
| [Gemini Omni Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-flash-preview.md.txt) preview <br /> `(gemini-omni-flash-preview)` |   |   |   |   |   |   |   |
| [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt) <br /> `(gemini-3.1-flash-lite-image)` |   |   |   |   |   |   |   |
| [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt) <br /> `(gemini-3-pro-image)` |   |   |   |   |   |   |   |
| [Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt) <br /> `(gemini-nano-banana-2.1)` |   |   |   |   |   |   |   |
| [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt) <br /> `(gemini-3.1-flash-image)` |   |   |   |   |   |   |   |
| [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt) <br /> `(gemini-3.5-flash)` |   |   |   |   |   |   |   |
| [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt) <br /> `(gemini-3.1-flash-lite)` |   |   |   |   |   |   |   |
| [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview <br /> `(gemini-3.1-pro-preview)` |   |   |   |   |   |   |   |
| [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) preview <br /> `(gemini-3-flash-preview)` |   |   |   |   |   |   |   |
| [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt) <br /> `(gemini-2.5-pro)` |   |   |   |   |   |   |   |
| [Gemini 2.5 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) <br /> `(gemini-2.5-flash-image)` |   |   |   |   |   |   |   |
| [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) <br /> `(gemini-2.5-flash)` |   |   |   |   |   |   |   |
| [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) <br /> `(gemini-2.5-flash-lite)` |   |   |   |   |   |   |   |
| [Gemini 2.5 Flash with Gemini Live API native audio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-live-api.md.txt) <br /> `(gemini-live-2.5-flash-native-audio)` |   |   |   |   |   |   |   |
| [Virtual Try-On](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/vto/virtual-try-on-001.md.txt) <br /> `(virtual-try-on-001)` |   |   |   |   |   |   |   |
| [Gemini 3.5 Transcribe](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-transcribe.md.txt) <br /> `(['gemini-3.5-transcribe', 'gemini-3.5-transcribe-live'])` |   |   |   |   |   |   |   |
| [Gemini 3.5 Live Translate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-live-translate.md.txt) preview <br /> `(['gemini-3.5-live-translate-preview'])` |   |   |   |   |   |   |   |
| [Gemini 3.8 Flash TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts.md.txt) <br /> `(gemini-3.8-flash-tts)` |   |   |   |   |   |   |   |
| [Gemini 3.8 Flash-Lite TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts.md.txt) <br /> `(gemini-3.8-flash-lite-tts)` |   |   |   |   |   |   |   |
| [Gemini Robotics ER 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2.md.txt) preview <br /> `(gemini-robotics-er-2-preview)` |   |   |   |   |   |   |   |
| Embeddings models ||||||||
| [Gemini Embedding 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/embedding-2.md.txt) <br /> `(gemini-embedding-2)` |   |   |   |   |   |   |   |
| [Gemini Embedding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) <br /> `(gemini-embedding-001)` |   |   |   |   |   |   |   |
| Embeddings for Text |   |   |   |   |   |   |   |
| Embeddings for Multimodal |   |   |   |   |   |   |   |
| Veo on Gemini Enterprise Agent Platform models ||||||||
| [Veo 3.1 Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001) <br /> `(veo-3.1-generate-001)` |   |   |   |   |   |   |   |
| [Veo 3.1 Fast Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001) <br /> `(veo-3.1-fast-generate-001)` |   |   |   |   |   |   |   |
| [Veo 3.1 Lite Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-lite-generate-001-preview) preview <br /> `(veo-3.1-lite-generate-001)` |   |   |   |   |   |   |   |
| Speech-to-Text and Text-to-Speech models ||||||||
| [Chirp 3: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3.md.txt) <br /> `(chirp_3)` |   |   |   |   |   |   |   |
| [Chirp 3: HD Voices](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd.md.txt) |   |   |   |   |   |   |   |
| [Chirp 3: Instant Custom Voice](https://docs.cloud.google.com/text-to-speech/docs/chirp3-instant-custom-voice.md.txt) |   |   |   |   |   |   |   |
| [Chirp 2: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-2.md.txt) <br /> `(chirp_2)` |   |   |   |   |   |   |   |
| Gemini 2.5 Pro TTS <br /> `(gemini-2.5-pro-tts)` |   |   |   |   |   |   |   |
| Gemini 2.5 Flash TTS <br /> `(gemini-2.5-flash-tts)` |   |   |   |   |   |   |   |
| Gemini 2.5 Flash Lite Preview TTS preview <br /> `(gemini-2.5-flash-lite-preview-tts)` |   |   |   |   |   |   |   |

### Middle East

|   | Tel Aviv (me-west1) | Doha (me-central1) | Dammam (me-central2) |
|---|---|---|---|
| Gemini models ||||
| [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt) <br /> `(gemini-4-neon)` |   |   |   |
| [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber) <br /> `(gemini-4-neon-cyber-permissive)` |   |   |   |
| [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) <br /> `(gemini-4-hydrogen)` |   |   |   |
| [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt) <br /> `(gemini-4-carbon)` |   |   |   |
| [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber) <br /> `(gemini-4-carbon-cyber-permissive)` |   |   |   |
| [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt) <br /> `(gemini-4-argon)` |   |   |   |
| [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber) <br /> `(gemini-4-argon-cyber-permissive)` |   |   |   |
| [Gemini 3.8 Live](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt) <br /> `(gemini-3.8-live)` |   |   |   |
| [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt) <br /> `(gemini-3.8-flash-cyber)` |   |   |   |
| [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt) <br /> `(gemini-3.8-flash)` |   |   |   |
| [Gemini Omni 1.2 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt) <br /> `(gemini-omni-1.2-flash)` |   |   |   |
| [Gemini Omni 1.1 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-1-flash.md.txt) preview <br /> `(gemini-omni-1.1-flash-preview)` |   |   |   |
| [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt) <br /> `(gemini-3.7-flash)` |   |   |   |
| [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt) <br /> `(gemini-3.6-flash)` |   |   |   |
| [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt) <br /> `(gemini-3.5-flash-lite)` |   |   |   |
| [Gemini Omni Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-flash-preview.md.txt) preview <br /> `(gemini-omni-flash-preview)` |   |   |   |
| [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt) <br /> `(gemini-3.1-flash-lite-image)` |   |   |   |
| [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt) <br /> `(gemini-3-pro-image)` |   |   |   |
| [Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt) <br /> `(gemini-nano-banana-2.1)` |   |   |   |
| [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt) <br /> `(gemini-3.1-flash-image)` |   |   |   |
| [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt) <br /> `(gemini-3.5-flash)` |   |   |   |
| [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt) <br /> `(gemini-3.1-flash-lite)` |   |   |   |
| [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview <br /> `(gemini-3.1-pro-preview)` |   |   |   |
| [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) preview <br /> `(gemini-3-flash-preview)` |   |   |   |
| [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt) <br /> `(gemini-2.5-pro)` |   |   |   |
| [Gemini 2.5 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) <br /> `(gemini-2.5-flash-image)` |   |   |   |
| [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) <br /> `(gemini-2.5-flash)` |   |   |   |
| [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) <br /> `(gemini-2.5-flash-lite)` |   |   |   |
| [Gemini 2.5 Flash with Gemini Live API native audio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-live-api.md.txt) <br /> `(gemini-live-2.5-flash-native-audio)` |   |   |   |
| [Virtual Try-On](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/vto/virtual-try-on-001.md.txt) <br /> `(virtual-try-on-001)` |   |   |   |
| [Gemini 3.5 Transcribe](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-transcribe.md.txt) <br /> `(['gemini-3.5-transcribe', 'gemini-3.5-transcribe-live'])` |   |   |   |
| [Gemini 3.5 Live Translate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-live-translate.md.txt) preview <br /> `(['gemini-3.5-live-translate-preview'])` |   |   |   |
| [Gemini 3.8 Flash TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts.md.txt) <br /> `(gemini-3.8-flash-tts)` |   |   |   |
| [Gemini 3.8 Flash-Lite TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts.md.txt) <br /> `(gemini-3.8-flash-lite-tts)` |   |   |   |
| [Gemini Robotics ER 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2.md.txt) preview <br /> `(gemini-robotics-er-2-preview)` |   |   |   |
| Embeddings models ||||
| [Gemini Embedding 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/embedding-2.md.txt) <br /> `(gemini-embedding-2)` |   |   |   |
| [Gemini Embedding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) <br /> `(gemini-embedding-001)` |   |   |   |
| Embeddings for Text |   |   |   |
| Embeddings for Multimodal |   |   |   |
| Veo on Gemini Enterprise Agent Platform models ||||
| [Veo 3.1 Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001) <br /> `(veo-3.1-generate-001)` |   |   |   |
| [Veo 3.1 Fast Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001) <br /> `(veo-3.1-fast-generate-001)` |   |   |   |
| [Veo 3.1 Lite Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-lite-generate-001-preview) preview <br /> `(veo-3.1-lite-generate-001)` |   |   |   |
| Speech-to-Text and Text-to-Speech models ||||
| [Chirp 3: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3.md.txt) <br /> `(chirp_3)` |   |   |   |
| [Chirp 3: HD Voices](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd.md.txt) |   |   |   |
| [Chirp 3: Instant Custom Voice](https://docs.cloud.google.com/text-to-speech/docs/chirp3-instant-custom-voice.md.txt) |   |   |   |
| [Chirp 2: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-2.md.txt) <br /> `(chirp_2)` |   |   |   |
| Gemini 2.5 Pro TTS <br /> `(gemini-2.5-pro-tts)` |   |   |   |
| Gemini 2.5 Flash TTS <br /> `(gemini-2.5-flash-tts)` |   |   |   |
| Gemini 2.5 Flash Lite Preview TTS preview <br /> `(gemini-2.5-flash-lite-preview-tts)` |   |   |   |

## Google Cloud partner model endpoint locations

Google serves requests from the region that you specified. For some models,
Google also offers a global endpoint to improve overall availability and reduce
error rates. The global endpoint can have a separate set of quotas from the
regional endpoint and doesn't support data residency requirements. For more
information, see [Agent Platform partner models for
MaaS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models).

Partner model endpoints for Agent Platform are available in
the following regions:

### Global

|   | Global (global) |
|---|---|
| Anthropic models ||
| Anthropic's Claude Haiku 5.5 on Google Cloud |   |
| Anthropic's Claude Sonnet 5.5 on Google Cloud |   |
| Anthropic's Claude Sonnet 5 on Google Cloud |   |
| Anthropic's Claude Opus 5.5 on Google Cloud |   |
| Anthropic's Claude Opus 5 on Google Cloud |   |
| Anthropic's Claude Fable 5.2 on Google Cloud |   |
| Anthropic's Claude Fable 5.1 on Google Cloud |   |
| Anthropic's Claude Fable 5 on Google Cloud |   |
| Anthropic's Claude Opus 4.8 on Google Cloud |   |
| Anthropic's Claude Opus 4.7 on Google Cloud |   |
| Anthropic's Claude Opus 4.6 on Google Cloud |   |
| Anthropic's Claude Opus 4.5 on Google Cloud (deprecated) |   |
| Anthropic's Claude Sonnet 4.6 on Google Cloud |   |
| Anthropic's Claude Sonnet 4.5 on Google Cloud (deprecated) |   |
| Anthropic's Claude Haiku 4.5 on Google Cloud |   |
| Anthropic's Claude 3.7 Sonnet on Google Cloud |   |
| Anthropic's Claude 3.5 Haiku on Google Cloud |   |
| Anthropic's Claude 3 Haiku on Google Cloud (deprecated) |   |
| Mistral models ||
| Mistral Medium 3 |   |
| Mistral OCR (25.05) |   |
| Mistral Small 3.1 (25.03) |   |
| Mistral Large (24.07) |   |
| Codestral 2 |   |
| Codestral (24.05) |   |
| Grok models ||
| Grok 4.7 |   |
| Grok 4.6 |   |
| Grok 4.20 (Reasoning) |   |
| Grok 4.20 (Non-reasoning) |   |

### Multi-region

|   | United States multi-region (us) | European Union multi-region (eu) |
|---|---|---|
| Anthropic models |||
| Anthropic's Claude Haiku 5.5 on Google Cloud |   |   |
| Anthropic's Claude Sonnet 5.5 on Google Cloud |   |   |
| Anthropic's Claude Sonnet 5 on Google Cloud |   |   |
| Anthropic's Claude Opus 5.5 on Google Cloud |   |   |
| Anthropic's Claude Opus 5 on Google Cloud |   |   |
| Anthropic's Claude Fable 5.2 on Google Cloud |   |   |
| Anthropic's Claude Fable 5.1 on Google Cloud |   |   |
| Anthropic's Claude Fable 5 on Google Cloud |   |   |
| Anthropic's Claude Opus 4.8 on Google Cloud |   |   |
| Anthropic's Claude Opus 4.7 on Google Cloud |   |   |
| Anthropic's Claude Opus 4.6 on Google Cloud |   |   |
| Anthropic's Claude Opus 4.5 on Google Cloud (deprecated) |   |   |
| Anthropic's Claude Sonnet 4.6 on Google Cloud |   |   |
| Anthropic's Claude Sonnet 4.5 on Google Cloud (deprecated) |   |   |
| Anthropic's Claude Haiku 4.5 on Google Cloud |   |   |
| Anthropic's Claude 3.7 Sonnet on Google Cloud |   |   |
| Anthropic's Claude 3.5 Haiku on Google Cloud |   |   |
| Anthropic's Claude 3 Haiku on Google Cloud (deprecated) |   |   |
| Mistral models |||
| Mistral Medium 3 |   |   |
| Mistral OCR (25.05) |   |   |
| Mistral Small 3.1 (25.03) |   |   |
| Mistral Large (24.07) |   |   |
| Codestral 2 |   |   |
| Codestral (24.05) |   |   |
| Grok models |||
| Grok 4.7 |   |   |
| Grok 4.6 |   |   |
| Grok 4.20 (Reasoning) |   |   |
| Grok 4.20 (Non-reasoning) |   |   |

### United States

|   | Oregon (us-west1) | Las Vegas (us-west4) | Iowa (us-central1) | South Carolina (us-east1) | N. Virginia (us-east4) | Columbus (us-east5) | Dallas (us-south1) |
|---|---|---|---|---|---|---|---|
| Anthropic models ||||||||
| Anthropic's Claude Haiku 5.5 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Sonnet 5.5 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Sonnet 5 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Opus 5.5 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Opus 5 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Fable 5.2 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Fable 5.1 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Fable 5 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Opus 4.8 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Opus 4.7 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Opus 4.6 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Opus 4.5 on Google Cloud (deprecated) |   |   |   |   |   |   |   |
| Anthropic's Claude Sonnet 4.6 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Sonnet 4.5 on Google Cloud (deprecated) |   |   |   |   |   |   |   |
| Anthropic's Claude Haiku 4.5 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude 3.7 Sonnet on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude 3.5 Haiku on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude 3 Haiku on Google Cloud (deprecated) |   |   |   |   |   |   |   |
| Mistral models ||||||||
| Mistral Medium 3 |   |   |   |   |   |   |   |
| Mistral OCR (25.05) |   |   |   |   |   |   |   |
| Mistral Small 3.1 (25.03) |   |   |   |   |   |   |   |
| Mistral Large (24.07) |   |   |   |   |   |   |   |
| Codestral 2 |   |   |   |   |   |   |   |
| Codestral (24.05) |   |   |   |   |   |   |   |
| Grok models ||||||||
| Grok 4.7 |   |   |   |   |   |   |   |
| Grok 4.6 |   |   |   |   |   |   |   |
| Grok 4.20 (Reasoning) |   |   |   |   |   |   |   |
| Grok 4.20 (Non-reasoning) |   |   |   |   |   |   |   |

### Americas

|   | Montréal (northamerica-northeast1) | São Paulo (southamerica-east1) |
|---|---|---|
| Anthropic models |||
| Anthropic's Claude Haiku 5.5 on Google Cloud |   |   |
| Anthropic's Claude Sonnet 5.5 on Google Cloud |   |   |
| Anthropic's Claude Sonnet 5 on Google Cloud |   |   |
| Anthropic's Claude Opus 5.5 on Google Cloud |   |   |
| Anthropic's Claude Opus 5 on Google Cloud |   |   |
| Anthropic's Claude Fable 5.2 on Google Cloud |   |   |
| Anthropic's Claude Fable 5.1 on Google Cloud |   |   |
| Anthropic's Claude Fable 5 on Google Cloud |   |   |
| Anthropic's Claude Opus 4.8 on Google Cloud |   |   |
| Anthropic's Claude Opus 4.7 on Google Cloud |   |   |
| Anthropic's Claude Opus 4.6 on Google Cloud |   |   |
| Anthropic's Claude Opus 4.5 on Google Cloud (deprecated) |   |   |
| Anthropic's Claude Sonnet 4.6 on Google Cloud |   |   |
| Anthropic's Claude Sonnet 4.5 on Google Cloud (deprecated) |   |   |
| Anthropic's Claude Haiku 4.5 on Google Cloud |   |   |
| Anthropic's Claude 3.7 Sonnet on Google Cloud |   |   |
| Anthropic's Claude 3.5 Haiku on Google Cloud |   |   |
| Anthropic's Claude 3 Haiku on Google Cloud (deprecated) |   |   |
| Mistral models |||
| Mistral Medium 3 |   |   |
| Mistral OCR (25.05) |   |   |
| Mistral Small 3.1 (25.03) |   |   |
| Mistral Large (24.07) |   |   |
| Codestral 2 |   |   |
| Codestral (24.05) |   |   |
| Grok models |||
| Grok 4.7 |   |   |
| Grok 4.6 |   |   |
| Grok 4.20 (Reasoning) |   |   |
| Grok 4.20 (Non-reasoning) |   |   |

### Europe

|   | London (europe-west2) | Belgium (europe-west1) | Netherlands (europe-west4) | Zürich (europe-west6) | Frankfurt (europe-west3) | Finland (europe-north1) | Warsaw (europe-central2) | Milan (europe-west8) | Madrid (europe-southwest1) | Paris (europe-west9) |
|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic models |||||||||||
| Anthropic's Claude Haiku 5.5 on Google Cloud |   |   |   |   |   |   |   |   |   |   |
| Anthropic's Claude Sonnet 5.5 on Google Cloud |   |   |   |   |   |   |   |   |   |   |
| Anthropic's Claude Sonnet 5 on Google Cloud |   |   |   |   |   |   |   |   |   |   |
| Anthropic's Claude Opus 5.5 on Google Cloud |   |   |   |   |   |   |   |   |   |   |
| Anthropic's Claude Opus 5 on Google Cloud |   |   |   |   |   |   |   |   |   |   |
| Anthropic's Claude Fable 5.2 on Google Cloud |   |   |   |   |   |   |   |   |   |   |
| Anthropic's Claude Fable 5.1 on Google Cloud |   |   |   |   |   |   |   |   |   |   |
| Anthropic's Claude Fable 5 on Google Cloud |   |   |   |   |   |   |   |   |   |   |
| Anthropic's Claude Opus 4.8 on Google Cloud |   |   |   |   |   |   |   |   |   |   |
| Anthropic's Claude Opus 4.7 on Google Cloud |   |   |   |   |   |   |   |   |   |   |
| Anthropic's Claude Opus 4.6 on Google Cloud |   |   |   |   |   |   |   |   |   |   |
| Anthropic's Claude Opus 4.5 on Google Cloud (deprecated) |   |   |   |   |   |   |   |   |   |   |
| Anthropic's Claude Sonnet 4.6 on Google Cloud |   |   |   |   |   |   |   |   |   |   |
| Anthropic's Claude Sonnet 4.5 on Google Cloud (deprecated) |   |   |   |   |   |   |   |   |   |   |
| Anthropic's Claude Haiku 4.5 on Google Cloud |   |   |   |   |   |   |   |   |   |   |
| Anthropic's Claude 3.7 Sonnet on Google Cloud |   |   |   |   |   |   |   |   |   |   |
| Anthropic's Claude 3.5 Haiku on Google Cloud |   |   |   |   |   |   |   |   |   |   |
| Anthropic's Claude 3 Haiku on Google Cloud (deprecated) |   |   |   |   |   |   |   |   |   |   |
| Mistral models |||||||||||
| Mistral Medium 3 |   |   |   |   |   |   |   |   |   |   |
| Mistral OCR (25.05) |   |   |   |   |   |   |   |   |   |   |
| Mistral Small 3.1 (25.03) |   |   |   |   |   |   |   |   |   |   |
| Mistral Large (24.07) |   |   |   |   |   |   |   |   |   |   |
| Codestral 2 |   |   |   |   |   |   |   |   |   |   |
| Codestral (24.05) |   |   |   |   |   |   |   |   |   |   |
| Grok models |||||||||||
| Grok 4.7 |   |   |   |   |   |   |   |   |   |   |
| Grok 4.6 |   |   |   |   |   |   |   |   |   |   |
| Grok 4.20 (Reasoning) |   |   |   |   |   |   |   |   |   |   |
| Grok 4.20 (Non-reasoning) |   |   |   |   |   |   |   |   |   |   |

### Asia Pacific

|   | Mumbai (asia-south1) | Singapore (asia-southeast1) | Hong Kong (asia-east2) | Taiwan (asia-east1) | Tokyo (asia-northeast1) | Sydney (australia-southeast1) | Seoul (asia-northeast3) |
|---|---|---|---|---|---|---|---|
| Anthropic models ||||||||
| Anthropic's Claude Haiku 5.5 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Sonnet 5.5 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Sonnet 5 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Opus 5.5 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Opus 5 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Fable 5.2 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Fable 5.1 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Fable 5 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Opus 4.8 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Opus 4.7 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Opus 4.6 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Opus 4.5 on Google Cloud (deprecated) |   |   |   |   |   |   |   |
| Anthropic's Claude Sonnet 4.6 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Sonnet 4.5 on Google Cloud (deprecated) |   |   |   |   |   |   |   |
| Anthropic's Claude Haiku 4.5 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude 3.7 Sonnet on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude 3.5 Haiku on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude 3 Haiku on Google Cloud (deprecated) |   |   |   |   |   |   |   |
| Mistral models ||||||||
| Mistral Medium 3 |   |   |   |   |   |   |   |
| Mistral OCR (25.05) |   |   |   |   |   |   |   |
| Mistral Small 3.1 (25.03) |   |   |   |   |   |   |   |
| Mistral Large (24.07) |   |   |   |   |   |   |   |
| Codestral 2 |   |   |   |   |   |   |   |
| Codestral (24.05) |   |   |   |   |   |   |   |
| Grok models ||||||||
| Grok 4.7 |   |   |   |   |   |   |   |
| Grok 4.6 |   |   |   |   |   |   |   |
| Grok 4.20 (Reasoning) |   |   |   |   |   |   |   |
| Grok 4.20 (Non-reasoning) |   |   |   |   |   |   |   |

### Middle East

|   | Tel Aviv (me-west1) | Doha (me-central1) | Dammam (me-central2) |
|---|---|---|---|
| Anthropic models ||||
| Anthropic's Claude Haiku 5.5 on Google Cloud |   |   |   |
| Anthropic's Claude Sonnet 5.5 on Google Cloud |   |   |   |
| Anthropic's Claude Sonnet 5 on Google Cloud |   |   |   |
| Anthropic's Claude Opus 5.5 on Google Cloud |   |   |   |
| Anthropic's Claude Opus 5 on Google Cloud |   |   |   |
| Anthropic's Claude Fable 5.2 on Google Cloud |   |   |   |
| Anthropic's Claude Fable 5.1 on Google Cloud |   |   |   |
| Anthropic's Claude Fable 5 on Google Cloud |   |   |   |
| Anthropic's Claude Opus 4.8 on Google Cloud |   |   |   |
| Anthropic's Claude Opus 4.7 on Google Cloud |   |   |   |
| Anthropic's Claude Opus 4.6 on Google Cloud |   |   |   |
| Anthropic's Claude Opus 4.5 on Google Cloud (deprecated) |   |   |   |
| Anthropic's Claude Sonnet 4.6 on Google Cloud |   |   |   |
| Anthropic's Claude Sonnet 4.5 on Google Cloud (deprecated) |   |   |   |
| Anthropic's Claude Haiku 4.5 on Google Cloud |   |   |   |
| Anthropic's Claude 3.7 Sonnet on Google Cloud |   |   |   |
| Anthropic's Claude 3.5 Haiku on Google Cloud |   |   |   |
| Anthropic's Claude 3 Haiku on Google Cloud (deprecated) |   |   |   |
| Mistral models ||||
| Mistral Medium 3 |   |   |   |
| Mistral OCR (25.05) |   |   |   |
| Mistral Small 3.1 (25.03) |   |   |   |
| Mistral Large (24.07) |   |   |   |
| Codestral 2 |   |   |   |
| Codestral (24.05) |   |   |   |
| Grok models ||||
| Grok 4.7 |   |   |   |
| Grok 4.6 |   |   |   |
| Grok 4.20 (Reasoning) |   |   |   |
| Grok 4.20 (Non-reasoning) |   |   |   |

## Google Cloud open model endpoint locations

Google serves requests from the region that you specified. For some models,
Google also offers a global endpoint to improve overall availability and reduce
error rates. The global endpoint can have a separate set of quotas from the
regional endpoint and doesn't support data residency requirements. For more
information, see [Agent Platform open models for
MaaS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/use-open-models).

Open model endpoints for Agent Platform are available in
the following regions:

### Global

|   | Global (global) |
|---|---|
| Deepseek models ||
| [DeepSeek-V4.1-Flash-1017](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas) preview <br /> `(deepseek-v4.1-flash-1017-maas)` |   |
| [DeepSeek-V4.1-Flash](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-maas) preview <br /> `(deepseek-v4.1-flash-maas)` |   |
| Google models ||
| [Gemma 4 26B A4B IT](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-4-26b-a4b-it-maas) experimental <br /> `(gemma-4-26b-a4b-it-maas)` |   |
| ZAI.org models ||
| [GLM 5.2](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5.2-maas) preview <br /> `(glm-5.2-maas)` |   |
| OpenAI models ||
| [gpt-oss 120B](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas) <br /> `(gpt-oss-120b-maas)` |   |
| Llama models ||
| Llama 4 Maverick 17B-128E |   |
| Llama 4 Scout 17B-16E |   |

### Multi-region

|   | United States multi-region (us) | European Union multi-region (eu) |
|---|---|---|
| Deepseek models |||
| [DeepSeek-V4.1-Flash-1017](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas) preview <br /> `(deepseek-v4.1-flash-1017-maas)` |   |   |
| [DeepSeek-V4.1-Flash](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-maas) preview <br /> `(deepseek-v4.1-flash-maas)` |   |   |
| Google models |||
| [Gemma 4 26B A4B IT](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-4-26b-a4b-it-maas) experimental <br /> `(gemma-4-26b-a4b-it-maas)` |   |   |
| ZAI.org models |||
| [GLM 5.2](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5.2-maas) preview <br /> `(glm-5.2-maas)` |   |   |
| OpenAI models |||
| [gpt-oss 120B](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas) <br /> `(gpt-oss-120b-maas)` |   |   |
| Llama models |||
| Llama 4 Maverick 17B-128E |   |   |
| Llama 4 Scout 17B-16E |   |   |

### United States

|   | Oregon (us-west1) | Las Vegas (us-west4) | Iowa (us-central1) | South Carolina (us-east1) | N. Virginia (us-east4) | Columbus (us-east5) | Dallas (us-south1) |
|---|---|---|---|---|---|---|---|
| Deepseek models ||||||||
| [DeepSeek-V4.1-Flash-1017](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas) preview <br /> `(deepseek-v4.1-flash-1017-maas)` |   |   |   |   |   |   |   |
| [DeepSeek-V4.1-Flash](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-maas) preview <br /> `(deepseek-v4.1-flash-maas)` |   |   |   |   |   |   |   |
| Google models ||||||||
| [Gemma 4 26B A4B IT](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-4-26b-a4b-it-maas) experimental <br /> `(gemma-4-26b-a4b-it-maas)` |   |   |   |   |   |   |   |
| ZAI.org models ||||||||
| [GLM 5.2](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5.2-maas) preview <br /> `(glm-5.2-maas)` |   |   |   |   |   |   |   |
| OpenAI models ||||||||
| [gpt-oss 120B](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas) <br /> `(gpt-oss-120b-maas)` |   |   |   |   |   |   |   |
| Llama models ||||||||
| Llama 4 Maverick 17B-128E |   |   |   |   |   |   |   |
| Llama 4 Scout 17B-16E |   |   |   |   |   |   |   |

### Americas

|   | Montréal (northamerica-northeast1) | São Paulo (southamerica-east1) |
|---|---|---|
| Deepseek models |||
| [DeepSeek-V4.1-Flash-1017](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas) preview <br /> `(deepseek-v4.1-flash-1017-maas)` |   |   |
| [DeepSeek-V4.1-Flash](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-maas) preview <br /> `(deepseek-v4.1-flash-maas)` |   |   |
| Google models |||
| [Gemma 4 26B A4B IT](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-4-26b-a4b-it-maas) experimental <br /> `(gemma-4-26b-a4b-it-maas)` |   |   |
| ZAI.org models |||
| [GLM 5.2](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5.2-maas) preview <br /> `(glm-5.2-maas)` |   |   |
| OpenAI models |||
| [gpt-oss 120B](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas) <br /> `(gpt-oss-120b-maas)` |   |   |
| Llama models |||
| Llama 4 Maverick 17B-128E |   |   |
| Llama 4 Scout 17B-16E |   |   |

### Europe

|   | London (europe-west2) | Belgium (europe-west1) | Netherlands (europe-west4) | Zürich (europe-west6) | Frankfurt (europe-west3) | Finland (europe-north1) | Warsaw (europe-central2) | Milan (europe-west8) | Madrid (europe-southwest1) | Paris (europe-west9) |
|---|---|---|---|---|---|---|---|---|---|---|
| Deepseek models |||||||||||
| [DeepSeek-V4.1-Flash-1017](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas) preview <br /> `(deepseek-v4.1-flash-1017-maas)` |   |   |   |   |   |   |   |   |   |   |
| [DeepSeek-V4.1-Flash](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-maas) preview <br /> `(deepseek-v4.1-flash-maas)` |   |   |   |   |   |   |   |   |   |   |
| Google models |||||||||||
| [Gemma 4 26B A4B IT](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-4-26b-a4b-it-maas) experimental <br /> `(gemma-4-26b-a4b-it-maas)` |   |   |   |   |   |   |   |   |   |   |
| ZAI.org models |||||||||||
| [GLM 5.2](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5.2-maas) preview <br /> `(glm-5.2-maas)` |   |   |   |   |   |   |   |   |   |   |
| OpenAI models |||||||||||
| [gpt-oss 120B](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas) <br /> `(gpt-oss-120b-maas)` |   |   |   |   |   |   |   |   |   |   |
| Llama models |||||||||||
| Llama 4 Maverick 17B-128E |   |   |   |   |   |   |   |   |   |   |
| Llama 4 Scout 17B-16E |   |   |   |   |   |   |   |   |   |   |

### Asia Pacific

|   | Mumbai (asia-south1) | Singapore (asia-southeast1) | Hong Kong (asia-east2) | Taiwan (asia-east1) | Tokyo (asia-northeast1) | Sydney (australia-southeast1) | Seoul (asia-northeast3) |
|---|---|---|---|---|---|---|---|
| Deepseek models ||||||||
| [DeepSeek-V4.1-Flash-1017](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas) preview <br /> `(deepseek-v4.1-flash-1017-maas)` |   |   |   |   |   |   |   |
| [DeepSeek-V4.1-Flash](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-maas) preview <br /> `(deepseek-v4.1-flash-maas)` |   |   |   |   |   |   |   |
| Google models ||||||||
| [Gemma 4 26B A4B IT](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-4-26b-a4b-it-maas) experimental <br /> `(gemma-4-26b-a4b-it-maas)` |   |   |   |   |   |   |   |
| ZAI.org models ||||||||
| [GLM 5.2](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5.2-maas) preview <br /> `(glm-5.2-maas)` |   |   |   |   |   |   |   |
| OpenAI models ||||||||
| [gpt-oss 120B](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas) <br /> `(gpt-oss-120b-maas)` |   |   |   |   |   |   |   |
| Llama models ||||||||
| Llama 4 Maverick 17B-128E |   |   |   |   |   |   |   |
| Llama 4 Scout 17B-16E |   |   |   |   |   |   |   |

### Middle East

|   | Tel Aviv (me-west1) | Doha (me-central1) | Dammam (me-central2) |
|---|---|---|---|
| Deepseek models ||||
| [DeepSeek-V4.1-Flash-1017](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas) preview <br /> `(deepseek-v4.1-flash-1017-maas)` |   |   |   |
| [DeepSeek-V4.1-Flash](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-maas) preview <br /> `(deepseek-v4.1-flash-maas)` |   |   |   |
| Google models ||||
| [Gemma 4 26B A4B IT](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-4-26b-a4b-it-maas) experimental <br /> `(gemma-4-26b-a4b-it-maas)` |   |   |   |
| ZAI.org models ||||
| [GLM 5.2](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5.2-maas) preview <br /> `(glm-5.2-maas)` |   |   |   |
| OpenAI models ||||
| [gpt-oss 120B](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas) <br /> `(gpt-oss-120b-maas)` |   |   |   |
| Llama models ||||
| Llama 4 Maverick 17B-128E |   |   |   |
| Llama 4 Scout 17B-16E |   |   |   |