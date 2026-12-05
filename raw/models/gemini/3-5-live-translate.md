Gemini 3.5 Live Translate supports low-latency, real-time speech-to-speech translation between 70+ languages using the `gemini-3.5-live-translate-preview` model, available through Gemini Enterprise Agent Platform. By configuring Gemini Live API with translation settings, you can stream audio in one language and receive translated audio output in another language, enabling seamless real-time voice-to-voice translation.

To get started, view the [introductory notebook for Gemini 3.5 Live Translate](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/audio/speech/getting-started/gemini_3_5_live_translate.ipynb)

## Live streaming translation

The `BidiGenerateContent` (Live) API maintains a persistent, bidirectional WebSocket connection. You stream raw audio chunks to the session and receive translated audio chunks and optional transcripts in real time.

```python
import asyncio
from google import genai
from google.genai import types

# Initialize the client
client = genai.Client(enterprise=True, project=PROJECT_ID, location=LOCATION)

model = "gemini-3.5-live-translate-preview"
config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    input_audio_transcription=types.AudioTranscriptionConfig(),
    output_audio_transcription=types.AudioTranscriptionConfig(),
    translation_config=types.TranslationConfig(
        target_language_code="pl",
        echo_target_language=True,
    ),
)

async def streaming_translation(audio_stream_generator):
    async with client.aio.live.connect(model=model, config=config) as session:
        # In a complete implementation, stream audio chunks concurrently:
        # async for chunk in audio_stream_generator:
        #     await session.send_realtime_input(
        #         audio=types.Blob(data=chunk, mime_type="audio/pcm;rate=16000")
        #     )

        async for response in session.receive():
            if response.server_content:
                server_content = response.server_content

                if server_content.input_transcription:
                    print(f"Input transcript: {server_content.input_transcription.text}")

                if server_content.output_transcription:
                    print(f"Output transcript: {server_content.output_transcription.text}")

                if server_content.model_turn:
                    for part in server_content.model_turn.parts:
                        if part.inline_data:
                            translated_audio_chunk = part.inline_data.data
                            # Process or stream translated audio (24kHz PCM)
                            print(f"Received translated audio: {len(translated_audio_chunk)} bytes")
```

## Audio specifications

Stream audio as raw, little-endian, 16-bit linear PCM:

- Input format: 16-bit linear PCM at 16kHz (mono, little-endian).

- Output format: 16-bit linear PCM at 24kHz (mono, little-endian).

- Streaming chunk size: Chunks of 100ms duration are recommended for optimal balance between throughput and latency.

```python
# Streaming an audio chunk to an active session
await session.send_realtime_input(
    audio=types.Blob(
        data=pcm_bytes,
        mime_type="audio/pcm;rate=16000",
    )
)
```

## Configuration

Live Translation is configured by attaching a `TranslationConfig` to your `LiveConnectConfig`.

### Configuration parameters

- **`target_language_code`** *(string)* : The [BCP-47 language code](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-live-translate.md.txt#supported-languages) for the desired output language (such as `"pl"`, `"es"`, `"ja"`). Defaults to `"en"`.
- **`echo_target_language`** *(boolean)* : Controls behavior when spoken input is already in the target language:
  - `True`: The model reproduces and echoes the input speech in the output stream.
  - `False`: The model remains silent when input matches the target language. Defaults to `False`.
- **`input_audio_transcription`** *(AudioTranscriptionConfig)*: Optional. Enables synchronized text transcription for the incoming source audio.
- **`output_audio_transcription`** *(AudioTranscriptionConfig)*: Optional. Enables synchronized text transcription for the outgoing translated audio.

### System instructions

You can use the `system_instruction` field (`systemInstruction` in raw WebSocket setup messages) during initial session setup to guide how the model translates speech. Use system instructions to specify:

- **Domain vocabulary and glossaries**: Define how specialized terms, acronyms, or proper nouns should be translated or preserved untranslated.
- **Formality and register**: Specify the target tone, pronoun form, or audience setting (for example, using formal singular or plural address in a presentation).
- **Speaker and addressee context**: Provide context about the setting and participants so the model preserves direct address accurately.

```python
config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    system_instruction=(
        "You are translating a live conference presentation into Spanish. "
        "Use formal Spanish (usted/ustedes). Always translate 'deployment pipeline' "
        "as 'canalización de despliegue' and keep product names like 'Cloud Run' untranslated."
    ),
    translation_config=types.TranslationConfig(
        target_language_code="es",
    ),
)
```

## Limitations

- **Input modalities**: Only audio input is supported for translation. Text input is not supported.
- **System instructions** : System instructions can only be set in the initial `setup`message. Updating system instructions mid-session (including via `clientContent` or `realtimeInput` text messages) is not supported; start a new session to change instructions. Only instructions that guide translation behavior and match `target_language_code` are supported---instructions that conflict with `target_language_code`, alter output formatting, or request non-translation tasks are unsupported and may be ignored or degrade translation output.
- **Voice replication**: Voice replication can be inconsistent. Voices might shift after long pauses, assign the wrong gender based on how the speech starts, or get stuck on one voice during rapid multi-speaker conversations.

> [!NOTE]
> **Note:** **Developer responsibility**: Developers are responsible for obtaining consent from all parties, where required, and cannot use the API in a manner that violates applicable law, regulation, or third-party rights.

- **Language detection** : Language detection struggles with heavy accents, similar languages (such as Spanish vs. Portuguese), or rapid language switches.
  - **Note**: This only impacts the input transcript; language codes and the final translation remain accurate.
- **Background audio**: The model is designed to filter out noise and music to produce clean speech, but not all background audio may be ignored.
- **Echo target language** : When `echo_target_language` is set to `True` (`echoTargetLanguage: true`), background noise or music may introduce artifacts in the translated audio when the input audio is already in the target language.

## Language support

The following languages and BCP-47 language codes are supported for Gemini 3.5 Live Translate:

| Language | BCP-47 Code | Language | BCP-47 Code |
|---|---|---|---|
| Afrikaans | `af` | Kazakh | `kk` |
| Akan | `ak` | Khmer | `km` |
| Albanian | `sq` | Kinyarwanda | `rw` |
| Amharic | `am` | Korean | `ko` |
| Arabic | `ar` | Lao | `lo` |
| Armenian | `hy` | Latvian | `lv` |
| Azerbaijani | `az` | Lithuanian | `lt` |
| Basque | `eu` | Macedonian | `mk` |
| Belarusian | `be` | Malay | `ms` |
| Bengali | `bn` | Malayalam | `ml` |
| Bulgarian | `bg` | Marathi | `mr` |
| Burmese (Myanmar) | `my` | Mongolian | `mn` |
| Catalan | `ca` | Nepali | `ne` |
| Chinese (Simplified) | `zh-Hans` | Norwegian | `no`, `nb` |
| Chinese (Traditional) | `zh-Hant` | Persian | `fa` |
| Croatian | `hr` | Polish | `pl` |
| Czech | `cs` | Portuguese (Brazil) | `pt-BR` |
| Danish | `da` | Portuguese (Portugal) | `pt-PT` |
| Dutch | `nl` | Punjabi | `pa` |
| English | `en` | Romanian | `ro` |
| Estonian | `et` | Russian | `ru` |
| Filipino | `fil` | Serbian | `sr` |
| Finnish | `fi` | Sindhi | `sd` |
| French | `fr` | Sinhala | `si` |
| Galician | `gl` | Slovak | `sk` |
| Georgian | `ka` | Slovenian | `sl` |
| German | `de` | Spanish | `es` |
| Greek | `el` | Sundanese | `su` |
| Gujarati | `gu` | Swahili | `sw` |
| Hausa | `ha` | Swedish | `sv` |
| Hebrew | `he` | Tamil | `ta` |
| Hindi | `hi` | Telugu | `te` |
| Hungarian | `hu` | Thai | `th` |
| Icelandic | `is` | Turkish | `tr` |
| Indonesian | `id` | Ukrainian | `uk` |
| Italian | `it` | Urdu | `ur` |
| Japanese | `ja` | Uzbek | `uz` |
| Javanese | `jv` | Vietnamese | `vi` |
| Kannada | `kn` | Zulu | `zu` |

## Live Agent vs. Live Translation

While both use Gemini Live API, the mental model for Live Translation differs from conversational real-time agent interactions:

| Live Agent | Live Translation |
|---|---|
| **Acts as an assistant**: Listens, reasons, and takes actions on your behalf. | **Acts as an interpreter**: Behaves as a real-time translator pipeline. |
| **Turn-based interactions**: Relies on pauses, intent detection, and interruption handling. | **Continuous stream processing**: Translates as the speaker talks without waiting for turns. |
| **Supports tools and agents**: Native support for function calling, grounding, and general instructions. | **Supports translation only**: Optimized for low-latency translation; supports system instructions to guide translation, with no tool support. |
| **Multimodal input**: Supports text, audio, video, and image inputs. | **Audio-only input**: Input is restricted to audio to maintain strict real-time latency thresholds. |
| **Granular configuration**: Configures generation, speech, tools, and system instructions. | **Simplified configuration** : Configures `target_language_code`, `echo_target_language`, and optional `system_instruction`. |

## Best practices

- Maintain consistent sampling: Ensure audio input strictly adheres to 16kHz mono PCM to prevent pitch shifts and audio artifacts.

- Handle acoustic environments: While the model filters moderate ambient noise, strong background chatter or overlapping speakers can introduce translation ambiguity.

- Evaluate echo mode per use case: Set `echo_target_language=False` for one-way interpreter setups to suppress unnecessary rebroadcasting when speakers already use the target language.


[Pricing](https://cloud.google.com/model-garden/pricing)

| Model ID | `['gemini-3.5-live-translate-preview']` ||
| Modalities | Text Output only Image Not supported Audio Input and output Video Not supported ||
| Capabilities | - [Thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) Not supported - [System instructions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction.md.txt) Not supported - [Structured output](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) Not supported - [Context caching](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) Not supported - [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt) Not supported - [Tuning](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt) Not supported - [Agentic video understanding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt#agentic-video-processing) Not supported ||
| Tools | - [Grounding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt) Not supported - [Code execution](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt) Not supported - [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) Not supported - [URL context](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/url-context.md.txt) Not supported - [Computer use](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt) Not supported ||
| APIs | - [GenerateContent API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt) Supported - [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) Not supported - [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) Supported - [Count Tokens API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count.md.txt) Not supported - [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt) Not supported ||
| Consumption options | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) Not supported - [Batch inference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) Not supported - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) Standard PayGo Supported - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) Not supported - [Fixed quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) Not supported ||
| Supported regions | **[Model availability](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)** | - Global: `global` |
| Versions | - `gemini-3.5-live-translate-preview` - Launch stage: Preview - Release date: August 2026 ||
|---|---|---|