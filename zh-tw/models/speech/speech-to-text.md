---
title: "語音轉文字"
original_title: "Speech-to-text"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/speech/speech-to-text"
lastmod: "2026-11-20T00:24:58+00:00"
---

本頁說明如何使用 Vertex AI Studio 將語音轉換為文字。

如要瞭解如何將文字轉換為語音，請參閱
[使用 Gemini TTS 產生語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview.md.txt)。

## 將語音轉換為文字

如要將語音轉換為文字，請按照下列步驟操作：

1. 在 Google Cloud 控制台的 Agent Platform 區段中，前往
   **Vertex AI Studio** 頁面。

   [前往 Vertex AI Studio](https://console.cloud.google.com/agent-platform/studio/overview)
2. 按一下 **Generate speech**。

3. 選取 **Speech-to-text** 分頁。

4. 在 **Speech** 中，按一下 **Browse**，選取您要轉換為文字的音訊檔案。

5. 在 **Language** 選取框中，選取音訊檔案中語音的語言。

6. 按一下 **Submit**。

   轉換後的文字會出現在 **Text** 中。

## 限制

- 音訊檔案長度上限為 60 秒或 10 MB（以較小者為準）。
- 檔案會使用 [Chirp](https://cloud.google.com/speech-to-text/v2/docs/usm/usm-model) 模型進行轉錄。
- 僅支援 16 位元線性 PCM WAV 檔案。

您可以直接使用 [Speech-to-Text UI](https://docs.cloud.google.com/speech-to-text/docs/transcribe-console) 來克服這些限制。

## 後續步驟

- 如需更多模型、進階功能，以及轉錄長達 8 小時檔案的能力，請參閱 [Speech-to-Text](https://docs.cloud.google.com/speech-to-text/docs/transcribe-console)。
