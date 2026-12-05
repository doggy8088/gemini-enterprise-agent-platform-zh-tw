Gemini 3.8 Flash-Lite TTS (`gemini-3.8-flash-lite-tts`) is Google's fast,
cost-efficient text-to-speech model for high-throughput production workloads,
available through Gemini Enterprise.

## Capabilities

- **High-throughput efficiency**: Built for bulk production, conversational voice agent cascades, read-aloud features, and everyday single-speaker speech in 103 languages.
- **Same schema as Gemini 3.8 Flash TTS** : Uses the same request schema and prompting format as `gemini-3.8-flash-tts`, so you can switch models by changing the model ID.
- **Voice options** : Works with 30 prebuilt voices, more than 2,000 curated voices in the Extended Voice Library, voices that you create with [Voice design](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt) or [Voice remixing](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-remixing.md.txt), and voices that you replicate with [Voice replication](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-replication.md.txt).

For features, code samples, and prompting guidance, see
[Generate speech with Gemini TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt).

## When to use which TTS model

Both Gemini 3.8 TTS models share the same request schema and prompting format.
Choose the model that fits your workload:

| Feature or workload | Gemini 3.8 Flash-Lite TTS (`gemini-3.8-flash-lite-tts`) | [Gemini 3.8 Flash TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts.md.txt) (`gemini-3.8-flash-tts`) |
|---|---|---|
| **Primary strength** | High throughput, low latency, and cost efficiency | Voice fidelity, acting nuance, and dialect coverage |
| **Best use cases** | High-volume production, real-time voice agent cascades, read-aloud features, voice replication, everyday single-speaker speech | Audiobooks, studio narration, complex multi-speaker dialogue, frequent vocal-burst tags, difficult pronunciation, regional dialects |
| **Supported languages** | 103 languages | 132 languages |


[Try in Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3.8-flash-lite-tts)
[View in Model Garden](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemini-3.8-flash-lite-tts)

[Developer guide](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt)
[Pricing](https://cloud.google.com/model-garden/pricing)

| Model ID | `gemini-3.8-flash-lite-tts` ||
| Modalities | Text Input only Image Not supported Audio Output only Video Not supported ||
| Token limits | Input token limit | 8,192 |
| Token limits | Output token limit | 16,384 |
| Capabilities | - [Single-speaker speech](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#single-speaker) Supported - [Multi-speaker speech](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#multi-speaker) Supported - [Streaming](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt#streaming) Supported - [Voice design](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design.md.txt) Preview feature Supported - [Voice remixing](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-remixing.md.txt) Preview feature Supported - [Voice replication](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-replication.md.txt) Preview feature Supported ||
| Consumption options | - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) Supported ||
| Supported regions | **[Model availability](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)** | - Global: `global` - Multi-region: `us`, `eu` |
| Supported regions |
| Supported regions |
| Supported regions |
|---|---|---|
| **[ML processing](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt)** | - Multi-region: `us`, `eu` |
| **[Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)** | - Global: `global` - Multi-region: `us`, `eu` |
| **Voices API (Preview)** | - Global: `global` |

## Get started

The following example generates single-speaker speech and saves it as a WAV
file:

### Console

1. Open [Gemini 3.8 Flash-Lite TTS in Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3.8-flash-lite-tts).
2. In the settings panel, choose a **Voice** , a **Language** (or keep **Auto-detect** ), and an optional **Style** description (for example, `cheerful and friendly`).
3. Enter the transcript to speak in the prompt box and submit it to generate, play, or download the WAV audio. Click **Get code** to export the request as Python, JavaScript, or curl.

### Python

```python
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

response = client.models.generate_content(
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
  https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.8-flash-lite-tts:generateContent \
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

If you use `gemini-3.1-flash-tts-preview` or another earlier Gemini TTS model,
see
the [migration guide](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/migration-guide.md.txt).