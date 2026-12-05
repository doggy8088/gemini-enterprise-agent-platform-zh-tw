> [!NOTE]
> To learn more,
> run the "Gemini 3.8 Flash TTS" notebook in one of the following
> environments:
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/audio/speech/getting-started/gemini_3_8_flash_tts.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Faudio%2Fspeech%2Fgetting-started%2Fgemini_3_8_flash_tts.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/audio/speech/getting-started/gemini_3_8_flash_tts.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/audio/speech/getting-started/gemini_3_8_flash_tts.ipynb)

The Gemini text-to-speech (TTS) models convert text into single-speaker or
multi-speaker audio. You can control the *style* , *accent* , *pace* , and *tone*
of the audio with structured turn metadata (`speech_metadata`) and inline vocal
tags.

This page shows you how to generate speech with the following models using the
`generateContent` and `streamGenerateContent` methods of the Gemini Enterprise API:

- [Gemini 3.8 Flash TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts.md.txt) (`gemini-3.8-flash-tts`)
- [Gemini 3.8 Flash-Lite TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts.md.txt) (`gemini-3.8-flash-lite-tts`)

The TTS models are tailored for exact text recitation with fine-grained control
over style and sound, such as narration, audiobooks, and voice agent responses.
For interactive, real-time conversations with audio input and output, use
[Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) instead.

If you use an earlier Gemini TTS model, such as `gemini-3.1-flash-tts-preview`,
see the
[migration guide](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/migration-guide.md.txt).

To try single-speaker speech generation without writing code, open
Gemini 3.8 Flash TTS in Agent Studio:

[Try Gemini 3.8 TTS in Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3.8-flash-tts)

## Supported models

| Model | Single speaker | Multi-speaker | Streaming | [Voice design](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt) (Preview) | [Voice remixing](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-remixing.md.txt) (Preview) | [Voice replication](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-replication.md.txt) (Preview) |
|---|---|---|---|---|---|---|
| [Gemini 3.8 Flash TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts.md.txt) (`gemini-3.8-flash-tts`) | Yes | Yes | Yes | Yes | Yes | Yes |
| [Gemini 3.8 Flash-Lite TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts.md.txt) (`gemini-3.8-flash-lite-tts`) | Yes | Yes | Yes | Yes | Yes | Yes |
| [Gemini 3.1 Flash TTS Preview](https://docs.cloud.google.com/text-to-speech/docs/gemini-tts.md.txt#gemini-3-1-flash-tts-preview) (`gemini-3.1-flash-tts-preview`) | Yes | Yes | Yes | No | No | No |
| [Gemini 2.5 Pro TTS](https://docs.cloud.google.com/text-to-speech/docs/gemini-tts.md.txt#gemini-2-5-pro-tts) (`gemini-2.5-pro-tts`) | Yes | Yes | Yes | No | No | No |
| [Gemini 2.5 Flash TTS](https://docs.cloud.google.com/text-to-speech/docs/gemini-tts.md.txt#gemini-2-5-flash-tts) (`gemini-2.5-flash-tts`) | Yes | Yes | Yes | No | No | No |

The samples and features on this page apply to the Gemini 3.8 TTS models. For
the earlier models, see [Gemini-TTS](https://docs.cloud.google.com/text-to-speech/docs/gemini-tts.md.txt) in the
Google Cloud Text-to-Speech documentation.

### When to use which model

Both Gemini 3.8 TTS models share the same request schema and prompting format,
so you can switch between them by changing the model ID:

- **Use [Gemini 3.8 Flash TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts.md.txt) (`gemini-3.8-flash-tts`)** when acoustic fidelity, nuanced acting, and expressive control are the top priority. It suits studio-grade creative work, complex multi-speaker dialogue, frequent vocal-burst tags, difficult pronunciations, regional or minority dialects, and long-form narration that needs a stable voice and room tone.
- **Use [Gemini 3.8 Flash-Lite TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts.md.txt) (`gemini-3.8-flash-lite-tts`)** for fast, cost-efficient production workloads. It's the recommended replacement for `gemini-3.1-flash-tts-preview`, and suits high-volume batch production, conversational voice agent cascades, read-aloud features, voice replication, and everyday single-speaker speech across major languages.

## Before you begin

1. [Set up a project and enable the Gemini Enterprise API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start.md.txt).
2. [Configure Application Default Credentials](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/gcp-auth.md.txt) for your development environment.
3. To use the Python samples, install version 2.33.0 or later of the
   [Google Gen AI SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/libraries.md.txt):

   ```bash
   pip install --upgrade "google-genai>=2.33.0"
   ```

### Available locations and regional endpoints

The Gemini 3.8 TTS models are available in the `global` location and in the `us`
and `eu` multi-region locations:

| Location | Location parameter | Endpoint |
|---|---|---|
| Global | `global` | `https://aiplatform.googleapis.com` |
| United States (multi-region) | `us` | `https://aiplatform.us.rep.googleapis.com` |
| European Union (multi-region) | `eu` | `https://aiplatform.eu.rep.googleapis.com` |

For lower time to first audio (TTFA) on streaming requests, use the `us` or
`eu` multi-region endpoint instead of the `global` endpoint. The `global`
endpoint routes requests across regions worldwide, which can increase network
latency before the first audio chunk arrives.

> [!NOTE]
> **Note:** User-owned custom voices (voices created with voice design, voice remixing, or voice replication) are only available in the `global` location.

To direct requests to a regional endpoint, set `location="us"` (or
`location="eu"`) when initializing the client in the SDK, or send requests to
the corresponding multi-region hostname (`https://aiplatform.us.rep.googleapis.com`
or `https://aiplatform.eu.rep.googleapis.com`) with the matching location path
in the REST URL:

### Python

```python
from google import genai

# Set location to 'us' or 'eu' for multi-region routing (or 'global' for global)
client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="us",
)

response = client.models.generate_content(
    model="gemini-3.8-flash-tts",
    contents=[{
        "role": "user",
        "parts": [{
            "text": "Have a wonderful day!",
            "speech_metadata": {"style": "cheerful and friendly"},
        }],
    }],
    config={
        "response_modalities": ["AUDIO"],
        "speech_config": {"voice_config": {"voice": "Kore"}},
    },
)

with open("out.wav", "wb") as f:
    f.write(response.candidates[0].content.parts[0].inline_data.data)
```

### REST

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://aiplatform.us.rep.googleapis.com/v1/projects/PROJECT_ID/locations/us/publishers/google/models/gemini-3.8-flash-tts:generateContent \
  -d '{
    "contents": [{
      "role": "user",
      "parts": [{
        "text": "Have a wonderful day!",
        "speechMetadata": {"style": "cheerful and friendly"}
      }]
    }],
    "generationConfig": {
      "responseModalities": ["AUDIO"],
      "speechConfig": {
        "voiceConfig": {"voice": "Kore"}
      }
    }
  }' | jq -r '.candidates[0].content.parts[0].inlineData.data' | base64 --decode > out.wav
```

## Single-speaker TTS

To convert text to single-speaker audio, pass the verbatim transcript in
`parts[].text`, add optional turn-level styling in `parts[].speech_metadata`,
and set the voice in `speechConfig.voiceConfig.voice`. The `voice` field accepts
a [prebuilt voice](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#prebuilt-voices) name, an
[Extended Voice Library](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#voice-library) voice ID, or the ID (`voice_...`) of a
[designed](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt),
[remixed](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-remixing.md.txt), or
[replicated](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-replication.md.txt) voice (or an optional
stateless `voicekey_...` key).

By default, unary requests return a complete WAV file (16-bit PCM, 24 kHz,
mono), so you can write the audio bytes directly to a `.wav` file. Streaming
requests return raw PCM chunks instead. For details and other encodings, see
[Audio output formats](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#audio-output-formats).

### Console

1. Open [Gemini 3.8 Flash TTS](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3.8-flash-tts) or [Gemini 3.8 Flash-Lite TTS](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3.8-flash-lite-tts) in Agent Studio.
2. In the settings panel, choose a prebuilt **Voice** , a **Language** (or keep **Auto-detect** ), and an optional **Style** description (for example, `cheerful and friendly`).
3. Enter the transcript to speak in the prompt box and submit it to generate, play, or download the WAV audio. Click **Get code** to export the request as Python, JavaScript, or curl.

> [!NOTE]
> **Note:** Multi-speaker dialogue, streaming audio chunks, and custom voices (`voice_...` and `voicekey_...`) are configured through the API or SDK.

### Python

```python
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

response = client.models.generate_content(
    model="gemini-3.8-flash-tts",
    contents=[{
        "role": "user",
        "parts": [{
            "text": "Have a wonderful day!",
            "speech_metadata": {"style": "cheerful and friendly"},
        }],
    }],
    config={
        "response_modalities": ["AUDIO"],
        "speech_config": {"voice_config": {"voice": "Kore"}},
    },
)

# The SDK has already decoded the base64 audio, so inline_data.data is a
# complete WAV file by default.
with open("out.wav", "wb") as f:
    f.write(response.candidates[0].content.parts[0].inline_data.data)
```

### REST

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.8-flash-tts:generateContent \
  -d '{
    "contents": [{
      "role": "user",
      "parts": [{
        "text": "Have a wonderful day!",
        "speechMetadata": {"style": "cheerful and friendly"}
      }]
    }],
    "generationConfig": {
      "responseModalities": ["AUDIO"],
      "speechConfig": {
        "voiceConfig": {"voice": "Kore"}
      }
    }
  }' | jq -r '.candidates[0].content.parts[0].inlineData.data' | base64 --decode > out.wav
```

## Single-speaker streaming TTS

To receive audio while the model is still synthesizing it, use the
`streamGenerateContent` method. Streaming responses return headerless raw
16-bit PCM chunks (24 kHz, mono), so you can pass each chunk to a player, a
socket, or another audio pipeline as it arrives. In the following Python
sample, the `emit_audio` function stands in for that destination.

For lower TTFA, send streaming requests to the `us` or `eu`
[multi-region endpoint](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#regional-endpoints) instead of the `global` endpoint
(unless your request uses a custom voice, which requires `global`).

### Python

```python
from google import genai

# Use 'us' or 'eu' for lower TTFA on streaming requests (or 'global' for custom voices)
client = genai.Client(enterprise=True, project="PROJECT_ID", location="us")

def emit_audio(pcm: bytes) -> None:
    """Sends a chunk of raw 16-bit PCM audio (24 kHz, mono) downstream."""
    # Replace with your audio destination, such as a player, a WebSocket,
    # or a telephony stream.
    print(f"Received {len(pcm)} bytes of audio")

response_stream = client.models.generate_content_stream(
    model="gemini-3.8-flash-lite-tts",
    contents=[{
        "role": "user",
        "parts": [{
            "text": "Have a wonderful day!",
            "speech_metadata": {"style": "cheerful and friendly"},
        }],
    }],
    config={
        "response_modalities": ["AUDIO"],
        "speech_config": {"voice_config": {"voice": "Kore"}},
    },
)

for chunk in response_stream:
    if not chunk.candidates or not chunk.candidates[0].content:
        continue
    for part in chunk.candidates[0].content.parts or []:
        if part.inline_data and part.inline_data.data:
            emit_audio(part.inline_data.data)
```

### REST

```bash
curl -N -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.us.rep.googleapis.com/v1/projects/PROJECT_ID/locations/us/publishers/google/models/gemini-3.8-flash-lite-tts:streamGenerateContent?alt=sse" \
  -d '{
    "contents": [{
      "role": "user",
      "parts": [{
        "text": "Have a wonderful day!",
        "speechMetadata": {"style": "cheerful and friendly"}
      }]
    }],
    "generationConfig": {
      "responseModalities": ["AUDIO"],
      "speechConfig": {
        "voiceConfig": {"voice": "Kore"}
      }
    }
  }' | sed -n 's/^data: //p' \
    | jq -r '.candidates[0].content.parts[0].inlineData.data // empty' \
    | while read -r chunk; do echo "$chunk" | base64 --decode; done > streamed.pcm
```

The `streamed.pcm` file contains raw 16-bit PCM audio at 24 kHz, mono.

## Multi-speaker TTS

For dialogue between two speakers, configure both speakers in
`speechConfig.multiSpeakerVoiceConfig.speakerVoiceConfigs`. Then pass each turn
as a separate `part`, set `speech_metadata.speaker` on every turn to one of the
configured speaker names, and add an optional turn-level `style`.

Multi-speaker requests require exactly two speakers.

### Python

```python
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

response = client.models.generate_content(
    model="gemini-3.8-flash-tts",
    contents=[{
        "role": "user",
        "parts": [
            {
                "text": "How's it going today, Jane?",
                "speech_metadata": {"speaker": "Joe", "style": "cheerful and friendly"},
            },
            {
                "text": "Not too bad, how about you? Ready to test these new voices?",
                "speech_metadata": {"speaker": "Jane", "style": "calm and relaxed"},
            },
        ],
    }],
    config={
        "response_modalities": ["AUDIO"],
        "speech_config": {
            "multi_speaker_voice_config": {
                "speaker_voice_configs": [
                    {"speaker": "Joe", "voice_config": {"voice": "Puck"}},
                    {"speaker": "Jane", "voice_config": {"voice": "Kore"}},
                ]
            }
        },
    },
)

with open("dialogue.wav", "wb") as f:
    f.write(response.candidates[0].content.parts[0].inline_data.data)
```

### REST

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.8-flash-tts:generateContent \
  -d '{
    "contents": [{
      "role": "user",
      "parts": [
        {
          "text": "How'\''s it going today, Jane?",
          "speechMetadata": {"speaker": "Joe", "style": "cheerful and friendly"}
        },
        {
          "text": "Not too bad, how about you? Ready to test these new voices?",
          "speechMetadata": {"speaker": "Jane", "style": "calm and relaxed"}
        }
      ]
    }],
    "generationConfig": {
      "responseModalities": ["AUDIO"],
      "speechConfig": {
        "multiSpeakerVoiceConfig": {
          "speakerVoiceConfigs": [
            {"speaker": "Joe", "voiceConfig": {"voice": "Puck"}},
            {"speaker": "Jane", "voiceConfig": {"voice": "Kore"}}
          ]
        }
      }
    }
  }' | jq -r '.candidates[0].content.parts[0].inlineData.data' | base64 --decode > dialogue.wav
```

## Multi-speaker streaming TTS

Multi-speaker requests also support streaming. Use the same request as in
[Multi-speaker TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#multi-speaker) with the `streamGenerateContent`
method, and use the `us` or `eu` [multi-region endpoint](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#regional-endpoints)
for lower TTFA.

### Python

```python
from google import genai

# Use 'us' or 'eu' for lower TTFA on streaming requests
client = genai.Client(enterprise=True, project="PROJECT_ID", location="us")

def emit_audio(pcm: bytes) -> None:
    """Sends a chunk of raw 16-bit PCM audio (24 kHz, mono) downstream."""
    # Replace with your audio destination, such as a player, a WebSocket,
    # or a telephony stream.
    print(f"Received {len(pcm)} bytes of audio")

response_stream = client.models.generate_content_stream(
    model="gemini-3.8-flash-tts",
    contents=[{
        "role": "user",
        "parts": [
            {
                "text": "How's it going today, Jane?",
                "speech_metadata": {"speaker": "Joe", "style": "cheerful and friendly"},
            },
            {
                "text": "Not too bad, how about you? Ready to test these new voices?",
                "speech_metadata": {"speaker": "Jane", "style": "calm and relaxed"},
            },
        ],
    }],
    config={
        "response_modalities": ["AUDIO"],
        "speech_config": {
            "multi_speaker_voice_config": {
                "speaker_voice_configs": [
                    {"speaker": "Joe", "voice_config": {"voice": "Puck"}},
                    {"speaker": "Jane", "voice_config": {"voice": "Kore"}},
                ]
            }
        },
    },
)

for chunk in response_stream:
    if not chunk.candidates or not chunk.candidates[0].content:
        continue
    for part in chunk.candidates[0].content.parts or []:
        if part.inline_data and part.inline_data.data:
            emit_audio(part.inline_data.data)
```

### REST

```bash
curl -N -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.us.rep.googleapis.com/v1/projects/PROJECT_ID/locations/us/publishers/google/models/gemini-3.8-flash-tts:streamGenerateContent?alt=sse" \
  -d '{
    "contents": [{
      "role": "user",
      "parts": [
        {
          "text": "How'\''s it going today, Jane?",
          "speechMetadata": {"speaker": "Joe", "style": "cheerful and friendly"}
        },
        {
          "text": "Not too bad, how about you? Ready to test these new voices?",
          "speechMetadata": {"speaker": "Jane", "style": "calm and relaxed"}
        }
      ]
    }],
    "generationConfig": {
      "responseModalities": ["AUDIO"],
      "speechConfig": {
        "multiSpeakerVoiceConfig": {
          "speakerVoiceConfigs": [
            {"speaker": "Joe", "voiceConfig": {"voice": "Puck"}},
            {"speaker": "Jane", "voiceConfig": {"voice": "Kore"}}
          ]
        }
      }
    }
  }' | sed -n 's/^data: //p' \
    | jq -r '.candidates[0].content.parts[0].inlineData.data // empty' \
    | while read -r chunk; do echo "$chunk" | base64 --decode; done > dialogue_streamed.pcm
```

The `dialogue_streamed.pcm` file contains raw 16-bit PCM audio at 24 kHz,
mono.

## Control speech style with metadata and tags

The Gemini 3.8 TTS models treat the `text` field as a verbatim transcript.
Instructions written into the text, such as `"Say cheerfully: Hello!"` or
`"Speaker 1: Hello!"`, might be read aloud. To control delivery, split your
instructions by scope:

- **Sustained turn-level delivery (`speech_metadata.style`)** : Put emotion, delivery style, prosody, pacing, and volume that apply to a whole turn in `speech_metadata.style`. For example, `"style": "whispered urgently"`, `"style": "out of breath"`, or `"style": "warm and enthusiastic"`.
- **Point-in-time events (inline tags)** : Put momentary non-speech vocal sounds and pauses inside the transcript in angle brackets. For example, `"Wait... <short pause> did you hear that? <sigh>"` or `"Excuse me <cough> as I was saying..."`.

For more guidance, see the
[prompting guide](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/prompting-guide.md.txt).

## Voice options

The Gemini 3.8 TTS models support five ways to select or create voices:

1. **[Prebuilt voices](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#prebuilt-voices)**: 30 curated voices.
2. **[Extended Voice Library](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#voice-library)**: More than 2,000 curated preset voices across languages, regional accents, and character personas.
3. **[Voice design](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt)** (Preview): Create a custom voice from a natural-language description with the Voices API `create` method (`client.voices.create()` in the Google Gen AI SDK, or `POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/voices`). Set `type` to `VOICE_TYPE_PROMPTED` and `store` to `true`. The response returns a stored `voice_...` ID and a sample of the voice.
4. **[Voice remixing](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-remixing.md.txt)** (Preview): Create a new custom voice by editing an existing voice with the same `create` method. Set `type` to `VOICE_TYPE_PROMPTED`, `store` to `true`, `prompted.base_voice` to a prebuilt, Extended Voice Library, designed, or remixed voice, and `prompted.input` to a description of the changes. The response returns a new stored `voice_...` ID and a sample of the voice.
5. **[Voice replication](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-replication.md.txt)** (Preview): Replicate a speaker's voice from reference and consent audio with the same `create` method. Set `type` to `VOICE_TYPE_REPLICATED`. With `store: true`, the response returns a stored `voice_...` ID. With `store: false`, it returns a stateless `voicekey_...` key.

### Custom voice limits and TTL

| Voice type | Storage mode | Management | Expiration |
|---|---|---|---|
| **Stored voices** (`voice_...`, designed, remixed, or replicated) | `store: true` | Voices API `list`, `get`, and `delete` methods | **1 year after last use** |
| **Voice replication keys** (`voicekey_...`) | `store: false` | Managed by your application. Google doesn't retain the key. | **7 days after creation** |

Generating speech with a stored voice, or using it as the base voice of a
remix, restarts its one-year retention period, so a voice that you use regularly
doesn't expire. Voice creation requests are
subject to a per-project, per-minute quota. If you exceed it, the `create`
method returns a `RESOURCE_EXHAUSTED` error. For more information, see
[Quotas and system limits](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt).

### Data storage and retention

Google stores the inputs that you provide when you create a stored voice,
together with the voice artifacts derived from them, in association with the
Google Cloud project that created the voice.

When you create a *replicated voice* from a recording of a speaker, it stores
the following:

- **Reference audio**: The sample of the speaker whose voice is replicated.
- **Consent audio**: The speaker reading the required consent statement.

When you create a *designed voice* using a text description of a voice in a
prompt, it stores the following:

- The text prompt that you wrote to describe the voice.
- The voice audio generated from that prompt, which the model uses as the reference for the voice.

When you create a *remixed voice* from a base voice and a text prompt, it
stores the following:

- The text prompt that you wrote to describe the changes.
- The voice audio generated from the base voice and the prompt, which the model uses as the reference for the voice.

A designed or remixed voice has no consent audio, because it is generated from
a description rather than from a recording of a person.

Voice inputs are stored so that your voice keeps working across model updates.
Voice artifacts are regenerated from stored inputs when the underlying model is
updated. If no stored inputs are found for a voice, its artifacts can't be
regenerated, and the voice stops working after a model update. You must then
create the voice again.

The stored inputs are used only to regenerate the voice when models are
updated. They are encrypted at rest and are isolated to the project that
created the voice.

#### Retention period

Voices and all associated stored data are retained for up to one year (365
days) from the last time that you used the voice to synthesize speech. The
period starts when you create the voice, and resets each time that you send a
synthesis request that uses the voice or use the voice as the base voice of a
remix. If a voice isn't used for 365 days, the
voice, its stored inputs, and its derived artifacts are deleted.

#### Deletion by customer

You can delete a voice at any time with the Voices API
[`delete` method](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt#manage).
Deleting a voice deletes its stored inputs and its derived artifacts. Deleting
the Google Cloud project that owns a voice also deletes them, following the
standard project deletion process.

### Prebuilt voices

The following list shows each prebuilt voice name and its characteristic:

- **Achernar**: Soft
- **Achird**: Friendly
- **Algenib**: Gravelly
- **Algieba**: Smooth
- **Alnilam**: Firm
- **Aoede**: Breezy
- **Autonoe**: Bright
- **Callirrhoe**: Easy-going
- **Charon**: Informative
- **Despina**: Smooth
- **Enceladus**: Breathy
- **Erinome**: Clear
- **Fenrir**: Excitable
- **Gacrux**: Mature
- **Iapetus**: Clear
- **Kore**: Firm
- **Laomedeia**: Upbeat
- **Leda**: Youthful
- **Orus**: Firm
- **Puck**: Upbeat
- **Pulcherrima**: Forward
- **Rasalgethi**: Informative
- **Sadachbia**: Lively
- **Sadaltager**: Knowledgeable
- **Schedar**: Even
- **Sulafat**: Warm
- **Umbriel**: Easy-going
- **Vindemiatrix**: Gentle
- **Zephyr**: Bright
- **Zubenelgenubi**: Casual

### Extended Voice Library

Beyond the 30 prebuilt voices, the Extended Voice Library provides more than
2,000 curated preset voices across languages, regional accents, character
personas, and use cases such as audiobooks, conversational agents, and news.
To use a library voice, pass its ID in `speechConfig.voiceConfig.voice`, the
same way that you pass a prebuilt voice name.

To browse the library, call the Voices API `list` method (`ListVoices`). It
returns the custom voices stored in your project, followed by the prebuilt and
Extended Voice Library voices. Each library voice includes its `id` and
metadata such as `language_code`, `accent`, `gender`, `pitch`, `persona`, and
`description`. To narrow the results, use the following filters:

- `type`: The voice source: `prebuilt` for prebuilt and library voices, `prompted` for designed and remixed voices, or `replicated` for replicated voices. If you pass more than one value, the method returns voices that match any of them.
- `search`: Text to match, case-insensitively, against each voice's display name and description.

The following example searches the library for narrator voices:

### Python

```python
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

response = client.voices.list(type_=["prebuilt"], search="narrator", page_size=50)
for voice in response.voices or []:
    print(voice.id, voice.language_code, voice.gender, voice.description)
```

### REST

```bash
curl -G \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/voices \
  --data-urlencode "type=prebuilt" \
  --data-urlencode "search=narrator" \
  --data-urlencode "pageSize=50"
```

The `list` method returns up to 50 voices per page. To get the next page, pass
the `next_page_token` value from the response as the `page_token` parameter.

> [!NOTE]
> **Note:** The `list` method doesn't support filtering on other voice metadata, such as `language_code` or `gender`. Requests that set these filters fail with an `INVALID_ARGUMENT` error.

## Audio output formats

The default audio encoding depends on the method:

- **Unary requests (`generateContent`)** return a complete WAV file (`audio/wav`) with a RIFF header: 16-bit PCM, 24 kHz, mono.
- **Streaming requests (`streamGenerateContent`)** return headerless raw 16-bit signed little-endian PCM chunks (`audio/l16`) at 24 kHz, mono.

To request a different encoding, set `generationConfig.responseFormat` to an
audio format. The Gemini 3.8 TTS models support the following `mimeType`
values:

| `mimeType` value | Format | Description |
|---|---|---|
| `AUDIO_WAV` *(unary default)* | WAV (`audio/wav`) | Complete WAV file with a RIFF header (16-bit PCM, 24 kHz, mono). |
| `AUDIO_L16` *(streaming default)* | Linear PCM (`audio/l16`) | Headerless raw 16-bit signed little-endian PCM. Use for streaming, custom audio pipelines, or concatenating multi-turn clips. |
| `AUDIO_MULAW` | μ-law (`audio/mulaw`) | G.711 μ-law companded audio (8 kHz, mono), commonly used in North American and Japanese telephony. |
| `AUDIO_ALAW` | A-law (`audio/alaw`) | G.711 A-law companded audio (8 kHz, mono), commonly used in European and international telephony. |

The models ignore the `sampleRate` field. Linear PCM and WAV output is 24 kHz,
and μ-law and A-law output is 8 kHz, regardless of the rate in the response
`mimeType`. Resample the output on the client if your pipeline requires a
different sample rate.

The following example requests μ-law output for a telephony pipeline. The
Google Gen AI SDK for Python doesn't expose `responseFormat` in
`GenerateContentConfig`, so the Python sample passes it in the request body with
`http_options.extra_body`.

### Python

```python
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

response = client.models.generate_content(
    model="gemini-3.8-flash-tts",
    contents=[{"role": "user", "parts": [{"text": "Have a wonderful day!"}]}],
    config={
        "response_modalities": ["AUDIO"],
        "speech_config": {"voice_config": {"voice": "Kore"}},
        "http_options": {
            "extra_body": {
                "generationConfig": {
                    "responseFormat": [{"audio": {"mimeType": "AUDIO_MULAW"}}]
                }
            }
        },
    },
)

# The response is headerless μ-law audio at 8 kHz, mono.
with open("out.mulaw", "wb") as f:
    f.write(response.candidates[0].content.parts[0].inline_data.data)
```

### REST

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.8-flash-tts:generateContent \
  -d '{
    "contents": [{"role": "user", "parts": [{"text": "Have a wonderful day!"}]}],
    "generationConfig": {
      "responseModalities": ["AUDIO"],
      "responseFormat": [{"audio": {"mimeType": "AUDIO_MULAW"}}],
      "speechConfig": {
        "voiceConfig": {"voice": "Kore"}
      }
    }
  }' | jq -r '.candidates[0].content.parts[0].inlineData.data' | base64 --decode > out.mulaw
```

## Supported languages

The Gemini 3.8 TTS models detect the input language automatically.
Gemini 3.8 Flash TTS supports 132 languages, and Gemini 3.8 Flash-Lite TTS supports 103
languages:

| Language | Gemini 3.8 Flash TTS | Gemini 3.8 Flash-Lite TTS |
|---|---|---|
| Acehnese (Arab script) | Yes | Yes |
| Afrikaans | Yes | Yes |
| Akan | Yes | Yes |
| Amharic | Yes | Yes |
| Armenian | Yes | Yes |
| Assamese | Yes | Yes |
| Awadhi | Yes | Yes |
| Balinese | Yes | Yes |
| Bangla | Yes | Yes |
| Banjar (Arab script) | Yes | No |
| Banjar (Latn script) | Yes | Yes |
| Bashkir | Yes | No |
| Basque | Yes | Yes |
| Belarusian | Yes | Yes |
| Bemba | Yes | No |
| Bhojpuri | Yes | Yes |
| Bosnian | Yes | Yes |
| Buginese | Yes | Yes |
| Bulgarian | Yes | Yes |
| Burmese | Yes | No |
| Cantonese | Yes | Yes |
| Catalan | Yes | Yes |
| Cebuano | Yes | Yes |
| Central Kurdish | Yes | Yes |
| Chhattisgarhi | Yes | Yes |
| Chinese (Hans script) | Yes | Yes |
| Chinese (Hant script) | Yes | Yes |
| Crimean Tatar | Yes | No |
| Croatian | Yes | Yes |
| Czech | Yes | Yes |
| Danish | Yes | Yes |
| Dutch | Yes | Yes |
| Dyula | Yes | No |
| Dzongkha | Yes | No |
| Egyptian Arabic | Yes | Yes |
| English | Yes | Yes |
| Estonian | Yes | Yes |
| Filipino | Yes | Yes |
| Finnish | Yes | No |
| French | Yes | Yes |
| Galician | Yes | Yes |
| Ganda | Yes | Yes |
| Georgian | Yes | Yes |
| German | Yes | Yes |
| Greek | Yes | Yes |
| Guarani | Yes | No |
| Gujarati | Yes | Yes |
| Haitian Creole | Yes | Yes |
| Halh Mongolian | Yes | Yes |
| Hausa | Yes | Yes |
| Hebrew | Yes | Yes |
| Hindi | Yes | Yes |
| Hungarian | Yes | Yes |
| Icelandic | Yes | Yes |
| Igbo | Yes | No |
| Iloko | Yes | Yes |
| Indonesian | Yes | Yes |
| Iranian Persian | Yes | Yes |
| Italian | Yes | Yes |
| Japanese | Yes | Yes |
| Javanese | Yes | Yes |
| Kabyle | Yes | No |
| Kamba | Yes | Yes |
| Kannada | Yes | Yes |
| Kashmiri (Arab script) | Yes | Yes |
| Kashmiri (Deva script) | Yes | Yes |
| Kazakh | Yes | Yes |
| Khmer | Yes | Yes |
| Kikuyu | Yes | Yes |
| Kinyarwanda | Yes | Yes |
| Kongo | Yes | Yes |
| Korean | Yes | Yes |
| Kyrgyz | Yes | Yes |
| Lao | Yes | Yes |
| Latgalian | Yes | No |
| Lingala | Yes | Yes |
| Lithuanian | Yes | No |
| Luxembourgish | Yes | No |
| Macedonian | Yes | Yes |
| Magahi | Yes | Yes |
| Maithili | Yes | Yes |
| Malayalam | Yes | Yes |
| Maltese | Yes | Yes |
| Manipuri | Yes | Yes |
| Marathi | Yes | Yes |
| Minangkabau (Arab script) | Yes | Yes |
| Minangkabau (Latn script) | Yes | No |
| Mizo | Yes | Yes |
| Nepali (individual language) | Yes | Yes |
| Nigerian Fulfulde | Yes | Yes |
| North Azerbaijani | Yes | Yes |
| Northern Sotho | Yes | Yes |
| Northern Uzbek | Yes | Yes |
| Norwegian Bokmål | Yes | Yes |
| Norwegian Nynorsk | Yes | Yes |
| Nyanja | Yes | Yes |
| Occitan | Yes | No |
| Odia (individual language) | Yes | Yes |
| Pangasinan | Yes | No |
| Persian (Afghanistan) | Yes | Yes |
| Polish | Yes | Yes |
| Portuguese | Yes | Yes |
| Punjabi | Yes | Yes |
| Romanian | Yes | Yes |
| Russian | Yes | Yes |
| Santali | Yes | Yes |
| Serbian | Yes | Yes |
| Sindhi | Yes | No |
| Sinhala | Yes | Yes |
| Slovak | Yes | Yes |
| Slovenian | Yes | No |
| Somali | Yes | No |
| South Azerbaijani | Yes | Yes |
| Southern Pashto | Yes | Yes |
| Southern Sotho | Yes | No |
| Spanish | Yes | Yes |
| Standard Arabic (Arab script) | Yes | Yes |
| Standard Arabic (Latn script) | Yes | Yes |
| Standard Latvian | Yes | Yes |
| Standard Malay | Yes | Yes |
| Swahili (individual language) | Yes | No |
| Swati | Yes | No |
| Swedish | Yes | No |
| Tajik | Yes | No |
| Tamil | Yes | Yes |
| Telugu | Yes | Yes |
| Thai | Yes | No |
| Tigrinya | Yes | No |
| Tosk Albanian | Yes | No |
| Turkish | Yes | Yes |
| Uyghur | Yes | No |
| Vietnamese | Yes | Yes |

## Limitations

- The TTS models accept text-only input and return audio-only output.
- Multi-speaker requests require exactly two speakers. To combine designed (`voice_...`) or replicated (`voice_...` or `voicekey_...`) voices in multi-character dialogue, or to use more than two speakers, synthesize each speaker's turn individually and concatenate the audio. Request `AUDIO_L16` output for each turn, or strip the WAV header from each clip before you concatenate the clips.
- The models are available in the `global`, `us`, and `eu` locations.
- User-owned custom voices (voices created with voice design or voice replication) are only available in the `global` location.
- System instructions aren't supported.
- You can't set the output sample rate. MP3 and Ogg Opus output aren't supported.

## What's next

- Learn how to direct style, pacing, and vocal sounds in the [prompting guide](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/prompting-guide.md.txt).
- Create custom voices from a text description with [Voice design](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt) (Preview).
- Replicate a speaker's voice with [Voice replication](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-replication.md.txt) (Preview).
- Review model specifications on the [Gemini 3.8 Flash TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts.md.txt) and [Gemini 3.8 Flash-Lite TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts.md.txt) model pages.