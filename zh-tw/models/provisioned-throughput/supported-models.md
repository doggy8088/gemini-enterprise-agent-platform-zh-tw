---
title: "支援的模型"
original_title: "Supported Models"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models"
lastmod: "2026-12-04T00:47:36+00:00"
---

下表列出支援 Provisioned Throughput 的模型、每個[生成式 AI 規模單位（GSU）的輸送量與各模型的消耗率](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/measure-provisioned-throughput#gsu-burndown-rate)。

## Google 模型

Provisioned Throughput 僅支援您使用特定模型 ID（而非模型別名）直接從專案呼叫的模型。如要使用 Provisioned Throughput 對模型進行 API 呼叫，您必須使用特定的模型版本 ID（例如 `gemini-2.0-flash-001`），而非[模型版本別名](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/model-alias.md.txt)。

Provisioned Throughput 雖然能確保您模型請求的容量，但不包含、也不略過您可能使用的其他工具（例如 [Grounding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt)）的配額。視工作負載規模而定，您可能需要另外為這些工具申請額外配額。

此外，Provisioned Throughput 不支援由其他 Gemini Enterprise Agent Platform 產品呼叫的模型，例如 Gemini Enterprise Agent Platform 上的 Agent Conversation 與 Gemini Enterprise Agent Platform 上的 Agent Search。舉例來說，如果您在使用 Agent Search 時對 Gemini 3.5 Flash 進行 API 呼叫，您為 Gemini 3.5 Flash 購買的 Provisioned Throughput 訂單不會保證 Agent Search 所進行的呼叫。

Provisioned Throughput 不支援[批次預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-prediction-gemini)呼叫。

下表列出支援 Provisioned Throughput 的 Google 模型的輸送量、購買增量與消耗率。您的*每秒輸送量*定義為您每秒所有請求的提示詞輸入與產生的輸出總和。

如要瞭解您的工作負載需要多少 tokens，請參閱 [SDK tokenizer](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/list-token) 或 [countTokens API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count.md.txt)。

| **模型** | **每個 GSU 的每秒輸送量** | **單位** | **GSU 最低購買增量** | **消耗率** |
|---|---|---|---|---|
| [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt) Latest supported version: `gemini-4-neon` | 345 | Tokens | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 input audio token = 1 token 1 input text cache read token = 0.05 tokens 1 input image cache read token = 0.05 tokens 1 input video cache read token = 0.05 tokens 1 input audio cache read token = 0.05 tokens 1 output response/reasoning text token = 5 tokens **Starting January 12, 2027 (by default):** 1 input text cache write token = 1.25 tokens 1 input image cache write token = 1.25 tokens 1 input video cache write token = 1.25 tokens 1 input audio cache write token = 1.25 tokens |
| [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber) Latest supported version: `gemini-4-neon-cyber-permissive` | 345 | Tokens | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 input audio token = 1 token 1 input text cache read token = 0.05 tokens 1 input image cache read token = 0.05 tokens 1 input video cache read token = 0.05 tokens 1 input audio cache read token = 0.05 tokens 1 output response/reasoning text token = 5 tokens **Starting January 12, 2027 (by default):** 1 input text cache write token = 1.25 tokens 1 input image cache write token = 1.25 tokens 1 input video cache write token = 1.25 tokens 1 input audio cache write token = 1.25 tokens |
| [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) Latest supported version: `gemini-4-hydrogen` | 685 | Tokens | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 input audio token = 1 token 1 input text cache read token = 0.05 tokens 1 input image cache read token = 0.05 tokens 1 input video cache read token = 0.05 tokens 1 input audio cache read token = 0.05 tokens 1 output response/reasoning text token = 5 tokens **Starting January 12, 2027 (by default):** 1 input text cache write token = 1.25 tokens 1 input image cache write token = 1.25 tokens 1 input video cache write token = 1.25 tokens 1 input audio cache write token = 1.25 tokens |
| [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt) Latest supported version: `gemini-4-carbon` | 260 | Tokens | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 input audio token = 1 token 1 input text cache read token = 0.05 tokens 1 input image cache read token = 0.05 tokens 1 input video cache read token = 0.05 tokens 1 input audio cache read token = 0.05 tokens 1 output response/reasoning text token = 5 tokens |
| [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber) Latest supported version: `gemini-4-carbon-cyber-permissive` | 260 | Tokens | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 input audio token = 1 token 1 input text cache read token = 0.05 tokens 1 input image cache read token = 0.05 tokens 1 input video cache read token = 0.05 tokens 1 input audio cache read token = 0.05 tokens 1 output response/reasoning text token = 5 tokens |
| [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt) Latest supported version: `gemini-4-argon` | 260 | Tokens | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 input audio token = 1 token 1 input text cache read token = 0.05 tokens 1 input image cache read token = 0.05 tokens 1 input video cache read token = 0.05 tokens 1 input audio cache read token = 0.05 tokens 1 output response/reasoning text token = 5 tokens |
| [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber) Latest supported version: `gemini-4-argon-cyber-permissive` | 260 | Tokens | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 input audio token = 1 token 1 input text cache read token = 0.05 tokens 1 input image cache read token = 0.05 tokens 1 input video cache read token = 0.05 tokens 1 input audio cache read token = 0.05 tokens 1 output response/reasoning text token = 5 tokens |
| [Gemini 3.8 Live](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt) Latest supported version: `gemini-3.8-live` | 1,350 | Tokens | 1 | 1 input text token = 1 token 1 input audio token = 4 tokens 1 input image / video token = 1.4 tokens 1 output text token = 6 tokens 1 output audio token = 16 tokens 1 output video token = 1.4 tokens |
| [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt) Latest supported version: `gemini-3.8-flash-cyber` | 675 | Tokens | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 input audio token = 1 token 1 input text cache read token = 0.1 tokens 1 input image cache read token = 0.1 tokens 1 input video cache read token = 0.1 tokens 1 input audio cache read token = 0.1 tokens 1 output text response token = 5 tokens |
| [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt) Latest supported version: `gemini-3.8-flash` | 675 | Tokens | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 input audio token = 1 token 1 input text cache read token = 0.1 tokens 1 input image cache read token = 0.1 tokens 1 input video cache read token = 0.1 tokens 1 input audio cache read token = 0.1 tokens 1 output text response token = 5 tokens |
| [Gemini Omni 1.2 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt) Latest supported version: `gemini-omni-1.2-flash` | 685 | Tokens | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 input audio token = 1 token 1 output text token (response \& reasoning) = 6 tokens 1 output video token = 8 tokens |
| [Gemini Omni 1.1 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-1-flash.md.txt) Latest supported version: `gemini-omni-1.1-flash-preview` ([preview](https://cloud.google.com/products#product-launch-stages)) | 670 | Tokens | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 input audio token = 1 token 1 output text token (response \& reasoning) = 6 tokens 1 output video token = 12 tokens |
| [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt) Latest supported version: `gemini-3.7-flash` | 675 | Tokens | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 input audio token = 1 token 1 input text cache read token = 0.1 tokens 1 input image cache read token = 0.1 tokens 1 input video cache read token = 0.1 tokens 1 input audio cache read token = 0.1 tokens 1 output text response token = 5 tokens |
| [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt) Latest supported version: `gemini-3.6-flash` | 675 | Tokens | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 input audio token = 1 token 1 input text cache read token = 0.1 tokens 1 input image cache read token = 0.1 tokens 1 input video cache read token = 0.1 tokens 1 input audio cache read token = 0.1 tokens 1 output text response token = 5 tokens |
| [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt) Latest supported version: `gemini-3.5-flash-lite` | 3,360 | Tokens | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 input audio token = 1 token 1 input text cache read token = 0.1 tokens 1 input image cache read token = 0.1 tokens 1 input video cache read token = 0.1 tokens 1 input audio cache read token = 0.1 tokens 1 output text response token = 9 tokens |
| [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt) Latest supported version: `gemini-3.1-flash-lite-image` | 4,030 | Tokens | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 output response text token = 6 tokens 1 output reasoning text token = 6 tokens 1 output image token = 120 tokens |
| [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt) Latest supported version: `gemini-3-pro-image` | 500 | Tokens | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 output response text token = 6 tokens 1 output reasoning text token = 6 tokens 1 output image token = 60 tokens |
| [Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt) Latest supported version: `gemini-nano-banana-2.1` | 675 | Tokens | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 input text cache read token = 0.1 tokens 1 input image cache read token = 0.1 tokens 1 input video cache read token = 0.1 tokens 1 output response text token = 5 tokens 1 output reasoning text token = 5 tokens 1 output image token = 20 tokens |
| [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt) Latest supported version: `gemini-3.1-flash-image` | 2,015 | Tokens | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 output response text token = 6 tokens 1 output reasoning text token = 6 tokens 1 output image token = 120 tokens |
| [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt) Latest supported version: `gemini-3.5-flash` | 675 | Tokens | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 input audio token = 1 token 1 input text cache read token = 0.1 tokens 1 input image cache read token = 0.1 tokens 1 input video cache read token = 0.1 tokens 1 input audio cache read token = 0.1 tokens 1 output text token = 6 tokens |
| [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt) Latest supported version: `gemini-3.1-flash-lite` | 4030 | Tokens | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 input audio token = 2 tokens 1 input text cache read token = 0.1 tokens 1 input image cache read token = 0.1 tokens 1 input video cache read token = 0.1 tokens 1 input audio cache read token = 0.2 tokens 1 output response text token = 6 tokens 1 output reasoning text token = 6 tokens |
| [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) Latest supported version: `gemini-3.1-pro-preview` ([preview](https://cloud.google.com/products#product-launch-stages)) | 500 | Tokens | 1 | **Less than or equal to 200,000 input tokens:** 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 input audio token = 1 token 1 input cache token = 0.1 tokens 1 output response text token = 6 tokens 1 output reasoning text token = 6 tokens <br /> **Greater than 200,000 input tokens:** 1 input text token = 2 tokens 1 input image token = 2 tokens 1 input video token = 2 tokens 1 input audio token = 2 tokens 1 input cache token = 0.2 tokens 1 output response text token = 9 tokens 1 output reasoning text token = 9 tokens |
| [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) Latest supported version: `gemini-3-flash-preview` ([preview](https://cloud.google.com/products#product-launch-stages)) | 2015 | Tokens | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 input audio token = 2 tokens 1 input text, image, video cache read token = 0.1 tokens 1 input audio cache read token = 0.2 tokens 1 output response text token = 6 tokens 1 output reasoning text token = 6 tokens |
| [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt) Latest supported version: `gemini-2.5-pro` | 650 | Tokens | 1 | **Less than or equal to 200,000 input tokens:** 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 input audio token = 1 token 1 output response text token = 8 tokens 1 output reasoning text token = 8 tokens <br /> **Greater than 200,000 input tokens:** 1 input text token = 2 tokens 1 input image token = 2 tokens 1 input video token = 2 tokens 1 input audio token = 2 tokens 1 output response text token = 12 tokens 1 output reasoning text token = 12 tokens |
| [Gemini 2.5 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) Latest supported version: `gemini-2.5-flash-image` | 2,690 | Tokens | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 output text token = 9 tokens 1 output image token = 100 tokens |
| [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) Latest supported version: `gemini-2.5-flash` | 2690 | Tokens | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 input audio token = 4 tokens 1 output response text token = 9 tokens 1 output reasoning text token = 9 tokens |
| [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) Latest supported version ([GA](https://cloud.google.com/products#product-launch-stages)): `gemini-2.5-flash-lite` Latest supported version ([preview](https://cloud.google.com/products#product-launch-stages)): `gemini-2.5-flash-lite-preview-09-2025` | 8,070 | Tokens | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 input video token = 1 token 1 input audio token = 3 tokens 1 output response text token = 4 tokens 1 output reasoning text token = 4 tokens |
| [Gemini 2.5 Flash with Gemini Live API native audio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-live-api.md.txt) Latest supported version: `gemini-live-2.5-flash-native-audio` | 1,620 | Tokens | 1 | 1 input text token = 1 token 1 input audio token = 6 tokens 1 input video token = 6 tokens 1 input image token = 6 tokens 1 input session memory token = 1 token 1 output text token = 4 tokens 1 output audio token = 24 tokens |
| [Virtual Try-On](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/vto/virtual-try-on-001.md.txt) Latest supported version: `virtual-try-on-001` | 0.02 | Images | 1 | 1 images per second = 0.02 tokens |
| [Veo 3.1 Lite Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-lite-generate-001-preview) Latest supported version: `veo-3.1-lite-generate-001` | 0.0350 | Video seconds (720p) | 1 | 1 (720p) output video second = 1 output video second |
| [Veo 3.1 Lite Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-lite-generate-001-preview) Latest supported version: `veo-3.1-lite-generate-001` | 0.0350 | Video+audio seconds (720p) | 1 | 1 (720p) output video+audio second = 1.75 output video seconds |
| [Veo 3.1 Lite Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-lite-generate-001-preview) Latest supported version: `veo-3.1-lite-generate-001` | 0.0350 | Video seconds (1080p) | 1 | 1 (1080p) output video second = 1.75 (720p) output video second |
| [Veo 3.1 Lite Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-lite-generate-001-preview) Latest supported version: `veo-3.1-lite-generate-001` | 0.0350 | Video+audio seconds (1080p) | 1 | 1 (1080p) output video+audio second = 2.33 (720p) output video seconds |
| [Veo 3.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001) Latest supported version: `veo-3.1-generate-001` | 0.0040 | Video seconds | 1 | 1 output video second = 1 output video second |
| [Veo 3.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001) Latest supported version: `veo-3.1-generate-001` | 0.0040 | Video+audio seconds | 1 | 1 output video+audio second = 2 output video seconds |
| [Veo 3.1 Fast](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001) Latest supported version: `veo-3.1-fast-generate-001` | 0.01 | Video seconds (720p) | 1 | 1 (720p) output video sec = 1 output video second |
| [Veo 3.1 Fast](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001) Latest supported version: `veo-3.1-fast-generate-001` | 0.01 | Video + Audio seconds (720p) | 1 | 1 (720p) output video + audio second = 1.30 output video seconds |
| [Veo 3.1 Fast](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001) Latest supported version: `veo-3.1-fast-generate-001` | 0.01 | Video seconds (1080p) | 1 | 1 (1080p) output video second = 1.30 (720p) output video seconds |
| [Veo 3.1 Fast](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001) Latest supported version: `veo-3.1-fast-generate-001` | 0.01 | Video + Audio seconds (1080p) | 1 | 1 (1080p) output video + audio second = 1.60 (720p) output video seconds |
| [Veo 3.1 Fast](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001) Latest supported version: `veo-3.1-fast-generate-001` | 0.01 | Video seconds (4k) | 1 | 1 (4k) output video second = 3.40 (720p) output video seconds |
| [Veo 3.1 Fast](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001) Latest supported version: `veo-3.1-fast-generate-001` | 0.01 | Video + Audio seconds (4k) | 1 | 1 (4k) output video + audio second = 4 (720p) output video seconds |

如要瞭解模型的功能以及輸入或輸出限制，請參閱該模型的文件。

> [!NOTE]
> **注意：** 自 2027 年 1 月 12 日起，[Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) 及後續模型支援具備 TTL 設定的快取控制功能。對於這些模型，快取寫入預設以每個 token 1.25 tokens 的速率消耗，保留時間越長，消耗率越高。

**Request access:** The model `gemini-live-2.5-flash` is in private GA. For information about access to this release, see the [access request page](https://docs.google.com/forms/d/e/1FAIpQLScxBeD4UJ8GbUfX4SXjj5a1XJ1K7Urwvb0iSGdGccNcFRBrpQ/viewform).

隨著新模型推出，您可以升級至新模型。如要瞭解模型供應情況與停用日期，請參閱 [Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions#stable-versions-available)。

如要進一步瞭解支援的位置，請參閱[可用的位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#available-regions)。

## 合作夥伴模型

下表列出支援 Provisioned Throughput 的[合作夥伴模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models.md.txt)的輸送量、購買增量與消耗率。[Claude 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt#partner-models)以每秒 tokens 計量，定義為每秒所有請求的輸入與輸出 tokens 總和。

| **Model** | **Throughput per GSU (tokens/sec)** | **Minimum GSU purchase** | **GSU purchase increment** | **Burndown rates** |
|---|---|---|---|---|
| Anthropic's Anthropic's Claude Haiku 5.5 on Google Cloud | 10,417 | 1 | 1 | **100,000 input tokens or fewer:** 1 input token = 1 token 1 output token = 5 tokens 1 cache write 5m token = 1.25 tokens 1 cache write 1h token = 2 tokens 1 cache hit token = 0.1 token **More than 100,000 input tokens:** 1 input token = 5 tokens 1 output token = 25 tokens 1 cache write 5m token = 6.25 tokens 1 cache write 1h token = 10 tokens 1 cache hit token = 0.5 token |
| Anthropic's Anthropic's Claude Sonnet 5.5 on Google Cloud | 525 | 1 | 1 | 1 input token = 1 token 1 output token = 5 tokens 1 cache write 5m token = 1.25 tokens 1 cache write 1h token = 2 tokens 1 cache hit token = 0.05 token |
| Anthropic's Anthropic's Claude Opus 5.5 on Google Cloud | 261 | 1 | 1 | 1 input token = 1 token 1 output token = 5 tokens 1 cache write 5m token = 1.25 tokens 1 cache write 1h token = 2 tokens 1 cache hit token = 0.05 token |
| Anthropic's Claude Fable 5.2 on Google Cloud [Fast mode](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fast-mode.md.txt) (`"speed": "fast"`) isn't covered by Provisioned Throughput and is always billed as [pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt). | 131 | 1 | 1 | 1 input token = 1 token 1 output token = 5 tokens 1 cache write 5m token = 1.25 tokens 1 cache write 1h token = 2 tokens 1 cache hit token = 0.025 token |
| Anthropic's Anthropic's Claude Fable 5.1 on Google Cloud | 105 | 1 | 1 | 1 input token = 1 token 1 output token = 5 tokens 1 cache write 5m token = 1.25 tokens 1 cache write 1h token = 2 tokens 1 cache hit token = 0.025 token |
| Anthropic's Anthropic's Claude Opus 5 on Google Cloud | 210 | 1 | 1 | 1 input token = 1 token 1 output token = 5 tokens 1 cache write 5m token = 1.25 tokens 1 cache write 1h token = 2 tokens 1 cache hit token = 0.1 token |
| Anthropic's Anthropic's Claude Sonnet 5 on Google Cloud | 350 | 25 | 1 | 1 input token = 1 token 1 output token = 5 tokens 1 cache write 5m token = 1.25 tokens 1 cache write 1h token = 2 tokens 1 cache hit token = 0.1 token |
| Anthropic's Anthropic's Claude Fable 5 on Google Cloud | 105 | 1 | 1 | 1 input token = 1 token 1 output token = 5 tokens 1 cache write 5m token = 1.25 tokens 1 cache write 1h token = 2 tokens 1 cache hit token = 0.1 token |
| Anthropic's Anthropic's Claude Opus 4.8 on Google Cloud | 210 | 35 | 1 | 1 input token = 1 token 1 output token = 5 tokens 1 cache write 5m token = 1.25 tokens 1 cache write 1h token = 2 tokens 1 cache hit token = 0.1 token |
| Anthropic's Anthropic's Claude Opus 4.7 on Google Cloud | 210 | 35 | 1 | 1 input token = 1 token 1 output token = 5 tokens 1 cache write 5m token = 1.25 tokens 1 cache write 1h token = 2 tokens 1 cache hit token = 0.1 token |
| Anthropic's Anthropic's Claude Sonnet 4.6 on Google Cloud | 350 | 25 | 1 | 1 input token = 1 token 1 output token = 5 tokens 1 cache write 5m token = 1.25 tokens 1 cache write 1h token = 2 tokens 1 cache hit token = 0.1 token |
| Anthropic's Anthropic's Claude Opus 4.6 on Google Cloud | 210 | 35 | 1 | 1 input token = 1 token 1 output token = 5 tokens 1 cache write 5m token = 1.25 tokens 1 cache write 1h token = 2 tokens 1 cache hit token = 0.1 token |
| Anthropic's Claude Opus 4.5 on Google Cloud (deprecated) | 210 | 35 | 1 | 1 input token = 1 token 1 output token = 5 tokens 1 cache write 5m token = 1.25 tokens 1 cache write 1h token = 2 tokens 1 cache hit token = 0.1 token |
| Anthropic's Claude Sonnet 4.5 on Google Cloud (deprecated) | 350 | 25 | 1 | **Less than 200,000 input tokens:** 1 input token = 1 token 1 output token = 5 tokens 1 cache write 5m token = 1.25 tokens 1 cache write 1h token = 2 tokens 1 cache hit token = 0.1 token **Greater than or equal to 200,000 input tokens:** 1 input token = 2 token 1 output token = 7.5 tokens 1 cache write 5m token = 2.5 tokens 1 cache write 1h token = 4 tokens 1 cache hit token = 0.2 token |
| Anthropic's Anthropic's Claude Haiku 4.5 on Google Cloud | 1,050 | 8 | 1 | **Less than 200,000 input tokens:** 1 input token = 1 token 1 output token = 5 tokens 1 cache write 5m token = 1.25 tokens 1 cache write 1h token = 2 tokens 1 cache hit token = 0.1 token |
| Anthropic's Claude 3.7 Sonnet on Google Cloud (deprecated) | 350 | 25 | 1 | 1 input token = 1 token 1 output token = 5 tokens 1 cache write 5m token = 1.25 tokens 1 cache hit token = 0.1 token |
| Anthropic's Claude 3.5 Sonnet v2 on Google Cloud (deprecated) | 350 | 25 | 1 | 1 input token = 1 token 1 output token = 5 tokens 1 cache write 5m token = 1.25 tokens 1 cache hit token = 0.1 token |
| Anthropic's Claude 3.5 Haiku on Google Cloud (deprecated) | 2,000 | 10 | 1 | 1 input token = 1 token 1 output token = 5 tokens 1 cache write 5m token = 1.25 tokens 1 cache write 1h token = 2 tokens 1 cache hit token = 0.1 token |
| Anthropic's Claude 3 Opus on Google Cloud | 70 | 35 | 1 | 1 input token = 1 token 1 output token = 5 tokens 1 cache write 5m token = 1.25 tokens 1 cache hit token = 0.1 token |
| Anthropic's Claude 3 Haiku on Google Cloud (deprecated) | 4,200 | 5 | 1 | 1 input token = 1 token 1 output token = 5 tokens 1 cache write 5m token = 1.25 tokens 1 cache write 1h token = 2 tokens 1 cache hit token = 0.1 token |
| Anthropic's Claude 3.5 Sonnet on Google Cloud (deprecated) | 350 | 25 | 1 | 1 input token = 1 token 1 output token = 5 tokens 1 cache write 5m token = 1.25 tokens 1 cache hit token = 0.1 token |

如要瞭解支援的位置，請參閱 [Anthropic Claude 區域供應情況](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#genai-partner-models)。如要為 Anthropic 模型訂購 Provisioned Throughput，請聯絡您的 [Google Cloud 客戶代表](https://cloud.google.com/contact)。

## 開放模型

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

下表列出支援 Provisioned Throughput 的[開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/use-open-models.md.txt)的輸送量、購買增量與消耗率。

| **Model** | **Throughput per GSU (tokens/sec)** | **Minimum GSU purchase** | **GSU purchase increment** | **Burndown rates** |
|---|---|---|---|---|
| [Gemma 4 26B A4B IT](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/google/gemma-4-26b-a4b-it.md.txt) Latest supported version: `gemma-4-26b-a4b-it-maas` Provisioned Throughput support for this model is billed under the same SKUs as Google models, but is subject to open model [capabilities](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt#capabilities). | 6,725 | 1 | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 output text token = 4 tokens |
| [Llama 4 Maverick 17B-128E](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/llama/llama4-maverick.md.txt) Latest supported version: `llama-4-maverick-17b-128e-instruct-maas` | 2,800 | 1 | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 output text token = 4 tokens |
| [Llama 4 Scout 17B-16E](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/llama/llama4-scout.md.txt) Latest supported version: `llama-4-scout-17b-16e-instruct-maas` | 4,035 | 1 | 1 | 1 input text token = 1 token 1 input image token = 1 token 1 output text token = 3 tokens |
| [OpenAI gpt-oss 120B](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/openai/gpt-oss-120b.md.txt) Latest supported version: `gpt-oss-120b-maas` | 11,205 | 1 | 1 | 1 input text token = 1 token 1 output text token = 4 tokens |

## Google 與開放模型可用的功能

下表列出 Provisioned Throughput 為 Google 模型與開放模型提供的功能：

| Capability | Google models | Open models (preview) |
|---|---|---|
| 透過 Google Cloud 主控台下訂 | 是 | 是 |
| 支援全域端點 | 請參閱[全域端點模型支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt#global-endpoint)。 | 請參閱[全域端點模型支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt#global-endpoint)。 |
| 支援[監督式微調模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt#supervised-fine-tuned-model-support) | 是 | 否 |
| 支援 [API 金鑰使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput.md.txt#api-key) | 是 | 否 |
| 與[隱含上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/measure-provisioned-throughput.md.txt#context_caching)整合 | 是 | 不適用 |
| 與顯式上下文快取整合 | 是 | 不適用 |
| ML 處理 | 可在特定區域使用。詳情請參閱 [Single Zone Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/szpt.md.txt)。 | 不適用 |
| 可用的訂單期限 | 1 week, 1 month, 3 month, and 1 year | 1 week, 1 month, 3 month, and 1 year |
| 從主控台[變更訂單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput.md.txt#change-order) | 是 | 否 |
| [訂單狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput.md.txt#check-order-status) | Pending review, Approved, Declined, Active, Cancelled, Terminated, Expired | Pending review, Approved, Declined, Active, Expired |
| 超額部分預設[溢出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput.md.txt#default)至隨用隨付 | 是 | 是 |
| [API 標頭控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput.md.txt#use-rest-api)：使用 "dedicated" 僅使用 Provisioned Throughput，或使用 "shared" 僅使用隨用隨付 | 是 | 是 |
| [監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput.md.txt#monitor_provisioned_throughput)：[指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput.md.txt#metrics)、[資訊主頁](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput.md.txt#dashboards)與[警示](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput.md.txt#alerts) | 是 | 是 |

## 全域端點模型支援

Provisioned Throughput 為 Google 模型與開放模型支援[全域端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#global-endpoint)。

超過 Provisioned Throughput 配額的流量預設會使用全域端點。

如要將 Provisioned Throughput 指派給模型的全域端點，請在[下訂 Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput.md.txt#place-an-order)時，將區域選取為 `global`。

### 支援全域端點的 Google 模型

下表列出 Provisioned Throughput 支援全域端點的 Google 模型：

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

### 支援全域端點的開放模型

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

下表列出 Provisioned Throughput 支援全域端點的開放模型：

| **Model** | **Latest supported model version** |
|---|---|
| OpenAI gpt-oss 120B | `gpt-oss-120b-maas` |

## 監督式微調模型支援

您為 Google 基礎模型購買的 Provisioned Throughput，也涵蓋該模型的監督式微調版本，兩者共用基礎模型的配額。這適用於[支援監督式微調的 Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use#expandable-1)：

- Provisioned Throughput 可同時套用於基礎模型與這些基礎模型的監督式微調版本。
- 監督式微調模型端點與其對應的基礎模型計入同一個 Provisioned Throughput 配額。舉例來說，為特定專案的 `gemini-3.1-flash-lite` 購買的 Provisioned Throughput，會優先處理在該專案內建立的 `gemini-3.1-flash-lite` 監督式微調版本所提出的請求。[使用適當的標頭](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput#use-rest-api)來控制流量行為。

微調模型推論的消耗率可能高於基礎模型推論。如果該模型有[微調推論加價](https://cloud.google.com/model-garden/pricing#model-tuning)，消耗率會包含與加價成正比的溢價。舉例來說，如果微調推論的費用比基礎模型推論高 50%，那麼微調推論的消耗率也會高 50%：1 個輸入文字 token 在基礎模型消耗 1 token，在微調模型則消耗 1.5 tokens。

## 後續步驟

- [計算 Provisioned Throughput 需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/measure-provisioned-throughput.md.txt)。
