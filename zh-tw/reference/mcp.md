---
title: "MCP 參考：aiplatform.googleapis.com"
original_title: "MCP Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp"
lastmod: "2026-07-30T18:17:57+00:00"
---

# MCP 參考：aiplatform.googleapis.com

Model Context Protocol (MCP) 伺服器，提供 Agent Platform 工具，可在 Google Cloud 上建構、部署及擴展預測式機器學習與生成式 AI 應用程式。

[Model Context Protocol (MCP) 伺服器](https://modelcontextprotocol.io/docs/learn/server-concepts)是外部服務與大型語言模型 (LLM) 或 AI 應用程式之間的中介；外部服務可為 LLM 或 AI 應用程式提供上下文、資料或功能。MCP 伺服器可將 AI 應用程式連接至資料庫與網路服務等外部系統，並將其回應轉換為 AI 應用程式能夠理解的格式。

### 伺服器設定


使用前，您必須[啟用 MCP 伺服器](https://docs.cloud.google.com/mcp/enable-disable-mcp-servers)並[設定驗證](https://docs.cloud.google.com/mcp/authenticate-mcp)。如要進一步瞭解如何使用 Google 與 Google Cloud 遠端 MCP 伺服器，請參閱 [Google Cloud MCP 伺服器總覽](https://docs.cloud.google.com/mcp/overview)。

### 伺服器端點

MCP 服務端點是 MCP 伺服器的網路位址與通訊介面（通常是網址），AI 應用程式（MCP 用戶端的 Host）會使用該端點建立安全、標準化的連線。它是 LLM 請求上下文、呼叫工具或存取資源的聯絡點。Google MCP 端點可以是全球性或區域性。

Agent Platform API MCP 伺服器具有下列 MCP 端點：

#### 端點

- https://aiplatform.googleapis.com/mcp/generate
- https://aiplatform.googleapis.com/mcp/predict
- https://aiplatform.googleapis.com/mcp/notebook
- https://aiplatform.googleapis.com/mcp/endpoints
- https://aiplatform.googleapis.com/mcp/models
- https://aiplatform.googleapis.com/mcp/tuning
- https://aiplatform.googleapis.com/mcp/evaluation
- https://aiplatform.googleapis.com/mcp/prompts
- https://africa-south1-aiplatform.googleapis.com/mcp/generate
- https://africa-south1-aiplatform.googleapis.com/mcp/predict
- https://africa-south1-aiplatform.googleapis.com/mcp/notebook
- https://africa-south1-aiplatform.googleapis.com/mcp/endpoints
- https://africa-south1-aiplatform.googleapis.com/mcp/models
- https://africa-south1-aiplatform.googleapis.com/mcp/tuning
- https://africa-south1-aiplatform.googleapis.com/mcp/evaluation
- https://africa-south1-aiplatform.googleapis.com/mcp/prompts
- https://asia-east1-aiplatform.googleapis.com/mcp/generate
- https://asia-east1-aiplatform.googleapis.com/mcp/predict
- https://asia-east1-aiplatform.googleapis.com/mcp/notebook
- https://asia-east1-aiplatform.googleapis.com/mcp/endpoints
- https://asia-east1-aiplatform.googleapis.com/mcp/models
- https://asia-east1-aiplatform.googleapis.com/mcp/tuning
- https://asia-east1-aiplatform.googleapis.com/mcp/evaluation
- https://asia-east1-aiplatform.googleapis.com/mcp/prompts
- https://asia-east2-aiplatform.googleapis.com/mcp/generate
- https://asia-east2-aiplatform.googleapis.com/mcp/predict
- https://asia-east2-aiplatform.googleapis.com/mcp/notebook
- https://asia-east2-aiplatform.googleapis.com/mcp/endpoints
- https://asia-east2-aiplatform.googleapis.com/mcp/models
- https://asia-east2-aiplatform.googleapis.com/mcp/tuning
- https://asia-east2-aiplatform.googleapis.com/mcp/evaluation
- https://asia-east2-aiplatform.googleapis.com/mcp/prompts
- https://asia-northeast1-aiplatform.googleapis.com/mcp/generate
- https://asia-northeast1-aiplatform.googleapis.com/mcp/predict
- https://asia-northeast1-aiplatform.googleapis.com/mcp/notebook
- https://asia-northeast1-aiplatform.googleapis.com/mcp/endpoints
- https://asia-northeast1-aiplatform.googleapis.com/mcp/models
- https://asia-northeast1-aiplatform.googleapis.com/mcp/tuning
- https://asia-northeast1-aiplatform.googleapis.com/mcp/evaluation
- https://asia-northeast1-aiplatform.googleapis.com/mcp/prompts
- https://asia-northeast2-aiplatform.googleapis.com/mcp/generate
- https://asia-northeast2-aiplatform.googleapis.com/mcp/predict
- https://asia-northeast2-aiplatform.googleapis.com/mcp/notebook
- https://asia-northeast2-aiplatform.googleapis.com/mcp/endpoints
- https://asia-northeast2-aiplatform.googleapis.com/mcp/models
- https://asia-northeast2-aiplatform.googleapis.com/mcp/tuning
- https://asia-northeast2-aiplatform.googleapis.com/mcp/evaluation
- https://asia-northeast2-aiplatform.googleapis.com/mcp/prompts
- https://asia-northeast3-aiplatform.googleapis.com/mcp/generate
- https://asia-northeast3-aiplatform.googleapis.com/mcp/predict
- https://asia-northeast3-aiplatform.googleapis.com/mcp/notebook
- https://asia-northeast3-aiplatform.googleapis.com/mcp/endpoints
- https://asia-northeast3-aiplatform.googleapis.com/mcp/models
- https://asia-northeast3-aiplatform.googleapis.com/mcp/tuning
- https://asia-northeast3-aiplatform.googleapis.com/mcp/evaluation
- https://asia-northeast3-aiplatform.googleapis.com/mcp/prompts
- https://asia-south1-aiplatform.googleapis.com/mcp/generate
- https://asia-south1-aiplatform.googleapis.com/mcp/predict
- https://asia-south1-aiplatform.googleapis.com/mcp/notebook
- https://asia-south1-aiplatform.googleapis.com/mcp/endpoints
- https://asia-south1-aiplatform.googleapis.com/mcp/models
- https://asia-south1-aiplatform.googleapis.com/mcp/tuning
- https://asia-south1-aiplatform.googleapis.com/mcp/evaluation
- https://asia-south1-aiplatform.googleapis.com/mcp/prompts
- https://asia-southeast1-aiplatform.googleapis.com/mcp/generate
- https://asia-southeast1-aiplatform.googleapis.com/mcp/predict
- https://asia-southeast1-aiplatform.googleapis.com/mcp/notebook
- https://asia-southeast1-aiplatform.googleapis.com/mcp/endpoints
- https://asia-southeast1-aiplatform.googleapis.com/mcp/models
- https://asia-southeast1-aiplatform.googleapis.com/mcp/tuning
- https://asia-southeast1-aiplatform.googleapis.com/mcp/evaluation
- https://asia-southeast1-aiplatform.googleapis.com/mcp/prompts
- https://asia-southeast2-aiplatform.googleapis.com/mcp/generate
- https://asia-southeast2-aiplatform.googleapis.com/mcp/predict
- https://asia-southeast2-aiplatform.googleapis.com/mcp/notebook
- https://asia-southeast2-aiplatform.googleapis.com/mcp/endpoints
- https://asia-southeast2-aiplatform.googleapis.com/mcp/models
- https://asia-southeast2-aiplatform.googleapis.com/mcp/tuning
- https://asia-southeast2-aiplatform.googleapis.com/mcp/evaluation
- https://asia-southeast2-aiplatform.googleapis.com/mcp/prompts
- https://australia-southeast1-aiplatform.googleapis.com/mcp/generate
- https://australia-southeast1-aiplatform.googleapis.com/mcp/predict
- https://australia-southeast1-aiplatform.googleapis.com/mcp/notebook
- https://australia-southeast1-aiplatform.googleapis.com/mcp/endpoints
- https://australia-southeast1-aiplatform.googleapis.com/mcp/models
- https://australia-southeast1-aiplatform.googleapis.com/mcp/tuning
- https://australia-southeast1-aiplatform.googleapis.com/mcp/evaluation
- https://australia-southeast1-aiplatform.googleapis.com/mcp/prompts
- https://australia-southeast2-aiplatform.googleapis.com/mcp/generate
- https://australia-southeast2-aiplatform.googleapis.com/mcp/predict
- https://australia-southeast2-aiplatform.googleapis.com/mcp/notebook
- https://australia-southeast2-aiplatform.googleapis.com/mcp/endpoints
- https://australia-southeast2-aiplatform.googleapis.com/mcp/models
- https://australia-southeast2-aiplatform.googleapis.com/mcp/tuning
- https://australia-southeast2-aiplatform.googleapis.com/mcp/evaluation
- https://australia-southeast2-aiplatform.googleapis.com/mcp/prompts
- https://europe-central2-aiplatform.googleapis.com/mcp/generate
- https://europe-central2-aiplatform.googleapis.com/mcp/predict
- https://europe-central2-aiplatform.googleapis.com/mcp/notebook
- https://europe-central2-aiplatform.googleapis.com/mcp/endpoints
- https://europe-central2-aiplatform.googleapis.com/mcp/models
- https://europe-central2-aiplatform.googleapis.com/mcp/tuning
- https://europe-central2-aiplatform.googleapis.com/mcp/evaluation
- https://europe-central2-aiplatform.googleapis.com/mcp/prompts
- https://europe-north1-aiplatform.googleapis.com/mcp/generate
- https://europe-north1-aiplatform.googleapis.com/mcp/predict
- https://europe-north1-aiplatform.googleapis.com/mcp/notebook
- https://europe-north1-aiplatform.googleapis.com/mcp/endpoints
- https://europe-north1-aiplatform.googleapis.com/mcp/models
- https://europe-north1-aiplatform.googleapis.com/mcp/tuning
- https://europe-north1-aiplatform.googleapis.com/mcp/evaluation
- https://europe-north1-aiplatform.googleapis.com/mcp/prompts
- https://europe-southwest1-aiplatform.googleapis.com/mcp/generate
- https://europe-southwest1-aiplatform.googleapis.com/mcp/predict
- https://europe-southwest1-aiplatform.googleapis.com/mcp/notebook
- https://europe-southwest1-aiplatform.googleapis.com/mcp/endpoints
- https://europe-southwest1-aiplatform.googleapis.com/mcp/models
- https://europe-southwest1-aiplatform.googleapis.com/mcp/tuning
- https://europe-southwest1-aiplatform.googleapis.com/mcp/evaluation
- https://europe-southwest1-aiplatform.googleapis.com/mcp/prompts
- https://europe-west1-aiplatform.googleapis.com/mcp/generate
- https://europe-west1-aiplatform.googleapis.com/mcp/predict
- https://europe-west1-aiplatform.googleapis.com/mcp/notebook
- https://europe-west1-aiplatform.googleapis.com/mcp/endpoints
- https://europe-west1-aiplatform.googleapis.com/mcp/models
- https://europe-west1-aiplatform.googleapis.com/mcp/tuning
- https://europe-west1-aiplatform.googleapis.com/mcp/evaluation
- https://europe-west1-aiplatform.googleapis.com/mcp/prompts
- https://europe-west2-aiplatform.googleapis.com/mcp/generate
- https://europe-west2-aiplatform.googleapis.com/mcp/predict
- https://europe-west2-aiplatform.googleapis.com/mcp/notebook
- https://europe-west2-aiplatform.googleapis.com/mcp/endpoints
- https://europe-west2-aiplatform.googleapis.com/mcp/models
- https://europe-west2-aiplatform.googleapis.com/mcp/tuning
- https://europe-west2-aiplatform.googleapis.com/mcp/evaluation
- https://europe-west2-aiplatform.googleapis.com/mcp/prompts
- https://europe-west3-aiplatform.googleapis.com/mcp/generate
- https://europe-west3-aiplatform.googleapis.com/mcp/predict
- https://europe-west3-aiplatform.googleapis.com/mcp/notebook
- https://europe-west3-aiplatform.googleapis.com/mcp/endpoints
- https://europe-west3-aiplatform.googleapis.com/mcp/models
- https://europe-west3-aiplatform.googleapis.com/mcp/tuning
- https://europe-west3-aiplatform.googleapis.com/mcp/evaluation
- https://europe-west3-aiplatform.googleapis.com/mcp/prompts
- https://europe-west4-aiplatform.googleapis.com/mcp/generate
- https://europe-west4-aiplatform.googleapis.com/mcp/predict
- https://europe-west4-aiplatform.googleapis.com/mcp/notebook
- https://europe-west4-aiplatform.googleapis.com/mcp/endpoints
- https://europe-west4-aiplatform.googleapis.com/mcp/models
- https://europe-west4-aiplatform.googleapis.com/mcp/tuning
- https://europe-west4-aiplatform.googleapis.com/mcp/evaluation
- https://europe-west4-aiplatform.googleapis.com/mcp/prompts
- https://europe-west6-aiplatform.googleapis.com/mcp/generate
- https://europe-west6-aiplatform.googleapis.com/mcp/predict
- https://europe-west6-aiplatform.googleapis.com/mcp/notebook
- https://europe-west6-aiplatform.googleapis.com/mcp/endpoints
- https://europe-west6-aiplatform.googleapis.com/mcp/models
- https://europe-west6-aiplatform.googleapis.com/mcp/tuning
- https://europe-west6-aiplatform.googleapis.com/mcp/evaluation
- https://europe-west6-aiplatform.googleapis.com/mcp/prompts
- https://europe-west8-aiplatform.googleapis.com/mcp/generate
- https://europe-west8-aiplatform.googleapis.com/mcp/predict
- https://europe-west8-aiplatform.googleapis.com/mcp/notebook
- https://europe-west8-aiplatform.googleapis.com/mcp/endpoints
- https://europe-west8-aiplatform.googleapis.com/mcp/models
- https://europe-west8-aiplatform.googleapis.com/mcp/tuning
- https://europe-west8-aiplatform.googleapis.com/mcp/evaluation
- https://europe-west8-aiplatform.googleapis.com/mcp/prompts
- https://europe-west9-aiplatform.googleapis.com/mcp/generate
- https://europe-west9-aiplatform.googleapis.com/mcp/predict
- https://europe-west9-aiplatform.googleapis.com/mcp/notebook
- https://europe-west9-aiplatform.googleapis.com/mcp/endpoints
- https://europe-west9-aiplatform.googleapis.com/mcp/models
- https://europe-west9-aiplatform.googleapis.com/mcp/tuning
- https://europe-west9-aiplatform.googleapis.com/mcp/evaluation
- https://europe-west9-aiplatform.googleapis.com/mcp/prompts
- https://europe-west12-aiplatform.googleapis.com/mcp/generate
- https://europe-west12-aiplatform.googleapis.com/mcp/predict
- https://europe-west12-aiplatform.googleapis.com/mcp/notebook
- https://europe-west12-aiplatform.googleapis.com/mcp/endpoints
- https://europe-west12-aiplatform.googleapis.com/mcp/models
- https://europe-west12-aiplatform.googleapis.com/mcp/tuning
- https://europe-west12-aiplatform.googleapis.com/mcp/evaluation
- https://europe-west12-aiplatform.googleapis.com/mcp/prompts
- https://me-central1-aiplatform.googleapis.com/mcp/generate
- https://me-central1-aiplatform.googleapis.com/mcp/predict
- https://me-central1-aiplatform.googleapis.com/mcp/notebook
- https://me-central1-aiplatform.googleapis.com/mcp/endpoints
- https://me-central1-aiplatform.googleapis.com/mcp/models
- https://me-central1-aiplatform.googleapis.com/mcp/tuning
- https://me-central1-aiplatform.googleapis.com/mcp/evaluation
- https://me-central1-aiplatform.googleapis.com/mcp/prompts
- https://me-central2-aiplatform.googleapis.com/mcp/generate
- https://me-central2-aiplatform.googleapis.com/mcp/predict
- https://me-central2-aiplatform.googleapis.com/mcp/notebook
- https://me-central2-aiplatform.googleapis.com/mcp/endpoints
- https://me-central2-aiplatform.googleapis.com/mcp/models
- https://me-central2-aiplatform.googleapis.com/mcp/tuning
- https://me-central2-aiplatform.googleapis.com/mcp/evaluation
- https://me-central2-aiplatform.googleapis.com/mcp/prompts
- https://me-west1-aiplatform.googleapis.com/mcp/generate
- https://me-west1-aiplatform.googleapis.com/mcp/predict
- https://me-west1-aiplatform.googleapis.com/mcp/notebook
- https://me-west1-aiplatform.googleapis.com/mcp/endpoints
- https://me-west1-aiplatform.googleapis.com/mcp/models
- https://me-west1-aiplatform.googleapis.com/mcp/tuning
- https://me-west1-aiplatform.googleapis.com/mcp/evaluation
- https://me-west1-aiplatform.googleapis.com/mcp/prompts
- https://northamerica-northeast1-aiplatform.googleapis.com/mcp/generate
- https://northamerica-northeast1-aiplatform.googleapis.com/mcp/predict
- https://northamerica-northeast1-aiplatform.googleapis.com/mcp/notebook
- https://northamerica-northeast1-aiplatform.googleapis.com/mcp/endpoints
- https://northamerica-northeast1-aiplatform.googleapis.com/mcp/models
- https://northamerica-northeast1-aiplatform.googleapis.com/mcp/tuning
- https://northamerica-northeast1-aiplatform.googleapis.com/mcp/evaluation
- https://northamerica-northeast1-aiplatform.googleapis.com/mcp/prompts
- https://northamerica-northeast2-aiplatform.googleapis.com/mcp/generate
- https://northamerica-northeast2-aiplatform.googleapis.com/mcp/predict
- https://northamerica-northeast2-aiplatform.googleapis.com/mcp/notebook
- https://northamerica-northeast2-aiplatform.googleapis.com/mcp/endpoints
- https://northamerica-northeast2-aiplatform.googleapis.com/mcp/models
- https://northamerica-northeast2-aiplatform.googleapis.com/mcp/tuning
- https://northamerica-northeast2-aiplatform.googleapis.com/mcp/evaluation
- https://northamerica-northeast2-aiplatform.googleapis.com/mcp/prompts
- https://southamerica-east1-aiplatform.googleapis.com/mcp/generate
- https://southamerica-east1-aiplatform.googleapis.com/mcp/predict
- https://southamerica-east1-aiplatform.googleapis.com/mcp/notebook
- https://southamerica-east1-aiplatform.googleapis.com/mcp/endpoints
- https://southamerica-east1-aiplatform.googleapis.com/mcp/models
- https://southamerica-east1-aiplatform.googleapis.com/mcp/tuning
- https://southamerica-east1-aiplatform.googleapis.com/mcp/evaluation
- https://southamerica-east1-aiplatform.googleapis.com/mcp/prompts
- https://southamerica-west1-aiplatform.googleapis.com/mcp/generate
- https://southamerica-west1-aiplatform.googleapis.com/mcp/predict
- https://southamerica-west1-aiplatform.googleapis.com/mcp/notebook
- https://southamerica-west1-aiplatform.googleapis.com/mcp/endpoints
- https://southamerica-west1-aiplatform.googleapis.com/mcp/models
- https://southamerica-west1-aiplatform.googleapis.com/mcp/tuning
- https://southamerica-west1-aiplatform.googleapis.com/mcp/evaluation
- https://southamerica-west1-aiplatform.googleapis.com/mcp/prompts
- https://us-central1-aiplatform.googleapis.com/mcp/generate
- https://us-central1-aiplatform.googleapis.com/mcp/predict
- https://us-central1-aiplatform.googleapis.com/mcp/notebook
- https://us-central1-aiplatform.googleapis.com/mcp/endpoints
- https://us-central1-aiplatform.googleapis.com/mcp/models
- https://us-central1-aiplatform.googleapis.com/mcp/tuning
- https://us-central1-aiplatform.googleapis.com/mcp/evaluation
- https://us-central1-aiplatform.googleapis.com/mcp/prompts
- https://us-east1-aiplatform.googleapis.com/mcp/generate
- https://us-east1-aiplatform.googleapis.com/mcp/predict
- https://us-east1-aiplatform.googleapis.com/mcp/notebook
- https://us-east1-aiplatform.googleapis.com/mcp/endpoints
- https://us-east1-aiplatform.googleapis.com/mcp/models
- https://us-east1-aiplatform.googleapis.com/mcp/tuning
- https://us-east1-aiplatform.googleapis.com/mcp/evaluation
- https://us-east1-aiplatform.googleapis.com/mcp/prompts
- https://us-east4-aiplatform.googleapis.com/mcp/generate
- https://us-east4-aiplatform.googleapis.com/mcp/predict
- https://us-east4-aiplatform.googleapis.com/mcp/notebook
- https://us-east4-aiplatform.googleapis.com/mcp/endpoints
- https://us-east4-aiplatform.googleapis.com/mcp/models
- https://us-east4-aiplatform.googleapis.com/mcp/tuning
- https://us-east4-aiplatform.googleapis.com/mcp/evaluation
- https://us-east4-aiplatform.googleapis.com/mcp/prompts
- https://us-east5-aiplatform.googleapis.com/mcp/generate
- https://us-east5-aiplatform.googleapis.com/mcp/predict
- https://us-east5-aiplatform.googleapis.com/mcp/notebook
- https://us-east5-aiplatform.googleapis.com/mcp/endpoints
- https://us-east5-aiplatform.googleapis.com/mcp/models
- https://us-east5-aiplatform.googleapis.com/mcp/tuning
- https://us-east5-aiplatform.googleapis.com/mcp/evaluation
- https://us-east5-aiplatform.googleapis.com/mcp/prompts
- https://us-south1-aiplatform.googleapis.com/mcp/generate
- https://us-south1-aiplatform.googleapis.com/mcp/predict
- https://us-south1-aiplatform.googleapis.com/mcp/notebook
- https://us-south1-aiplatform.googleapis.com/mcp/endpoints
- https://us-south1-aiplatform.googleapis.com/mcp/models
- https://us-south1-aiplatform.googleapis.com/mcp/tuning
- https://us-south1-aiplatform.googleapis.com/mcp/evaluation
- https://us-south1-aiplatform.googleapis.com/mcp/prompts
- https://us-west1-aiplatform.googleapis.com/mcp/generate
- https://us-west1-aiplatform.googleapis.com/mcp/predict
- https://us-west1-aiplatform.googleapis.com/mcp/notebook
- https://us-west1-aiplatform.googleapis.com/mcp/endpoints
- https://us-west1-aiplatform.googleapis.com/mcp/models
- https://us-west1-aiplatform.googleapis.com/mcp/tuning
- https://us-west1-aiplatform.googleapis.com/mcp/evaluation
- https://us-west1-aiplatform.googleapis.com/mcp/prompts
- https://us-west2-aiplatform.googleapis.com/mcp/generate
- https://us-west2-aiplatform.googleapis.com/mcp/predict
- https://us-west2-aiplatform.googleapis.com/mcp/notebook
- https://us-west2-aiplatform.googleapis.com/mcp/endpoints
- https://us-west2-aiplatform.googleapis.com/mcp/models
- https://us-west2-aiplatform.googleapis.com/mcp/tuning
- https://us-west2-aiplatform.googleapis.com/mcp/evaluation
- https://us-west2-aiplatform.googleapis.com/mcp/prompts
- https://us-west3-aiplatform.googleapis.com/mcp/generate
- https://us-west3-aiplatform.googleapis.com/mcp/predict
- https://us-west3-aiplatform.googleapis.com/mcp/notebook
- https://us-west3-aiplatform.googleapis.com/mcp/endpoints
- https://us-west3-aiplatform.googleapis.com/mcp/models
- https://us-west3-aiplatform.googleapis.com/mcp/tuning
- https://us-west3-aiplatform.googleapis.com/mcp/evaluation
- https://us-west3-aiplatform.googleapis.com/mcp/prompts
- https://us-west4-aiplatform.googleapis.com/mcp/generate
- https://us-west4-aiplatform.googleapis.com/mcp/predict
- https://us-west4-aiplatform.googleapis.com/mcp/notebook
- https://us-west4-aiplatform.googleapis.com/mcp/endpoints
- https://us-west4-aiplatform.googleapis.com/mcp/models
- https://us-west4-aiplatform.googleapis.com/mcp/tuning
- https://us-west4-aiplatform.googleapis.com/mcp/evaluation
- https://us-west4-aiplatform.googleapis.com/mcp/prompts
- https://aiplatform.eu.rep.googleapis.com/mcp/generate
- https://aiplatform.eu.rep.googleapis.com/mcp/predict
- https://aiplatform.eu.rep.googleapis.com/mcp/notebook
- https://aiplatform.eu.rep.googleapis.com/mcp/endpoints
- https://aiplatform.eu.rep.googleapis.com/mcp/models
- https://aiplatform.eu.rep.googleapis.com/mcp/tuning
- https://aiplatform.eu.rep.googleapis.com/mcp/evaluation
- https://aiplatform.eu.rep.googleapis.com/mcp/prompts
- https://aiplatform.us.rep.googleapis.com/mcp/generate
- https://aiplatform.us.rep.googleapis.com/mcp/predict
- https://aiplatform.us.rep.googleapis.com/mcp/notebook
- https://aiplatform.us.rep.googleapis.com/mcp/endpoints
- https://aiplatform.us.rep.googleapis.com/mcp/models
- https://aiplatform.us.rep.googleapis.com/mcp/tuning
- https://aiplatform.us.rep.googleapis.com/mcp/evaluation
- https://aiplatform.us.rep.googleapis.com/mcp/prompts

Agent Platform API MCP 伺服器提供下列 MCP 工具集端點：

- https://aiplatform.googleapis.com/mcp/generate
- https://aiplatform.googleapis.com/mcp/predict
- https://aiplatform.googleapis.com/mcp/notebook
- https://aiplatform.googleapis.com/mcp/endpoints
- https://aiplatform.googleapis.com/mcp/models
- https://aiplatform.googleapis.com/mcp/tuning
- https://aiplatform.googleapis.com/mcp/evaluation
- https://aiplatform.googleapis.com/mcp/prompts

## MCP 工具

[MCP 工具](https://modelcontextprotocol.io/legacy/concepts/tools)是 MCP 伺服器向 LLM 或 AI 應用程式公開的函式或可執行功能，可在現實世界中執行動作。工具集是一組對特定工作有用的工具。使用工具集可協助您的代理程式表現得更好，因為這會減少代理程式可用的工具數量。

### 工具集

aiplatform.googleapis.com MCP 伺服器具有下列工具集：

| MCP 工具集 |||
| 端點 | 說明 | 工具 |
|---|---|---|
| /mcp/generate | 生成式 AI 工具 | ` - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/generate_content - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/count_tokens - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/embed_content ` |
| /mcp/predict | 預測工具 | ` - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/predict - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/raw_predict ` |
| /mcp/notebook | Colab Enterprise 筆記本工具 | ` - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime_template - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_get_notebook_runtime_template - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_list_notebook_runtime_templates - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_delete_notebook_runtime_template - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_update_notebook_runtime_template - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_create_notebook_runtime - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_get_notebook_runtime - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_list_notebook_runtimes - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_delete_notebook_runtime - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_upgrade_notebook_runtime - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_start_notebook_runtime - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/colab_enterprise_stop_notebook_runtime - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_create_job - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_get_job - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_list_jobs - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_delete_job - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_notebook_execution_schedule - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/delete_notebook_execution_schedule - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/get_notebook_execution_schedule - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_notebook_execution_schedules - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/pause_notebook_execution_schedule - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/resume_notebook_execution_schedule - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/update_notebook_execution_schedule - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/get_operation ` |
| /mcp/endpoints | 端點管理工具 | ` - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/get_endpoint - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_endpoints - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/update_endpoint - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/delete_endpoint - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/get_operation ` |
| /mcp/models | 模型登錄檔工具 | ` - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_models - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/get_model - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/update_model - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/delete_model - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/get_endpoint - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_endpoints - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/update_endpoint - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/delete_endpoint - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/get_operation ` |
| /mcp/tuning | 模型微調工具 | ` - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/get_tuning_job - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/cancel_tuning_job - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/get_operation ` |
| /mcp/evaluation | 品質評估工具 | ` - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances ` |
| /mcp/prompts | 提示詞管理工具 | ` - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_prompt - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/get_prompt - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_prompts - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/update_prompt - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/delete_prompt - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/get_endpoint - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_endpoints - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/update_endpoint - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/delete_endpoint - https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/get_operation ` |

### 取得 MCP 工具規格


如要取得 MCP 伺服器中所有工具的 MCP 工具規格，請使用 `tools/list` 方法。下列範例示範如何使用 `curl` 列出 MCP 伺服器目前提供的所有工具及其規格。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/list", "jsonrpc": "2.0", "id": 1 }' ``` |