This page shows you how to use Vertex AI Studio to convert speech to text.

To learn how to convert text to speech, see
[Generate speech with Gemini TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt).

## Convert speech to text

To convert speech to text, do the following:

1. In the Agent Platform section of the Google Cloud console, go to
   the **Vertex AI Studio** page.

   [Go to Vertex AI Studio](https://console.cloud.google.com/agent-platform/studio/overview)
2. Click **Generate speech**.

3. Select the **Speech-to-text** tab.

4. In **Speech** , click **Browse** to select the audio file that you want to
   convert to text.

5. In the **Language** selector box, select the language of the speech in the
   audio file.

6. Click **Submit**.

   The converted text appears in **Text**.

## Limitations

- Audio files can be a maximum 60 seconds or 10 MB (whichever is less).
- Files are transcribed with the [Chirp](https://cloud.google.com/speech-to-text/v2/docs/usm/usm-model) model.
- Only 16-bit linear PCM WAV files are supported.

You can use the [Speech-to-Text UI](https://docs.cloud.google.com/speech-to-text/docs/transcribe-console) directly to overcome these limitations.

## What's next

- For more models, advanced features, and ability to transcribe files up to 8 hours, see [Speech-to-Text](https://docs.cloud.google.com/speech-to-text/docs/transcribe-console).