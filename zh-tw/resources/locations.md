---
title: "位置"
original_title: "Locations"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations"
lastmod: "2026-12-04T00:47:20+00:00"
---

本頁列出 Gemini Enterprise Agent Platform 上 Google 與合作夥伴模型及生成式 AI 功能所支援的位置。

<br />

如需 Google 代理程式與代理程式基礎架構功能的支援位置，請參閱[代理程式支援的位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)。

Agent Platform 上的 Google 與合作夥伴模型及生成式 AI 功能，透過特定的[區域端點](https://cloud.google.com/about/locations)與全域端點提供。全域端點涵蓋全球各地，可用性與可靠性比單一區域更高。

> [!IMPORTANT]
> **重要：** 端點不保證資料落地或區域內 ML 處理。如需資料落地的相關資訊，請參閱[資料落地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt)。

## 指定端點

對於標準區域端點（例如 `us-central`）與全域端點：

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
> **注意：** 使用全域端點時，請使用 `https://aiplatform.googleapis.com/v1/projects/${GOOGLE_CLOUD_PROJECT}/locations/global/publishers/google/models/${MODEL_ID}:generateContent`，而不是在前面加上 `https://${GOOGLE_CLOUD_LOCATION}-aiplatform.googleapis.com` 的服務端點。

### 多區域端點

多區域端點讓您能確保本服務對客戶資料的機器學習處理保留在特定轄區邊界內，例如美國或歐盟。

下表列出多區域端點的主機名稱：

| 多區域 | 位置 | 主機名稱 |
|---|---|---|
| 美國 | `us` | `https://aiplatform.us.rep.googleapis.com` |
| 歐盟 | `eu` | `https://aiplatform.eu.rep.googleapis.com` |

### Python

> [!NOTE]
> **注意：** Agent Development Kit (ADK) 代理程式會自動使用以 `vertexai.init()` 初始化環境或建立 `vertexai.Client()` 時所指定的位置。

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

#### 多區域端點的私人連線

多區域端點不支援 Private Google Access。如果您嘗試使用 Private Google Access 連線至多區域端點，可能會遇到連線問題、SSL/TLS 交握錯誤或憑證不符警告。

如需建立與多區域端點的私人連線，請使用
[Private Service Connect](https://docs.cloud.google.com/vpc/docs/private-service-connect.md.txt)，這是 Google Cloud 的網路功能，讓您能從 Virtual Private Cloud (VPC) 網路內以私人方式存取 Google 代管服務。視您機構的合規、安全性與流量管理需求而定，您可以在直接端點連線或負載平衡器架構之間選擇：

- **Private Service Connect endpoints**：透過將 VPC 網路中的內部 IP 位址對應至目標多區域端點，提供直接連線。如需設定說明，請參閱 [Access regional and multi-regional Google APIs through
  endpoints](https://docs.cloud.google.com/vpc/docs/access-regional-google-apis-endpoints)。
- **Private Service Connect backends**：使用附帶 Private Service Connect 網路端點群組 (NEG) 的負載平衡器，以進行進階流量管理、自訂 TLS 憑證或政策強制執行。如需設定說明，請參閱 [About
  Private Service Connect
  backends](https://docs.cloud.google.com/vpc/docs/private-service-connect-backends#multiregional-google-apis) 與 [Create a Private Service Connect
  backend](https://docs.cloud.google.com/vpc/docs/access-apis-managed-services-private-service-connect-backends#neg-multiregional-api)。

如需支援位置與主機名稱的完整清單，請參閱 [Regional and
multi-regional service endpoints](https://docs.cloud.google.com/vpc/docs/regional-service-endpoints)。

## 全域端點

為您的請求選擇全域端點可以改善整體可用性，並減少資源耗盡 (429) 錯誤。如果您有 ML 處理需求，請勿使用全域端點，因為在發出請求時，您無法控制或得知 ML 處理請求會傳送到哪個區域。

### 支援的模型

如需查看哪些模型支援全域端點，請查看下表中的 **Global** 分頁：

- [Google 模型端點位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#google-models)
- [Google Cloud 合作夥伴模型端點位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#genai-partner-models)
- [Google Cloud 開放模型端點位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#genai-open-models)

### 限制

使用全域端點時，下列功能無法使用：

- 微調
- Anthropic 與 OpenMaaS 模型的批次預測
- Retrieval-augmented generation (RAG) 語料庫（支援 RAG 請求）

全域端點搭配 Provisioned Throughput 的使用方式，僅適用於下列模型：

#### 點按查看使用 Provisioned Throughput 時全域端點支援的模型

| 模型 | 最新支援的模型版本 |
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

## Google 模型端點位置

Agent Platform 中的 Google 模型可在下列端點使用：

<br />

### 全球

|   | 全球 (global) |
|---|---|
| Gemini 模型 ||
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
| Embeddings 模型 ||
| [Gemini Embedding 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/embedding-2.md.txt) <br /> `(gemini-embedding-2)` |   |
| [Gemini Embedding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) <br /> `(gemini-embedding-001)` |   |
| 文字 Embeddings |   |
| 多模態 Embeddings |   |
| Veo on Gemini Enterprise Agent Platform 模型 ||
| [Veo 3.1 Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001) <br /> `(veo-3.1-generate-001)` |   |
| [Veo 3.1 Fast Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001) <br /> `(veo-3.1-fast-generate-001)` |   |
| [Veo 3.1 Lite Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-lite-generate-001-preview) preview <br /> `(veo-3.1-lite-generate-001)` |   |
| 語音轉文字與文字轉語音模型 ||
| [Chirp 3: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3.md.txt) <br /> `(chirp_3)` |   |
| [Chirp 3: HD Voices](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd.md.txt) |   |
| [Chirp 3: Instant Custom Voice](https://docs.cloud.google.com/text-to-speech/docs/chirp3-instant-custom-voice.md.txt) |   |
| [Chirp 2: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-2.md.txt) <br /> `(chirp_2)` |   |
| Gemini 2.5 Pro TTS <br /> `(gemini-2.5-pro-tts)` |   |
| Gemini 2.5 Flash TTS <br /> `(gemini-2.5-flash-tts)` |   |
| Gemini 2.5 Flash Lite Preview TTS preview <br /> `(gemini-2.5-flash-lite-preview-tts)` |   |

### 多區域

|   | 美國多區域 (us) | 歐盟多區域 (eu) |
|---|---|---|
| Gemini 模型 |||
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
| Embeddings 模型 |||
| [Gemini Embedding 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/embedding-2.md.txt) <br /> `(gemini-embedding-2)` |   |   |
| [Gemini Embedding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) <br /> `(gemini-embedding-001)` |   |   |
| 文字 Embeddings |   |   |
| 多模態 Embeddings |   |   |
| Veo on Gemini Enterprise Agent Platform 模型 |||
| [Veo 3.1 Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001) <br /> `(veo-3.1-generate-001)` |   |   |
| [Veo 3.1 Fast Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001) <br /> `(veo-3.1-fast-generate-001)` |   |   |
| [Veo 3.1 Lite Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-lite-generate-001-preview) preview <br /> `(veo-3.1-lite-generate-001)` |   |   |
| 語音轉文字與文字轉語音模型 |||
| [Chirp 3: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3.md.txt) <br /> `(chirp_3)` |   |   |
| [Chirp 3: HD Voices](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd.md.txt) |   |   |
| [Chirp 3: Instant Custom Voice](https://docs.cloud.google.com/text-to-speech/docs/chirp3-instant-custom-voice.md.txt) |   |   |
| [Chirp 2: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-2.md.txt) <br /> `(chirp_2)` |   |   |
| Gemini 2.5 Pro TTS <br /> `(gemini-2.5-pro-tts)` |   |   |
| Gemini 2.5 Flash TTS <br /> `(gemini-2.5-flash-tts)` |   |   |
| Gemini 2.5 Flash Lite Preview TTS preview <br /> `(gemini-2.5-flash-lite-preview-tts)` |   |   |

### 美國

|   | 奧勒岡州 (us-west1) | 拉斯維加斯 (us-west4) | 愛荷華州 (us-central1) | 南卡羅來納州 (us-east1) | 北維吉尼亞州 (us-east4) | 哥倫布 (us-east5) | 達拉斯 (us-south1) |
|---|---|---|---|---|---|---|---|
| Gemini 模型 ||||||||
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
| Embeddings 模型 ||||||||
| [Gemini Embedding 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/embedding-2.md.txt) <br /> `(gemini-embedding-2)` |   |   |   |   |   |   |   |
| [Gemini Embedding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) <br /> `(gemini-embedding-001)` |   |   |   |   |   |   |   |
| 文字 Embeddings |   |   |   |   |   |   |   |
| 多模態 Embeddings |   |   |   |   |   |   |   |
| Veo on Gemini Enterprise Agent Platform 模型 ||||||||
| [Veo 3.1 Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001) <br /> `(veo-3.1-generate-001)` |   |   |   |   |   |   |   |
| [Veo 3.1 Fast Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001) <br /> `(veo-3.1-fast-generate-001)` |   |   |   |   |   |   |   |
| [Veo 3.1 Lite Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-lite-generate-001-preview) preview <br /> `(veo-3.1-lite-generate-001)` |   |   |   |   |   |   |   |
| 語音轉文字與文字轉語音模型 ||||||||
| [Chirp 3: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3.md.txt) <br /> `(chirp_3)` |   |   |   |   |   |   |   |
| [Chirp 3: HD Voices](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd.md.txt) |   |   |   |   |   |   |   |
| [Chirp 3: Instant Custom Voice](https://docs.cloud.google.com/text-to-speech/docs/chirp3-instant-custom-voice.md.txt) |   |   |   |   |   |   |   |
| [Chirp 2: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-2.md.txt) <br /> `(chirp_2)` |   |   |   |   |   |   |   |
| Gemini 2.5 Pro TTS <br /> `(gemini-2.5-pro-tts)` |   |   |   |   |   |   |   |
| Gemini 2.5 Flash TTS <br /> `(gemini-2.5-flash-tts)` |   |   |   |   |   |   |   |
| Gemini 2.5 Flash Lite Preview TTS preview <br /> `(gemini-2.5-flash-lite-preview-tts)` |   |   |   |   |   |   |   |

### 美洲

|   | 蒙特婁 (northamerica-northeast1) | 聖保羅 (southamerica-east1) |
|---|---|---|
| Gemini 模型 |||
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
| Embeddings 模型 |||
| [Gemini Embedding 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/embedding-2.md.txt) <br /> `(gemini-embedding-2)` |   |   |
| [Gemini Embedding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) <br /> `(gemini-embedding-001)` |   |   |
| 文字 Embeddings |   |   |
| 多模態 Embeddings |   |   |
| Veo on Gemini Enterprise Agent Platform 模型 |||
| [Veo 3.1 Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001) <br /> `(veo-3.1-generate-001)` |   |   |
| [Veo 3.1 Fast Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001) <br /> `(veo-3.1-fast-generate-001)` |   |   |
| [Veo 3.1 Lite Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-lite-generate-001-preview) preview <br /> `(veo-3.1-lite-generate-001)` |   |   |
| 語音轉文字與文字轉語音模型 |||
| [Chirp 3: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3.md.txt) <br /> `(chirp_3)` |   |   |
| [Chirp 3: HD Voices](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd.md.txt) |   |   |
| [Chirp 3: Instant Custom Voice](https://docs.cloud.google.com/text-to-speech/docs/chirp3-instant-custom-voice.md.txt) |   |   |
| [Chirp 2: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-2.md.txt) <br /> `(chirp_2)` |   |   |
| Gemini 2.5 Pro TTS <br /> `(gemini-2.5-pro-tts)` |   |   |
| Gemini 2.5 Flash TTS <br /> `(gemini-2.5-flash-tts)` |   |   |
| Gemini 2.5 Flash Lite Preview TTS preview <br /> `(gemini-2.5-flash-lite-preview-tts)` |   |   |

### 歐洲

|   | 倫敦 (europe-west2) | 比利時 (europe-west1) | 荷蘭 (europe-west4) | 蘇黎世 (europe-west6) | 法蘭克福 (europe-west3) | 芬蘭 (europe-north1) | 華沙 (europe-central2) | 米蘭 (europe-west8) | 馬德里 (europe-southwest1) | 巴黎 (europe-west9) |
|---|---|---|---|---|---|---|---|---|---|---|
| Gemini 模型 |||||||||||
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
| Embeddings 模型 |||||||||||
| [Gemini Embedding 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/embedding-2.md.txt) <br /> `(gemini-embedding-2)` |   |   |   |   |   |   |   |   |   |   |
| [Gemini Embedding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) <br /> `(gemini-embedding-001)` |   |   |   |   |   |   |   |   |   |   |
| 文字 Embeddings |   |   |   |   |   |   |   |   |   |   |
| 多模態 Embeddings |   |   |   |   |   |   |   |   |   |   |
| Veo on Gemini Enterprise Agent Platform 模型 |||||||||||
| [Veo 3.1 Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001) <br /> `(veo-3.1-generate-001)` |   |   |   |   |   |   |   |   |   |   |
| [Veo 3.1 Fast Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001) <br /> `(veo-3.1-fast-generate-001)` |   |   |   |   |   |   |   |   |   |   |
| [Veo 3.1 Lite Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-lite-generate-001-preview) preview <br /> `(veo-3.1-lite-generate-001)` |   |   |   |   |   |   |   |   |   |   |
| 語音轉文字與文字轉語音模型 |||||||||||
| [Chirp 3: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3.md.txt) <br /> `(chirp_3)` |   |   |   |   |   |   |   |   |   |   |
| [Chirp 3: HD Voices](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd.md.txt) |   |   |   |   |   |   |   |   |   |   |
| [Chirp 3: Instant Custom Voice](https://docs.cloud.google.com/text-to-speech/docs/chirp3-instant-custom-voice.md.txt) |   |   |   |   |   |   |   |   |   |   |
| [Chirp 2: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-2.md.txt) <br /> `(chirp_2)` |   |   |   |   |   |   |   |   |   |   |
| Gemini 2.5 Pro TTS <br /> `(gemini-2.5-pro-tts)` |   |   |   |   |   |   |   |   |   |   |
| Gemini 2.5 Flash TTS <br /> `(gemini-2.5-flash-tts)` |   |   |   |   |   |   |   |   |   |   |
| Gemini 2.5 Flash Lite Preview TTS preview <br /> `(gemini-2.5-flash-lite-preview-tts)` |   |   |   |   |   |   |   |   |   |   |

### 亞太地區

|   | 孟買 (asia-south1) | 新加坡 (asia-southeast1) | 香港 (asia-east2) | 台灣 (asia-east1) | 東京 (asia-northeast1) | 雪梨 (australia-southeast1) | 首爾 (asia-northeast3) |
|---|---|---|---|---|---|---|---|
| Gemini 模型 ||||||||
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
| Embeddings 模型 ||||||||
| [Gemini Embedding 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/embedding-2.md.txt) <br /> `(gemini-embedding-2)` |   |   |   |   |   |   |   |
| [Gemini Embedding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) <br /> `(gemini-embedding-001)` |   |   |   |   |   |   |   |
| 文字 Embeddings |   |   |   |   |   |   |   |
| 多模態 Embeddings |   |   |   |   |   |   |   |
| Veo on Gemini Enterprise Agent Platform 模型 ||||||||
| [Veo 3.1 Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001) <br /> `(veo-3.1-generate-001)` |   |   |   |   |   |   |   |
| [Veo 3.1 Fast Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001) <br /> `(veo-3.1-fast-generate-001)` |   |   |   |   |   |   |   |
| [Veo 3.1 Lite Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-lite-generate-001-preview) preview <br /> `(veo-3.1-lite-generate-001)` |   |   |   |   |   |   |   |
| 語音轉文字與文字轉語音模型 ||||||||
| [Chirp 3: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3.md.txt) <br /> `(chirp_3)` |   |   |   |   |   |   |   |
| [Chirp 3: HD Voices](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd.md.txt) |   |   |   |   |   |   |   |
| [Chirp 3: Instant Custom Voice](https://docs.cloud.google.com/text-to-speech/docs/chirp3-instant-custom-voice.md.txt) |   |   |   |   |   |   |   |
| [Chirp 2: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-2.md.txt) <br /> `(chirp_2)` |   |   |   |   |   |   |   |
| Gemini 2.5 Pro TTS <br /> `(gemini-2.5-pro-tts)` |   |   |   |   |   |   |   |
| Gemini 2.5 Flash TTS <br /> `(gemini-2.5-flash-tts)` |   |   |   |   |   |   |   |
| Gemini 2.5 Flash Lite Preview TTS preview <br /> `(gemini-2.5-flash-lite-preview-tts)` |   |   |   |   |   |   |   |

### 中東

|   | 特拉維夫 (me-west1) | 杜哈 (me-central1) | 達曼 (me-central2) |
|---|---|---|---|
| Gemini 模型 ||||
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
| Embeddings 模型 ||||
| [Gemini Embedding 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/embedding-2.md.txt) <br /> `(gemini-embedding-2)` |   |   |   |
| [Gemini Embedding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) <br /> `(gemini-embedding-001)` |   |   |   |
| 文字 Embeddings |   |   |   |
| 多模態 Embeddings |   |   |   |
| Veo on Gemini Enterprise Agent Platform 模型 ||||
| [Veo 3.1 Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001) <br /> `(veo-3.1-generate-001)` |   |   |   |
| [Veo 3.1 Fast Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001) <br /> `(veo-3.1-fast-generate-001)` |   |   |   |
| [Veo 3.1 Lite Generate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-lite-generate-001-preview) preview <br /> `(veo-3.1-lite-generate-001)` |   |   |   |
| 語音轉文字與文字轉語音模型 ||||
| [Chirp 3: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3.md.txt) <br /> `(chirp_3)` |   |   |   |
| [Chirp 3: HD Voices](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd.md.txt) |   |   |   |
| [Chirp 3: Instant Custom Voice](https://docs.cloud.google.com/text-to-speech/docs/chirp3-instant-custom-voice.md.txt) |   |   |   |
| [Chirp 2: Transcription](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-2.md.txt) <br /> `(chirp_2)` |   |   |   |
| Gemini 2.5 Pro TTS <br /> `(gemini-2.5-pro-tts)` |   |   |   |
| Gemini 2.5 Flash TTS <br /> `(gemini-2.5-flash-tts)` |   |   |   |
| Gemini 2.5 Flash Lite Preview TTS preview <br /> `(gemini-2.5-flash-lite-preview-tts)` |   |   |   |

## Google Cloud 合作夥伴模型端點位置

Google 會從您指定的區域提供請求服務。對於某些模型，Google 也提供全域端點，以改善整體可用性並降低錯誤率。全域端點可以有與區域端點不同的一組配額，且不支援資料落地需求。如需詳細資訊，請參閱 [Agent Platform partner models for
MaaS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models)。

Agent Platform 的合作夥伴模型端點可在下列區域使用：

### 全球

|   | 全球 (global) |
|---|---|
| Anthropic 模型 ||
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
| Anthropic's Claude Opus 4.5 on Google Cloud（已淘汰） |   |
| Anthropic's Claude Sonnet 4.6 on Google Cloud |   |
| Anthropic's Claude Sonnet 4.5 on Google Cloud（已淘汰） |   |
| Anthropic's Claude Haiku 4.5 on Google Cloud |   |
| Anthropic's Claude 3.7 Sonnet on Google Cloud |   |
| Anthropic's Claude 3.5 Haiku on Google Cloud |   |
| Anthropic's Claude 3 Haiku on Google Cloud（已淘汰） |   |
| Mistral 模型 ||
| Mistral Medium 3 |   |
| Mistral OCR (25.05) |   |
| Mistral Small 3.1 (25.03) |   |
| Mistral Large (24.07) |   |
| Codestral 2 |   |
| Codestral (24.05) |   |
| Grok 模型 ||
| Grok 4.7 |   |
| Grok 4.6 |   |
| Grok 4.20 (Reasoning) |   |
| Grok 4.20 (Non-reasoning) |   |

### 多區域

|   | 美國多區域 (us) | 歐盟多區域 (eu) |
|---|---|---|
| Anthropic 模型 |||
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
| Anthropic's Claude Opus 4.5 on Google Cloud（已淘汰） |   |   |
| Anthropic's Claude Sonnet 4.6 on Google Cloud |   |   |
| Anthropic's Claude Sonnet 4.5 on Google Cloud（已淘汰） |   |   |
| Anthropic's Claude Haiku 4.5 on Google Cloud |   |   |
| Anthropic's Claude 3.7 Sonnet on Google Cloud |   |   |
| Anthropic's Claude 3.5 Haiku on Google Cloud |   |   |
| Anthropic's Claude 3 Haiku on Google Cloud（已淘汰） |   |   |
| Mistral 模型 |||
| Mistral Medium 3 |   |   |
| Mistral OCR (25.05) |   |   |
| Mistral Small 3.1 (25.03) |   |   |
| Mistral Large (24.07) |   |   |
| Codestral 2 |   |   |
| Codestral (24.05) |   |   |
| Grok 模型 |||
| Grok 4.7 |   |   |
| Grok 4.6 |   |   |
| Grok 4.20 (Reasoning) |   |   |
| Grok 4.20 (Non-reasoning) |   |   |

### 美國

|   | 奧勒岡州 (us-west1) | 拉斯維加斯 (us-west4) | 愛荷華州 (us-central1) | 南卡羅來納州 (us-east1) | 北維吉尼亞州 (us-east4) | 哥倫布 (us-east5) | 達拉斯 (us-south1) |
|---|---|---|---|---|---|---|---|
| Anthropic 模型 ||||||||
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
| Anthropic's Claude Opus 4.5 on Google Cloud（已淘汰） |   |   |   |   |   |   |   |
| Anthropic's Claude Sonnet 4.6 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Sonnet 4.5 on Google Cloud（已淘汰） |   |   |   |   |   |   |   |
| Anthropic's Claude Haiku 4.5 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude 3.7 Sonnet on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude 3.5 Haiku on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude 3 Haiku on Google Cloud（已淘汰） |   |   |   |   |   |   |   |
| Mistral 模型 ||||||||
| Mistral Medium 3 |   |   |   |   |   |   |   |
| Mistral OCR (25.05) |   |   |   |   |   |   |   |
| Mistral Small 3.1 (25.03) |   |   |   |   |   |   |   |
| Mistral Large (24.07) |   |   |   |   |   |   |   |
| Codestral 2 |   |   |   |   |   |   |   |
| Codestral (24.05) |   |   |   |   |   |   |   |
| Grok 模型 ||||||||
| Grok 4.7 |   |   |   |   |   |   |   |
| Grok 4.6 |   |   |   |   |   |   |   |
| Grok 4.20 (Reasoning) |   |   |   |   |   |   |   |
| Grok 4.20 (Non-reasoning) |   |   |   |   |   |   |   |

### 美洲

|   | 蒙特婁 (northamerica-northeast1) | 聖保羅 (southamerica-east1) |
|---|---|---|
| Anthropic 模型 |||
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
| Anthropic's Claude Opus 4.5 on Google Cloud（已淘汰） |   |   |
| Anthropic's Claude Sonnet 4.6 on Google Cloud |   |   |
| Anthropic's Claude Sonnet 4.5 on Google Cloud（已淘汰） |   |   |
| Anthropic's Claude Haiku 4.5 on Google Cloud |   |   |
| Anthropic's Claude 3.7 Sonnet on Google Cloud |   |   |
| Anthropic's Claude 3.5 Haiku on Google Cloud |   |   |
| Anthropic's Claude 3 Haiku on Google Cloud（已淘汰） |   |   |
| Mistral 模型 |||
| Mistral Medium 3 |   |   |
| Mistral OCR (25.05) |   |   |
| Mistral Small 3.1 (25.03) |   |   |
| Mistral Large (24.07) |   |   |
| Codestral 2 |   |   |
| Codestral (24.05) |   |   |
| Grok 模型 |||
| Grok 4.7 |   |   |
| Grok 4.6 |   |   |
| Grok 4.20 (Reasoning) |   |   |
| Grok 4.20 (Non-reasoning) |   |   |

### 歐洲

|   | 倫敦 (europe-west2) | 比利時 (europe-west1) | 荷蘭 (europe-west4) | 蘇黎世 (europe-west6) | 法蘭克福 (europe-west3) | 芬蘭 (europe-north1) | 華沙 (europe-central2) | 米蘭 (europe-west8) | 馬德里 (europe-southwest1) | 巴黎 (europe-west9) |
|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic 模型 |||||||||||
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
| Anthropic's Claude Opus 4.5 on Google Cloud（已淘汰） |   |   |   |   |   |   |   |   |   |   |
| Anthropic's Claude Sonnet 4.6 on Google Cloud |   |   |   |   |   |   |   |   |   |   |
| Anthropic's Claude Sonnet 4.5 on Google Cloud（已淘汰） |   |   |   |   |   |   |   |   |   |   |
| Anthropic's Claude Haiku 4.5 on Google Cloud |   |   |   |   |   |   |   |   |   |   |
| Anthropic's Claude 3.7 Sonnet on Google Cloud |   |   |   |   |   |   |   |   |   |   |
| Anthropic's Claude 3.5 Haiku on Google Cloud |   |   |   |   |   |   |   |   |   |   |
| Anthropic's Claude 3 Haiku on Google Cloud（已淘汰） |   |   |   |   |   |   |   |   |   |   |
| Mistral 模型 |||||||||||
| Mistral Medium 3 |   |   |   |   |   |   |   |   |   |   |
| Mistral OCR (25.05) |   |   |   |   |   |   |   |   |   |   |
| Mistral Small 3.1 (25.03) |   |   |   |   |   |   |   |   |   |   |
| Mistral Large (24.07) |   |   |   |   |   |   |   |   |   |   |
| Codestral 2 |   |   |   |   |   |   |   |   |   |   |
| Codestral (24.05) |   |   |   |   |   |   |   |   |   |   |
| Grok 模型 |||||||||||
| Grok 4.7 |   |   |   |   |   |   |   |   |   |   |
| Grok 4.6 |   |   |   |   |   |   |   |   |   |   |
| Grok 4.20 (Reasoning) |   |   |   |   |   |   |   |   |   |   |
| Grok 4.20 (Non-reasoning) |   |   |   |   |   |   |   |   |   |   |

### 亞太地區

|   | 孟買 (asia-south1) | 新加坡 (asia-southeast1) | 香港 (asia-east2) | 台灣 (asia-east1) | 東京 (asia-northeast1) | 雪梨 (australia-southeast1) | 首爾 (asia-northeast3) |
|---|---|---|---|---|---|---|---|
| Anthropic 模型 ||||||||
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
| Anthropic's Claude Opus 4.5 on Google Cloud（已淘汰） |   |   |   |   |   |   |   |
| Anthropic's Claude Sonnet 4.6 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude Sonnet 4.5 on Google Cloud（已淘汰） |   |   |   |   |   |   |   |
| Anthropic's Claude Haiku 4.5 on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude 3.7 Sonnet on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude 3.5 Haiku on Google Cloud |   |   |   |   |   |   |   |
| Anthropic's Claude 3 Haiku on Google Cloud（已淘汰） |   |   |   |   |   |   |   |
| Mistral 模型 ||||||||
| Mistral Medium 3 |   |   |   |   |   |   |   |
| Mistral OCR (25.05) |   |   |   |   |   |   |   |
| Mistral Small 3.1 (25.03) |   |   |   |   |   |   |   |
| Mistral Large (24.07) |   |   |   |   |   |   |   |
| Codestral 2 |   |   |   |   |   |   |   |
| Codestral (24.05) |   |   |   |   |   |   |   |
| Grok 模型 ||||||||
| Grok 4.7 |   |   |   |   |   |   |   |
| Grok 4.6 |   |   |   |   |   |   |   |
| Grok 4.20 (Reasoning) |   |   |   |   |   |   |   |
| Grok 4.20 (Non-reasoning) |   |   |   |   |   |   |   |

### 中東

|   | 特拉維夫 (me-west1) | 杜哈 (me-central1) | 達曼 (me-central2) |
|---|---|---|---|
| Anthropic 模型 ||||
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
| Anthropic's Claude Opus 4.5 on Google Cloud（已淘汰） |   |   |   |
| Anthropic's Claude Sonnet 4.6 on Google Cloud |   |   |   |
| Anthropic's Claude Sonnet 4.5 on Google Cloud（已淘汰） |   |   |   |
| Anthropic's Claude Haiku 4.5 on Google Cloud |   |   |   |
| Anthropic's Claude 3.7 Sonnet on Google Cloud |   |   |   |
| Anthropic's Claude 3.5 Haiku on Google Cloud |   |   |   |
| Anthropic's Claude 3 Haiku on Google Cloud（已淘汰） |   |   |   |
| Mistral 模型 ||||
| Mistral Medium 3 |   |   |   |
| Mistral OCR (25.05) |   |   |   |
| Mistral Small 3.1 (25.03) |   |   |   |
| Mistral Large (24.07) |   |   |   |
| Codestral 2 |   |   |   |
| Codestral (24.05) |   |   |   |
| Grok 模型 ||||
| Grok 4.7 |   |   |   |
| Grok 4.6 |   |   |   |
| Grok 4.20 (Reasoning) |   |   |   |
| Grok 4.20 (Non-reasoning) |   |   |   |

## Google Cloud 開放模型端點位置

Google 會從您指定的區域提供請求服務。對於某些模型，Google 也提供全域端點，以改善整體可用性並降低錯誤率。全域端點可以有與區域端點不同的一組配額，且不支援資料落地需求。如需詳細資訊，請參閱 [Agent Platform open models for
MaaS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/use-open-models)。

Agent Platform 的開放模型端點可在下列區域使用：

### 全球

|   | 全球 (global) |
|---|---|
| DeepSeek 模型 ||
| [DeepSeek-V4.1-Flash-1017](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas) preview <br /> `(deepseek-v4.1-flash-1017-maas)` |   |
| [DeepSeek-V4.1-Flash](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-maas) preview <br /> `(deepseek-v4.1-flash-maas)` |   |
| Google 模型 ||
| [Gemma 4 26B A4B IT](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-4-26b-a4b-it-maas) experimental <br /> `(gemma-4-26b-a4b-it-maas)` |   |
| ZAI.org 模型 ||
| [GLM 5.2](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5.2-maas) preview <br /> `(glm-5.2-maas)` |   |
| OpenAI 模型 ||
| [gpt-oss 120B](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas) <br /> `(gpt-oss-120b-maas)` |   |
| Llama 模型 ||
| Llama 4 Maverick 17B-128E |   |
| Llama 4 Scout 17B-16E |   |

### 多區域

|   | 美國多區域 (us) | 歐盟多區域 (eu) |
|---|---|---|
| DeepSeek 模型 |||
| [DeepSeek-V4.1-Flash-1017](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas) preview <br /> `(deepseek-v4.1-flash-1017-maas)` |   |   |
| [DeepSeek-V4.1-Flash](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-maas) preview <br /> `(deepseek-v4.1-flash-maas)` |   |   |
| Google 模型 |||
| [Gemma 4 26B A4B IT](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-4-26b-a4b-it-maas) experimental <br /> `(gemma-4-26b-a4b-it-maas)` |   |   |
| ZAI.org 模型 |||
| [GLM 5.2](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5.2-maas) preview <br /> `(glm-5.2-maas)` |   |   |
| OpenAI 模型 |||
| [gpt-oss 120B](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas) <br /> `(gpt-oss-120b-maas)` |   |   |
| Llama 模型 |||
| Llama 4 Maverick 17B-128E |   |   |
| Llama 4 Scout 17B-16E |   |   |

### 美國

|   | 奧勒岡州 (us-west1) | 拉斯維加斯 (us-west4) | 愛荷華州 (us-central1) | 南卡羅來納州 (us-east1) | 北維吉尼亞州 (us-east4) | 哥倫布 (us-east5) | 達拉斯 (us-south1) |
|---|---|---|---|---|---|---|---|
| DeepSeek 模型 ||||||||
| [DeepSeek-V4.1-Flash-1017](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas) preview <br /> `(deepseek-v4.1-flash-1017-maas)` |   |   |   |   |   |   |   |
| [DeepSeek-V4.1-Flash](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-maas) preview <br /> `(deepseek-v4.1-flash-maas)` |   |   |   |   |   |   |   |
| Google 模型 ||||||||
| [Gemma 4 26B A4B IT](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-4-26b-a4b-it-maas) experimental <br /> `(gemma-4-26b-a4b-it-maas)` |   |   |   |   |   |   |   |
| ZAI.org 模型 ||||||||
| [GLM 5.2](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5.2-maas) preview <br /> `(glm-5.2-maas)` |   |   |   |   |   |   |   |
| OpenAI 模型 ||||||||
| [gpt-oss 120B](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas) <br /> `(gpt-oss-120b-maas)` |   |   |   |   |   |   |   |
| Llama 模型 ||||||||
| Llama 4 Maverick 17B-128E |   |   |   |   |   |   |   |
| Llama 4 Scout 17B-16E |   |   |   |   |   |   |   |

### 美洲

|   | 蒙特婁 (northamerica-northeast1) | 聖保羅 (southamerica-east1) |
|---|---|---|
| DeepSeek 模型 |||
| [DeepSeek-V4.1-Flash-1017](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas) preview <br /> `(deepseek-v4.1-flash-1017-maas)` |   |   |
| [DeepSeek-V4.1-Flash](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-maas) preview <br /> `(deepseek-v4.1-flash-maas)` |   |   |
| Google 模型 |||
| [Gemma 4 26B A4B IT](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-4-26b-a4b-it-maas) experimental <br /> `(gemma-4-26b-a4b-it-maas)` |   |   |
| ZAI.org 模型 |||
| [GLM 5.2](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5.2-maas) preview <br /> `(glm-5.2-maas)` |   |   |
| OpenAI 模型 |||
| [gpt-oss 120B](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas) <br /> `(gpt-oss-120b-maas)` |   |   |
| Llama 模型 |||
| Llama 4 Maverick 17B-128E |   |   |
| Llama 4 Scout 17B-16E |   |   |

### 歐洲

|   | 倫敦 (europe-west2) | 比利時 (europe-west1) | 荷蘭 (europe-west4) | 蘇黎世 (europe-west6) | 法蘭克福 (europe-west3) | 芬蘭 (europe-north1) | 華沙 (europe-central2) | 米蘭 (europe-west8) | 馬德里 (europe-southwest1) | 巴黎 (europe-west9) |
|---|---|---|---|---|---|---|---|---|---|---|
| DeepSeek 模型 |||||||||||
| [DeepSeek-V4.1-Flash-1017](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas) preview <br /> `(deepseek-v4.1-flash-1017-maas)` |   |   |   |   |   |   |   |   |   |   |
| [DeepSeek-V4.1-Flash](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-maas) preview <br /> `(deepseek-v4.1-flash-maas)` |   |   |   |   |   |   |   |   |   |   |
| Google 模型 |||||||||||
| [Gemma 4 26B A4B IT](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-4-26b-a4b-it-maas) experimental <br /> `(gemma-4-26b-a4b-it-maas)` |   |   |   |   |   |   |   |   |   |   |
| ZAI.org 模型 |||||||||||
| [GLM 5.2](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5.2-maas) preview <br /> `(glm-5.2-maas)` |   |   |   |   |   |   |   |   |   |   |
| OpenAI 模型 |||||||||||
| [gpt-oss 120B](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas) <br /> `(gpt-oss-120b-maas)` |   |   |   |   |   |   |   |   |   |   |
| Llama 模型 |||||||||||
| Llama 4 Maverick 17B-128E |   |   |   |   |   |   |   |   |   |   |
| Llama 4 Scout 17B-16E |   |   |   |   |   |   |   |   |   |   |

### 亞太地區

|   | 孟買 (asia-south1) | 新加坡 (asia-southeast1) | 香港 (asia-east2) | 台灣 (asia-east1) | 東京 (asia-northeast1) | 雪梨 (australia-southeast1) | 首爾 (asia-northeast3) |
|---|---|---|---|---|---|---|---|
| DeepSeek 模型 ||||||||
| [DeepSeek-V4.1-Flash-1017](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas) preview <br /> `(deepseek-v4.1-flash-1017-maas)` |   |   |   |   |   |   |   |
| [DeepSeek-V4.1-Flash](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-maas) preview <br /> `(deepseek-v4.1-flash-maas)` |   |   |   |   |   |   |   |
| Google 模型 ||||||||
| [Gemma 4 26B A4B IT](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-4-26b-a4b-it-maas) experimental <br /> `(gemma-4-26b-a4b-it-maas)` |   |   |   |   |   |   |   |
| ZAI.org 模型 ||||||||
| [GLM 5.2](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5.2-maas) preview <br /> `(glm-5.2-maas)` |   |   |   |   |   |   |   |
| OpenAI 模型 ||||||||
| [gpt-oss 120B](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas) <br /> `(gpt-oss-120b-maas)` |   |   |   |   |   |   |   |
| Llama 模型 ||||||||
| Llama 4 Maverick 17B-128E |   |   |   |   |   |   |   |
| Llama 4 Scout 17B-16E |   |   |   |   |   |   |   |

### 中東

|   | 特拉維夫 (me-west1) | 杜哈 (me-central1) | 達曼 (me-central2) |
|---|---|---|---|
| DeepSeek 模型 ||||
| [DeepSeek-V4.1-Flash-1017](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas) preview <br /> `(deepseek-v4.1-flash-1017-maas)` |   |   |   |
| [DeepSeek-V4.1-Flash](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-maas) preview <br /> `(deepseek-v4.1-flash-maas)` |   |   |   |
| Google 模型 ||||
| [Gemma 4 26B A4B IT](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-4-26b-a4b-it-maas) experimental <br /> `(gemma-4-26b-a4b-it-maas)` |   |   |   |
| ZAI.org 模型 ||||
| [GLM 5.2](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5.2-maas) preview <br /> `(glm-5.2-maas)` |   |   |   |
| OpenAI 模型 ||||
| [gpt-oss 120B](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas) <br /> `(gpt-oss-120b-maas)` |   |   |   |
| Llama 模型 ||||
| Llama 4 Maverick 17B-128E |   |   |   |
| Llama 4 Scout 17B-16E |   |   |   |