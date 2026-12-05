---
title: "Gemini 4 Carbon"
original_title: "Gemini 4 Carbon"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon"
lastmod: "2026-12-04T20:25:38+00:00"
---

Gemini 4 Carbon 是 Google 的前沿模型，擅長在
程式設計、金融、法律、
網路安全與科學等領域的複雜真實世界任務中進行深度工作。Gemini 4 Carbon 是 Google Frontier Model，
受 [Service Specific
Terms](https://cloud.google.com/terms/service-terms) 第 34 條約束（詳情請參閱[濫用
監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring#google-frontier-models)）。

Carbon 與先前的 Gemini 模型有
以下不同之處：

- **統一的輸入與輸出 token 限制與長解碼**：Carbon 採用統一的 1,048,576 token 限制，同時包含輸入與輸出 token（其中輸出包括思考、函式呼叫與最終回應），適用於所有支援的 API 介面（[`GenerateContent` API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt)、[Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 與 [OpenAI 相容性 Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/openai.md.txt)）。單一前景區段在串流時最多生成 65,536 個輸出 token（非串流時為 32,768 個 token）。在 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 與 [`GenerateContent` API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt)（`v1beta1`）上，您可以使用長解碼將輸出擴展至最多 1,048,576 個 token（減去您的輸入 token）：Google Gen AI SDK 與 Agent Studio 會自動跨區段處理 `continuation_token`，或者您可以在 Interactions API 上使用 `background=true`，或在自訂的接續迴圈中傳入 `continuation_token`（已知問題：`continuation_token` 僅支援 `v1beta1` API，而 Google Gen AI SDK 預設即使用該版本）。詳情請參閱 [Gemini 4 Carbon
  開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-carbon#long-decodes)。
- **思考等級**：Carbon 支援[思考
  等級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking) `LOW`、`MEDIUM`（`gemini-4-carbon` 的預設值）與 `HIGH`（`gemini-4-carbon-cyber-permissive` 的預設值）。設定 `thinking_budget` 或 `thinking_level="MINIMAL"` 會傳回 HTTP `400` 驗證錯誤。
- **取樣參數**：[取樣
  參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/content-generation-parameters)（`temperature`、`top_p` 與 `top_k`）的自訂值會被忽略。
- **上下文快取**：Carbon 僅支援[隱含
  快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview)（最低 4,096 個 token），且預設啟用持久性快取。不支援明確上下文快取。
- **Office 與 OpenDocument 檔案輸入**：除了 PDF（`application/pdf`）與純文字（`text/plain`）之外，Carbon 還接受 Microsoft Office（`.docx`、`.dotx`、`.doc`、`.pptx`、`.ppt`、`.xlsx`、`.xls`）與 OpenDocument（`.odt`、`.odp`、`.ods`）檔案，可內嵌傳入或來自 Cloud Storage，適用於 [`GenerateContent` API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt) 與 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt)。

> [!NOTE]
> **注意：** 為維持平台的可靠性、容量與安全性，Gemini 4 Carbon 僅在特定區域提供給已驗證的企業客戶。


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/studio/chat?model=gemini-4-carbon)

[部署範例應用程式](https://console.cloud.google.com/agent-platform/studio/chat?suggestedPrompt=How+does+AI+work&deploy=true&model=gemini-4-carbon)
[開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-carbon.md.txt)
[定價](https://cloud.google.com/model-garden/pricing)
注意：「部署範例應用程式」需要一個已啟用計費與 Agent Platform API 的 Google Cloud 專案。

| 模型 ID | `gemini-4-carbon` ||
| 模態 | 文字 輸入與輸出 圖片 僅輸入 音訊 僅輸入 影片 僅輸入 ||
| Token 限制 | 上下文視窗 | 1,048,576 |
| Token 限制 | 輸出 token 上限 | 1,048,576 |
| 功能 | - [思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) 支援 - [系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction.md.txt) 支援 - [結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) 支援 - [上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) 支援隱含上下文快取（記憶體內）、隱含上下文快取（持久性） - [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt) 支援 - [微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt) 不支援 - [代理式影片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt#agentic-video-processing) 支援 ||
| 工具 | - [接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt) 支援 Google Search、Google Maps、Agent Search、Parallel Web Search、Exa Web Search、Web Grounding for Enterprise - [程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt) 支援 - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) 支援 - [URL 上下文](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/url-context.md.txt) 支援 - [電腦使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt) 支援 ||
| API | - [GenerateContent API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt) 支援 - [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 支援 - [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) 不支援 - [Count Tokens API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count.md.txt) 支援 - [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt) 支援 ||
| 使用選項 | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 支援 - [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) 支援 - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) 支援 Standard PayGo（含 Usage Tiers）、Priority PayGo - - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) 支援 - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) 不支援 ||
| 輸入大小限制 | - GenerateContent API：壓縮後 500 MiB - Interactions API：壓縮後 256 MiB（同步或串流）；未壓縮 9.75 MiB（延後處理，即 background 與 store 皆為 true 時） ||
| Interactions API URI 限制 | 在 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 上，每個請求在所有模態合計最多 100 個不同的 Cloud Storage（`gs://`）URI，包括使用 `previous_interaction_id` 從先前輪次帶入的 URI。`generateContent` 支援的 `gs://` URI 數量以各模態的模型項目限制為準（包含純文字檔案時，最多 6,500 個合併的多模態檔案）。 ||
| 技術規格 | **圖片** | - 每個提示詞的圖片數量上限：3,000（圖片與文件合併計算） - 內嵌部分大小上限（GenerateContent API）：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 在主控台直接上傳本機檔案時，每個檔案的大小上限：7 MiB 內嵌（最多 50 MiB 暫存至 Cloud Storage） - 在主控台透過 Google Drive 匯入時，每個檔案的大小上限：7 MB（總計 10 MB） - 預設解析度 token：1,120 - 支援的 MIME 類型：`image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| 技術規格 |
| 技術規格 |
| 技術規格 |
| 技術規格 |
|---|---|---|
| **文字** | - 每個提示詞的檔案數量上限：3,000 份文件（與圖片共用；包含純文字時，檔案總數最多 6,500 個） - 每個檔案的頁數上限：3,000 - 內嵌部分大小上限（GenerateContent API）：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 在主控台直接上傳本機檔案時，每個檔案的大小上限：7 MiB 內嵌（最多 50 MiB 暫存至 Cloud Storage） - 在主控台透過 Google Drive 匯入時，每個檔案的大小上限：7 MB（總計 10 MB） - 預設解析度 token：560 - 掃描 PDF 的 OCR：預設不使用 - 支援的 MIME 類型：`application/pdf`、`text/plain`、`application/msword`、`application/vnd.openxmlformats-officedocument.wordprocessingml.document`、`application/vnd.openxmlformats-officedocument.wordprocessingml.template`、`application/vnd.oasis.opendocument.text`、`application/vnd.ms-powerpoint`、`application/vnd.openxmlformats-officedocument.presentationml.presentation`、`application/vnd.oasis.opendocument.presentation`、`application/vnd.ms-excel`、`application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`、`application/vnd.oasis.opendocument.spreadsheet` |
| **影片** | - 影片長度上限（含音訊）：約 45 分鐘 - 影片長度上限（不含音訊）：約 1 小時 - 每個提示詞的影片數量上限：10 - 內嵌部分大小上限（GenerateContent API）：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 每影格的預設解析度 token：70 - 支援的 MIME 類型：`video/x-flv`、`video/quicktime`、`video/mpeg`、`video/mpegs`、`video/mpg`、`video/mp4`、`video/webm`、`video/wmv`、`video/3gpp` |
| **音訊** | - 每個提示詞的音訊長度上限：約 8.4 小時，或最多 100 萬個 token - 每個提示詞的音訊檔案數量上限：1,000 - 內嵌部分大小上限（GenerateContent API）：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 語音理解用途：音訊摘要、轉錄與翻譯 - 支援的 MIME 類型：`audio/x-aac`、`audio/flac`、`audio/mp3`、`audio/m4a`、`audio/mpeg`、`audio/mpga`、`audio/mp4`、`audio/ogg`、`audio/pcm`、`audio/wav`、`audio/webm` |
| **參數預設值** | - Temperature：1.0（固定；自訂值會被忽略） - topP：0.95（固定；自訂值會被忽略） - topK：64（固定；自訂值會被忽略） - candidateCount：1（固定） |
| **[ML 處理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt)** | - 多區域：`us`、`eu` |
| **[Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt)** | - Global：`global` - 多區域：`us`、`eu` |
| **[Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)** | - Global：`global` - 多區域：`us`、`eu` |
| **[Priority PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt)** | - Global：`global` - 多區域：`us`、`eu` |
| **批次推論** | - 資料落地 - CMEK - VPC-SC - AXT |
| **上下文快取** | - 資料落地 - CMEK - VPC-SC - AXT |
| 詳情請參閱 [Security controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt)。 ||

## Gemini 4 Carbon for cyber

Gemini 4 Carbon for cyber 是
Gemini 4 Carbon 的一個版本，適用於防禦性網路安全使用案例，例如
弱點發現、逆向工程、漏洞利用驗證與修補程式
生成。Gemini 4 Carbon for cyber 是 Google Frontier Cyber
Model，受 [Service Specific
Terms](https://cloud.google.com/terms/service-terms) 第 31 條約束（詳情請參閱[濫用
監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring#google-frontier-models)）。

Gemini 4 Carbon for cyber 已在
Gemini Enterprise Agent Platform 上正式推出，透過許可清單提供存取。如要申請存取權，請聯絡您的 Google
團隊，或透過
[Fairwind Program](https://deepmind.google/fairwind-program/) 申請。先前 Gemini Cyber 模型的存取權（例如
Gemini 4 Argon Cyber Permissive 或 Gemini 3.8 Flash Cyber）
不會自動延續；您必須另外申請。

下表說明 Gemini 4 Carbon for cyber 與
Gemini 4 Carbon 的差異：

|   | Carbon | 4 Carbon for cyber |
|---|---|---|
| 模型 ID | `gemini-4-carbon` | `gemini-4-carbon-cyber-permissive` |
| 存取方式 | 特定區域內已驗證的企業客戶 | 僅限許可清單（[Fairwind Program](https://deepmind.google/fairwind-program/)） |
| 預設思考等級 | `MEDIUM`（支援 `LOW`、`MEDIUM`、`HIGH`） | `HIGH`（支援 `LOW`、`MEDIUM`、`HIGH`） |
| 電腦使用 | 支援 | 不支援 |
| 支援的區域 | `global`、`us`、`eu` | `global`、`us` |
