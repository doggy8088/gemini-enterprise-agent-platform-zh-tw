---
title: "資料落地"
original_title: "Data Residency"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency"
lastmod: "2026-12-04T00:47:42+00:00"
---

儲存在客戶所選位置的靜態資料，會一直保留在該[位置](https://cloud.google.com/about/locations)，與客戶請求所呼叫的 Gemini Enterprise Agent Platform 端點無關。

<br />

全域端點列於
[部署與端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)頁面。提交至 `global` 端點的請求可能在全球任一 Google Cloud 位置處理，因此不提供任何資料落地保證。如需 Google Cloud 資料中心位置清單，請參閱
[Cloud 位置](https://cloud.google.com/about/locations)。

## 您的資料存放與處理的位置

Gemini Enterprise Agent Platform 清楚揭露您的資料儲存在何處（「靜態」）以及實際模型運算在何處進行（「ML 處理」）。

### 1. 靜態資料（儲存）

當您在 Agent Platform 上儲存資料（例如自訂模型權重或中繼資料）時，資料會實際儲存在您所選擇的特定 Google Cloud 位置。無論您使用哪個端點呼叫模型，這項落地保證都會維持。

### 2. ML 處理（使用中）

*ML 處理*是指處理資料以產生模型權重（微調與訓練），或將模型套用至資料以進行模型推論的方法。這項處理的地理位置取決於您選擇的端點：

- **轄區多區域端點**：使用轄區端點時，ML 處理會保留在該特定地理區域內（例如美國或歐盟）。

  > [!NOTE]
  > **注意：** 歐盟多區域 (`eu`) 端點嚴格涵蓋歐盟成員國境內的資料落地。歐盟政治邊界以外的地區，包括英國與瑞士，並不包含在此端點中。

  - **營運效率（統一容量）**：多區域端點消除了區域資源孤島。您不必為個別區域（例如 `us-central1` 與 `us-east4`）分別購買及管理 Provisioned Throughput 配置，而是可以部署單一 Provisioned Throughput 承諾，涵蓋整個轄區邊界（例如美國）。

  - **優先按量付費與 Provisioned Throughput 溢出**：當您將[優先按量付費](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt)請求傳送至 `us` 或 `eu` 多區域端點時，ML 處理會保留在該端點的轄區內。這項承諾在下列情況也適用：

    - 請求因沒有多餘的優先容量而降級至 Standard PayGo（`ON_DEMAND`）。
    - Provisioned Throughput 溢出流量以 `X-Vertex-AI-LLM-Shared-Request-Type: priority` 標頭傳送。

    如需支援區域與多區域 ML 處理的功能清單，請參閱[支援的功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/supported-capabilities)。

  - **合規支援**：多區域端點提供使用中資料隔離控制，協助滿足嚴格的法規框架。雖然多區域端點是符合美國國防部 (DoD) Impact Level 5 (IL5) 或 International Traffic in Arms Regulations (ITAR) 要求的基礎技術能力，但要完全達成合規，還需要更廣泛的客戶自管架構、身分與存取控制。

    > [!IMPORTANT]
    > **重要：** 未明確列為支援美國多區域的模型，不符合 DoD IL5 承諾。IL5 客戶有責任設定[機構政策](https://docs.cloud.google.com/docs/security/compliance/restrict-endpoint-usage)，封鎖全域端點流量，以限制在全域端點上存取這些模型。

- **地區端點**：這類端點（例如 `us-central1`、`europe-west1`）可確保 ML 處理完全保留在該區域所屬的更廣泛多區域或國家轄區內（例如，傳送至 us-central1 的請求會在美國境內處理）。

  在歐洲區域，境內在地處理因模型類型而異（例如，特定模型可能在法國或德國在地處理，其他模型則在更廣泛的歐盟多區域邊界內處理）。如需每個模型與位置的確切 ML 處理承諾，請參閱[下一節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt#supported-models)。
  - **合規一致性**：地區端點符合標準企業資料治理與主權要求（例如 GDPR 與 HIPAA），但需要 DoD IL5 或 ITAR 等專門政府隔離框架的工作負載，應部署在轄區端點上，作為更廣泛合規架構的一部分。
- **全域端點**：全域端點會在全球任意位置路由及處理資料，不將其限制在特定地理區域。這類端點（例如 `https://aiplatform.googleapis.com`）的主機名稱中不指定區域。其設計目的是透過盡可能在靠近客戶端的位置終止 TLS 工作階段，來最大化可用性並最小化延遲，但不提供區域隔離或資料落地保證。

## 支援的模型

本節的表格依模型逐一涵蓋 ML 處理的區域支援，適用於下列模型類別：

- [Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt#ml-processing-google-models)
- [合作夥伴模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt#ml-processing-partner-models)
- [開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt#ml-processing-open-models)

> [!NOTE]
> **注意：** 下表中的勾號表示 ML 處理發生的地理邊界，而非模型支援的端點類型。當您呼叫受支援的 `us` 或 `eu` 多區域端點，或受支援的美國或歐盟單一區域端點時，**美國多區域**或**歐盟多區域**下方的勾號即適用。例如，`gemini-embedding-001` 不支援 `us` 或 `eu` 多區域端點，但傳送至 `us-central1` 或 `europe-west4` 等美國或歐盟單一區域端點的請求，會在該多區域內處理。如需每個模型支援的端點清單，請參閱[部署與端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。

### Google 模型

如需瞭解哪些 Gemini 生成式模型功能支援資料落地，請參閱[支援的功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/supported-capabilities.md.txt)。

[支援的功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/supported-capabilities.md.txt)適用於 Gemini 生成式模型，其中美國與歐盟以外的區域線上 ML 處理需要單一區域 Provisioned Throughput。舊版文字嵌入模型（`text-embedding-004`、`text-embedding-005` 與 `text-multilingual-embedding-002`）在 2027 年 4 月 1 日退役之前，遵循下表所列的各模型線上與批次 ML 處理位置。`gemini-embedding-001` 與 `gemini-embedding-2` 僅在美國與歐盟多區域提供 ML 處理資料落地承諾。


| 模型 | 美國多區域 | 歐盟多區域 | 巴西 (southamerica-east1) | 加拿大 (northamerica-northeast1) | 法國 (europe-west9) | 德國 (europe-west3) | 荷蘭 (europe-west4) | 英國 (europe-west2) | 澳洲 (australia-southeast1) | 印度 (asia-south1) | 日本 (asia-northeast1) | 新加坡 (asia-southeast1) | 南韓 (asia-northeast3) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gemini 4 Neon (`gemini-4-neon`) | 是 | 是 |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 4 Neon for cyber (`gemini-4-neon-cyber-permissive`) | 是 | 是 |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 4 Hydrogen (`gemini-4-hydrogen`) | 是 | 是 |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 4 Carbon (`gemini-4-carbon`) | 是 | 是 |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 4 Argon (`gemini-4-argon`) | 是 | 是 |   |   |   |   |   | 是 |   |   |   | 是 |   |
| Gemini 4 Argon Cyber Permissive (`gemini-4-argon-cyber-permissive`) | 是 | 是 |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 3.8 Live (`gemini-3.8-live`) | 是 | 是 |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 3.8 Flash (`gemini-3.8-flash`) | 是 | 是 |   | 是 |   |   |   |   |   |   | 是 |   |   |
| Gemini 3.8 Flash Cyber (`gemini-3.8-flash-cyber`) | 是 |   |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 3.7 Flash (`gemini-3.7-flash`) | 是 | 是 |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 3.6 Flash (`gemini-3.6-flash`) | 是 | 是 |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 3.5 Flash-Lite (`gemini-3.5-flash-lite`) | 是 | 是 |   |   |   |   |   |   |   | 是 |   |   |   |
| Gemini 3.5 Flash (`gemini-3.5-flash`) | 是 | 是 |   | 是 |   | 是 |   | 是 | 是 | 是 | 是 | 是 |   |
| Gemini 3.5 Transcribe (`gemini-3.5-transcribe, gemini-3.5-transcribe-live`) | 是 | 是 |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 3.1 Flash Image (`gemini-3.1-flash-image`) | 是 | 是 |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 3.1 Flash-Lite (`gemini-3.1-flash-lite`) | 是 | 是 |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 2.5 Flash Live API Native Audio (`gemini-live-2.5-flash-native-audio`) | 是 | 是 |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 2.5 Flash, 128k (`gemini-2.5-flash`) | 是 | 是 | 是 | 是 | 是 | 是 |   | 是 | 是 | 是 | 是 | 是 | 是 |
| Gemini 2.5 Flash, 1M (`gemini-2.5-flash`) | 是 | 是 |   | 是 |   |   |   |   |   |   |   | 是 |   |
| Gemini 2.5 Flash Image (`gemini-2.5-flash-image`) | 是 | 是 |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 2.5 Flash-Lite (`gemini-2.5-flash-lite`) | 是 | 是 |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 2.5 Pro, 1M (`gemini-2.5-pro`) | 是 | 是 |   | 是 |   |   |   |   |   |   |   |   |   |
| Gemini 2.5 Pro, 64k (`gemini-2.5-pro`) | 是 | 是 |   | 是 |   |   |   |   |   |   | 是 |   |   |
| Gemini 2.5 Flash 微調 (`gemini-2.5-flash`) | 是 | 是 |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 2.5 Flash-Lite 微調 (`gemini-2.5-flash-lite`) | 是 | 是 |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 2.5 Pro 微調 (`gemini-2.5-pro`) | 是 | 是 |   |   |   |   |   |   |   |   |   |   |   |
| Gemini Embeddings (`gemini-embedding-001`) | 是 | 是 |   |   |   |   |   |   |   |   |   |   |   |
| Gemini Embedding 2 (`gemini-embedding-2`) | 是 | 是 |   |   |   |   |   |   |   |   |   |   |   |
| Chirp 2: Transcription (`chirp_2`) |   |   |   |   |   |   | 是 |   |   |   |   | 是 |   |
| Chirp 3: Transcription (`chirp_3`) | 是 | 是 |   |   |   |   |   |   |   |   | 是 | 是 |   |
| Chirp 3: HD Voices | 是 | 是 |   |   | 是 |   |   |   |   |   | 是 | 是 |   |
| Chirp 3: Instant Custom Voice | 是 | 是 |   |   | 是 |   |   |   |   |   | 是 | 是 |   |
| 多模態 Embeddings | 是 | 是 |   |   |   |   |   |   |   |   |   |   |   |
| 文字 Embeddings（004）(`text-embedding-004`) | 是 | 是 |   | 是 |   |   |   | 是 | 是 |   | 是 |   |   |
| 文字 Embeddings（005）(`text-embedding-005`) | 是 | 是 |   |   |   |   |   |   |   | 是 |   |   |   |
| 文字 Embeddings（多語言）(`text-multilingual-embedding-002`) | 是 | 是 |   | 是 |   |   |   | 是 |   |   | 是 |   |   |

<br />

### Google Cloud 合作夥伴模型支援

| 模型 | 美國多區域 | 歐盟多區域 | 比利時 (europe-west1) | 荷蘭 (europe-west4) | 新加坡 (asia-southeast1) | 台灣 (asia-east1) |
|---|---|---|---|---|---|---|
| Anthropic's Anthropic's Claude Haiku 5.5 on Google Cloud | 是 | 是 |   |   |   |   |
| Anthropic's Anthropic's Claude Opus 5.5 on Google Cloud | 是 | 是 |   |   | 是 |   |
| Anthropic's Anthropic's Claude Sonnet 5.5 on Google Cloud | 是 | 是 |   |   | 是 |   |
| Anthropic's Anthropic's Claude Sonnet 5 on Google Cloud | 是 | 是 |   |   | 是 |   |
| Anthropic's Anthropic's Claude Opus 5 on Google Cloud | 是 | 是 |   |   | 是 |   |
| Anthropic's Claude Fable 5.2 on Google Cloud | 是 | 是 |   |   |   |   |
| Anthropic's Anthropic's Claude Fable 5.1 on Google Cloud | 是 | 是 |   |   | 是 |   |
| Anthropic's Anthropic's Claude Fable 5 on Google Cloud | 是 | 是 |   |   | 是 |   |
| Anthropic's Anthropic's Claude Haiku 4.5 on Google Cloud | 是 | 是 | 是 |   |   |   |
| Anthropic's Claude Opus 4.5 on Google Cloud (deprecated) | 是 | 是 | 是 |   | 是 |   |
| Anthropic's Anthropic's Claude Opus 4.8 on Google Cloud | 是 | 是 |   |   |   |   |
| Anthropic's Anthropic's Claude Opus 4.7 on Google Cloud | 是 | 是 |   |   |   |   |
| Anthropic's Anthropic's Claude Opus 4.6 on Google Cloud | 是 | 是 | 是 |   | 是 |   |
| Anthropic's Claude Sonnet 4.5 on Google Cloud (deprecated) | 是 | 是 | 是 |   | 是 |   |
| Anthropic's Anthropic's Claude Sonnet 4.6 on Google Cloud | 是 | 是 | 是 |   |   |   |
| Anthropic's Claude 3.5 Haiku on Google Cloud (deprecated) | 是 | 是 | 是 |   |   |   |
| Anthropic's Claude 3 Haiku on Google Cloud (deprecated) | 是 | 是 | 是 |   | 是 |   |
| Anthropic's Claude 3.7 Sonnet on Google Cloud (deprecated) | 是 | 是 | 是 |   |   |   |
| Codestral 2 | 是 | 是 |   | 是 |   |   |
| Mistral Medium 3 | 是 | 是 |   | 是 |   |   |
| Mistral OCR (25.05) | 是 | 是 |   | 是 |   |   |
| Mistral Small 3.1 (25.03) | 是 | 是 |   | 是 |   |   |

### Google Cloud 開放模型支援

| 模型 | 美國多區域 | 歐盟多區域 | 新加坡 (asia-southeast1) |
|---|---|---|---|
| DeepSeek-V4.1-Flash |   |   |   |
| DeepSeek-V4.1-Flash-1017 |   |   |   |
| Gemma 4 26B A4B IT | 是 |   |   |
| GLM 5.2 |   |   |   |
| gpt-oss 120B | 是 |   |   |
| Llama 4 Maverick 17B-128E (Preview) | 是 |   |   |
| Llama 4 Scout 17B-16E (Preview) | 是 |   |   |

## 後續步驟

- 瞭解 [Google Cloud 區域](https://docs.cloud.google.com/docs/geography-and-regions.md.txt)。
- 進一步瞭解
  [依功能區分的安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt)。

- 瞭解 [Gemini Enterprise Agent Platform 位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。
