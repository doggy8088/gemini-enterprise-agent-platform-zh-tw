---
title: "版本說明"
original_title: "Release Notes"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes"
lastmod: "2026-12-03T20:18:59+00:00"
---

本頁記錄 Gemini Enterprise Agent Platform 的正式環境更新。請查看本頁，瞭解新功能或更新功能、錯誤修正、已知問題與已淘汰功能的公告。
您可以在 [Google Cloud](https://docs.cloud.google.com/release-notes.md.txt) 頁面查看所有 Google Cloud 的最新產品更新、在 [Google Cloud 主控台](https://console.cloud.google.com/release-notes)中瀏覽並篩選所有版本說明，或在 [BigQuery](https://console.cloud.google.com/bigquery?p=bigquery-public-data&d=google_cloud_release_notes&t=release_notes&page=table) 中以程式化方式存取版本說明。

如要接收最新的產品更新，請將本頁網址加入您的[摘要閱讀器](https://wikipedia.org/wiki/Comparison_of_feed_aggregators)，或直接加入[摘要網址](https://docs.cloud.google.com/feeds/gemini-enterprise-agent-platform-release-notes.xml)。

## 2026 年 11 月 30 日

安全性 **Agent Studio 中伺服器端請求偽造（SSRF）與混淆代理人的安全更新**

此版本修正了 Agent Studio 中自動產生的 `/api-proxy` 端點的伺服器端請求偽造（SSRF）與混淆代理人漏洞，該端點適用於 2026 年 9 月 2 日之前使用 Agent Studio 中的 App Builder 建立的 Web 應用程式。

如果您在 2026 年 9 月 2 日之前產生或部署了 Web 應用程式，請從 Agent Studio 重新產生並重新部署該應用程式（開啟提示詞並點按**更新應用程式**）。詳情請參閱[快速入門：將您的 Agent Studio 提示詞部署為 Web 應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/deploy-vais-prompt.md.txt)。

## 2026 年 11 月 23 日

功能 **CodeMender 中的 Gemini 4 Neon（預覽版）**

CodeMender 現在支援 Gemini 4 Neon。如要使用，請將 `--model gemini-4-neon` 傳入 `cm find`、`cm verify` 或 `cm fix`。Gemini 3.8 Flash 仍為預設模型。

自 2027 年 1 月 12 日起，Gemini 4 Neon 上的 CodeMender 工作階段也會對快取寫入計費。價格請參閱 [CodeMender 定價](https://cloud.google.com/model-garden/pricing#codemender)。

詳情請參閱[指定模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt#specifying-the-model)。
功能 **Gemini 4 Neon for cyber（GA）**

[Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber)（`gemini-4-neon-cyber-permissive`）已在 Gemini Enterprise Agent Platform 上[正式推出（GA）](https://cloud.google.com/products#product-launch-stages)，適用於透過 [Fairwind Program](https://deepmind.google/fairwind-program/) 許可清單核准的防禦性網路安全工作負載。Gemini 4 Neon for cyber 是 Google Frontier Cyber Model，受 [Service Specific Terms](https://cloud.google.com/terms/service-terms) 第 31 條約束（詳情請參閱[濫用監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt#google-frontier-models)），並支援下列功能與用量選項：

- **功能與端點**：可在 `global` 端點以及 `us` 與 `eu` 多區域，透過 `GenerateContent`、[Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt)（包括 `background=true`）與 OpenAI 相容性 Chat Completions API 使用。共用統一的 1,048,576 token 輸入與輸出上限、長解碼最長可達 1,048,576 個 token（`continuation_token`）、思考層級 `LOW`、`MEDIUM`、`HIGH`（預設值）與 `XHIGH`、自動[隱含上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt)與持久性快取（最低 4,096 個 token）、[電腦使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt)，以及 Microsoft Office 與 OpenDocument 檔案輸入。

- **用量選項與佈建輸送量**：支援附用量層級的 Standard PayGo、Priority PayGo、Off-peak PayGo、批次推論，以及 [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt#google-models)（每 GSU 每秒 345 個 token，最低購買增量為 1 GSU）。自 2027 年 1 月 12 日起，快取寫入預設按標準輸入 token 費率的 1.25 倍計費。

如需模型規格、與 `gemini-4-neon` 的差異與遷移指南，請參閱 [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber) 與 [Gemini 4 Neon 開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-neon.md.txt#migration-guide)。

## 2026 年 11 月 20 日

功能 **Gemini 3.8 Flash 的監督式微調已正式推出**

監督式微調、[持續微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/continuous-tuning.md.txt)與[微調檢查點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/checkpoints.md.txt)已針對 [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)（`gemini-3.8-flash`）[正式推出（GA）](https://cloud.google.com/products#product-launch-stages)。您可以在 `us` 與 `eu` 多區域端點上執行微調工作，並在 `us` 與 `eu` 多區域端點或 `global` 端點上提供微調後的模型。

詳情請參閱[關於 Gemini 模型的監督式微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning.md.txt)與[使用監督式微調微調 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt)。

## 2026 年 11 月 19 日

功能 **CodeMender 中的 Gemini 4 Hydrogen（預覽版）**

CodeMender 現在支援 Gemini 4 Hydrogen。如要使用，請將 `--model gemini-4-hydrogen` 傳入 `cm find`、`cm verify` 或 `cm fix`。Gemini 3.8 Flash 仍為預設模型。

自 2027 年 1 月 12 日起，Gemini 4 Hydrogen 上的 CodeMender 工作階段也會對快取寫入計費。價格請參閱 [CodeMender 定價](https://cloud.google.com/model-garden/pricing#codemender)。

詳情請參閱[指定模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt#specifying-the-model)。
修正 **CodeMender 更新（v0.23.0）**

此版本為 CodeMender 帶來以下更新：

- **錯誤修正**：
  - 修正了 `cm find --diff` 在掃描工作失敗時以代碼 0 結束的問題，確保非零結束代碼能正確傳回 CI 環境，以處理未完成的工作。

詳情請參閱 [CodeMender 文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt)。

## 2026 年 11 月 18 日

功能 **Gemini 4 Neon（GA）**

[Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)（`gemini-4-neon`）已在 Gemini Enterprise Agent Platform 正式推出（GA）。Gemini 4 Neon 是 Google Frontier Model，受 [Service Specific Terms](https://cloud.google.com/terms/service-terms) 第 34 條約束（詳情請參閱[濫用監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt#google-frontier-models)），並以低延遲為代理式企業工作流程提供高效能程式設計、多步驟推理與多模態理解：

- **統一的 1,048,576 token 上限與長解碼**：支援統一的 1,048,576 token 輸入與輸出上限，其中輸出包括思考、函式呼叫與最終回應。單一前景區段可為串流與非串流請求生成最多 65,536 個輸出 token。長解碼（`continuation_token`）可在 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions) 與 `GenerateContent`（`v1beta1`）上，將輸出擴展至最多 1,048,576 個 token（減去輸入 token）。Interactions API 也支援非同步的伺服器代管背景執行（`background=true`）。

- **思考層級（`LOW`、`MEDIUM`、`HIGH` 與 `XHIGH`）**：支援四種[思考層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt)，其中 `HIGH` 為預設值，`XHIGH` 適用於深度推理工作負載。設定 `thinking_budget` 或 `thinking_level="MINIMAL"` 會傳回 HTTP `400` 驗證錯誤。

- **隱含上下文快取與持久性快取**：支援自動[隱含上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt)，並預設啟用持久性快取，適用於 4,096 個 token 以上的共用提示詞前綴（不支援明確上下文快取）。

- **快取寫入控制與定價**：自 2027 年 1 月 12 日起，Gemini 4 Hydrogen 及後續模型支援具 TTL 設定的快取控制功能。您可以透過 TTL 設定選擇要快取的內容，以及快取內容的有效期限。快取寫入預設按標準輸入 token 價格的 1.25 倍計費，保留時間越長費用越高。詳情請參閱 [Gemini 4 定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#gemini-4)。

- **Office 與 OpenDocument 檔案輸入**：支援 Microsoft Office（`.docx`、`.dotx`、`.doc`、`.pptx`、`.ppt`、`.xlsx`、`.xls`）與 OpenDocument（`.odt`、`.odp`、`.ods`）檔案，可內嵌傳入或來自 Cloud Storage（`gs://`），包括多模態 `FunctionResponse` 部分內部。

- **功能、用量選項與端點**：可在 `global` 端點以及 `us` 與 `eu` 多區域，透過 `GenerateContent`、Interactions API 與 OpenAI 相容性 Chat Completions API 使用。支援函式呼叫、程式碼執行、電腦使用、URL 上下文與代理式影片理解。接地選項包括使用 Google 搜尋接地、Google Maps、Enterprise Web Grounding，以及 Parallel 與 Exa Web Search。用量選項包括附用量層級的 Standard PayGo、Priority PayGo、Off-peak PayGo、批次推論，以及 [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt)。

如需模型規格、程式碼範例與從 Gemini 3 模型遷移的指南，請參閱 [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)、[Gemini 4 Neon 開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-neon)與[開始使用 Gemini 4](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-4)。

## 2026 年 11 月 17 日

變更 **AlphaGenome 無需允許清單即可使用**

AlphaGenome（`alphagenome-003` 與 `alphagenome-004`）不再需要專案允許清單。任何 Google Cloud 專案都可從 Model Garden 查看與部署 AlphaGenome，無需提交存取要求。部署需求請參閱 [AlphaGenome](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome.md.txt)。

## 2026 年 11 月 16 日

功能 **自主代理程式排程的 Deferred 層級已正式推出**

自主代理程式排程（即 *deferred 層級*）已進入 [正式推出（GA）](https://cloud.google.com/products#product-launch-stages) 階段，除了 [Gemini Deep Research Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/use-deep-research.md.txt) 之外，現在也支援 [Agent Development Kit（ADK）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/adk) 代理程式（`google-adk` v2.10.0 以上版本）。在設定了 `use_interactions_api=True` 的模型上，將 `ServiceTier.DEFERRED` 傳入 `RunConfig`，即可在離峰時段排入可容忍延遲的代理程式工作負載，並在 Agent Runtime、Cloud Run 與 Google Kubernetes Engine（GKE）上享有模型推論價格 50% 折扣。

如需更多資訊，請參閱 ADK 文件中的[自主代理程式排程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/efficiency/autonomous-scheduling.md.txt)與 [Deferred 排程](https://adk.dev/agents/models/google-gemini/deferred-schedule/)。
功能 **Interactions API 非同步模型呼叫的 Deferred 層級**

[Deferred 層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt)（`service_tier="deferred"`）已在 Gemini Enterprise Agent Platform [正式推出（GA）](https://cloud.google.com/products#product-launch-stages)。您可以在全域 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 端點上，為自訂與第三方代理程式執行非同步 Gemini 模型呼叫。

Deferred 層級包含以下功能：

- **折扣 token 價格**：Deferred 模型呼叫的費用比 Standard PayGo 費率優惠 50%，且 deferred 請求不會回退至 Standard PayGo。計費詳情請參閱[定價與計費](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt#pricing)。
- **24 小時目標與 7 天狀態保留**：排入請求（`background=true`、`store=true`），以 24 小時完成為目標。Interactions 會在伺服器端保留狀態 7 天，以支援 `previous_interaction_id` 串連。Deferred 模型呼叫使用 Flex PayGo 的各基礎模型請求配額。
- **Google Gen AI SDK 與 REST 支援**：使用 REST 或 Python 與 Node.js 版 Google Gen AI SDK 建立、輪詢、串流與取消 deferred 呼叫。如要在 Deferred 層級排程 Agent Development Kit（ADK）代理程式，請參閱[自主代理程式排程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/efficiency/autonomous-scheduling.md.txt)。
- **支援 Gemini 4 與 Gemini 3 模型**：在 `global` 端點上支援 `gemini-4-carbon`、`gemini-4-argon`、`gemini-3.8-flash`、`gemini-3.7-flash`、`gemini-3.6-flash`、`gemini-3.5-flash`、`gemini-3.5-flash-lite`、`gemini-3.1-flash-lite` 與 `gemini-3.1-pro-preview`。具備允許清單存取權的專案也可執行 `gemini-4-carbon-cyber-permissive` 與 `gemini-4-argon-cyber-permissive`。

如需更多資訊，請參閱[使用 Deferred 層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt)與 [Interactions API 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt)。
功能 **DeepSeek-V4.1-Flash-1017 已進入公開預覽**

DeepSeek 的 DeepSeek-V4.1-Flash-1017 已在 Model Garden 中以全代管模型（MaaS）形式提供。這是 DeepSeek-V4.1-Flash 的更新版本，推理、程式設計、代理式與視覺效能均有提升。該模型接受文字與圖片輸入，支援高達 1M token 的上下文視窗。

如需更多資訊，請參閱 [DeepSeek-V4.1-Flash-1017](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/deepseek/deepseek-v41-flash-1017.md.txt)。
修正 **CodeMender 更新（v0.22.0）**

此版本為 CodeMender 帶來以下更新：

- **執行時間上限**：為 `cm find`、`cm fix`、`cm verify` 與 `cm session resume` 新增 `--duration` 旗標（別名 `--timeout`）。您也可以使用 `CM_DURATION` 環境變數設定上限。達到上限時，CodeMender 會停止執行、回報目前已找到的結果，並以代碼 `50` 結束。在 `cm find --diff` 上，`--fail-on` 閘門會先行評估，因此阻擋性的發現項目仍會以代碼 `1` 結束。
- **CSV 匯出與匯入**：`cm find` 與 `cm report` 現在支援 `--format csv` 與 `.csv` 輸出檔案，`cm report import` 也接受 CSV 檔案。
- **結束代碼**：`cm` 現在對一般失敗，以及被提示詞注入篩選器停止的工作階段，以代碼 `2` 結束。代碼 `1` 保留給 CI 閘門失敗。
- **錯誤修正**：
  - 修正檔案探索的問題：註解或字串若符合測試模式或產生程式碼標記，會導致原始檔案被 `cm find` 略過。
  - `cm report import` 在多次匯入同一份報告時，不再建立重複的發現項目。
  - `cm` 不再將應用程式預設憑證（ADC）token 傳送至 `googleapis.com` 以外的端點。
  - 當指令在 OS 沙箱外執行時（例如使用 `--sandbox=false`），`cm` 現在會發出警告。
  - 沙箱會封鎖以雜湊為基礎的 Python 位元組碼（`.pyc`）檔案，並移除工作階段期間建立的位元組碼。
  - `cm` 會在顯示不受信任的文字之前，移除其中的雙向文字控制字元與不可見字元。

如需更多資訊，請參閱 [CodeMender 文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt)。

## 2026 年 11 月 13 日

功能 **Gemini 3.8 TTS 模型的聲音重混（預覽版）**

[聲音重混](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-remixing)已針對 [Gemini 3.8 Flash TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts.md.txt) 與 [Gemini 3.8 Flash-Lite TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts) 以[預覽版](https://cloud.google.com/products#product-launch-stages)提供。聲音重混會根據現有的預建、Extended Voice Library、設計或重混聲音，建立新的自訂聲音。您可以提供自然語言描述，說明要進行的變更，例如不同的年齡、音調、活力或口音。如要重混聲音，請在 Voices API `create` 請求中設定 `prompted.base_voice`。

詳情請參閱[使用聲音重混建立自訂聲音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-remixing)。

## 2026 年 11 月 12 日

功能 **Agent Gateway for GKE 預覽版**

Agent Gateway for GKE 現已為 GKE 1.37.2-gke.1042000 以上版本的叢集提供預覽版。（此 GKE 版本目前可透過 Rapid 頻道取得，其他頻道也將陸續提供。）

Agent Gateway for GKE 是 Gemini 平台的重要一環，提供集中式管理層，控制流向、來自與介於 GKE 上代理程式之間的流量。Agent Gateway for GKE 支援以下區域：

- `europe-west1`
- `us-central1`

詳情請參閱 [Agent Gateway for GKE 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/gke-overview)。
功能 **Gemini 4 Hydrogen（GA）**

[Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt)（`gemini-4-hydrogen`）已在 Gemini Enterprise Agent Platform 正式推出（GA）。Gemini 4 Hydrogen 專為日常程式設計與代理式工作流程、多模態分析及工具使用的速度與效率而打造：

- **統一的 1,048,576 token 上限與長解碼**：支援統一的 1,048,576 token 輸入與輸出上限（輸出包括思考、函式呼叫與最終回應）。單一前景區段可產生高達 65,536 個輸出 token（串流或非串流），並可在 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 與 `GenerateContent` API（`v1beta1`）上使用長解碼（`continuation_token`）擴展至高達 1,048,576 token（扣除輸入 token），包括 Interactions API 上由伺服器管理的非同步背景執行（`background=true`）。

- **思考層級（`LOW`、`MEDIUM`、`HIGH` 與 `XHIGH`）**：支援四種[思考層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt)，預設為 `HIGH`，`XHIGH` 適用於深度推理工作負載。設定 `thinking_budget` 或 `thinking_level="MINIMAL"` 會傳回 HTTP `400` 驗證錯誤。

- **隱含上下文快取與持久快取**：支援自動[隱含上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt)，並預設啟用持久快取，適用於 4,096 token 以上的共用提示詞前綴（不支援明確上下文快取）。

- **快取寫入控制與定價**：自 2027 年 1 月 12 日起，Gemini 4 Hydrogen 及後續模型支援具 TTL 設定的快取控制功能。您可以透過 TTL 設定選擇要快取的內容，以及快取內容的有效期限。快取寫入預設按標準輸入 token 價格的 1.25 倍計費，保留時間越長費用越高。詳情請參閱[定價](https://cloud.google.com/model-garden/pricing#gemini-4)。

- **Office 與 OpenDocument 檔案輸入**：支援 Microsoft Office（`.docx`、`.dotx`、`.doc`、`.pptx`、`.ppt`、`.xlsx`、`.xls`）與 OpenDocument（`.odt`、`.odp`、`.ods`）檔案，可內嵌提供或來自 Cloud Storage（`gs://`），包括多模態 `FunctionResponse` 部分內。

- **功能、用量選項與端點**：支援 `GenerateContent` API、Interactions API、OpenAI 相容性 Chat Completions API、函式呼叫、程式碼執行、電腦使用、URL 上下文、使用 Google 搜尋接地、Google Maps、Enterprise Web Grounding、Parallel 與 Exa Web Search、代理式影片理解、附用量層級的 Standard PayGo、Priority PayGo、批次推論，以及在 `global` 端點與 `us`、`eu` 多區域的 [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt)（每 GSU 每秒 685 token）。

實作規則、長解碼範例，以及從 Gemini 3.8 Flash 遷移的指南，請參閱 [Gemini 4 Hydrogen 開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-hydrogen.md.txt)與[開始使用 Gemini 4](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-4.md.txt)。

## 2026 年 11 月 11 日

功能 **濫用監控的最終使用者安全性識別碼標籤**

最終使用者 `safety_identifier` 請求標籤已為 Gemini（`generateContent` 與 `streamGenerateContent`）與 Veo（`predictLongRunning`）API 呼叫[正式推出（GA）](https://cloud.google.com/products#product-launch-stages)。API 經銷商與多租戶應用程式可以在 `labels` 中傳入匿名化的個別使用者 ID，將政策違規歸因於個別最終使用者。精準歸因有助於避免對整個 Google Cloud 專案採取強制措施。

格式要求與程式碼範例請參閱[在 API 呼叫中傳入最終使用者安全性識別碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt#pass-safety-identifier)。
修正 **CodeMender 更新（v0.21.0）**

此版本為 CodeMender 帶來以下更新：

- **沙箱化建置指令與修補更新**：啟用沙箱時，`cm build` 與 `cm fix` 的建置驗證現在會在沙箱內執行 `build.command`，且 `cm fix` 會在建置驗證完成後更新儲存的修補差異。
- **唯讀主機工具鏈與隔離快取**：沙箱化的 `cm build`、`cm fix` 與 `cm verify` 執行現在會以唯讀方式掛載主機工具鏈與套件管理員目錄，並將支援的編譯器與套件快取重新導向至工作階段範圍的暫存目錄。
- **指令環境隔離**：在指令與建置執行期間停用存放庫 Git 鉤子、隔離主機 Git 設定，並忽略存放庫 Python 位元組碼快取（`__pycache__`）。
- **錯誤修正**：
  - 為無聲的進行中回合新增 30 分鐘逾時，讓停滯的工作階段能取消並順利復原。
  - 在重現器發生錯誤時保留概念驗證執行輸出，保留 stdout 與 stderr 以協助診斷建置失敗、逾時與設定問題。
  - 修正修補產生在執行中途沙箱失敗時失敗的問題，改為自動以新的沙箱環境重試。

如需更多資訊，請參閱 [CodeMender 文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt)。
功能 **CodeMender 中的 Gemini 4 Carbon（預覽版）**

CodeMender 現在支援 Gemini 4 Carbon。使用方式是將 `--model gemini-4-carbon` 傳入 `cm find`、`cm verify` 或 `cm fix`。Gemini 3.8 Flash 仍是預設模型。

如需更多資訊，請參閱[指定模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt#specifying-the-model)。
功能 **以 Agent Gateway for cross-cloud 在任何符合 CNCF 標準的 Kubernetes 叢集上治理代理程式（有限預覽）**

[Agent Gateway for cross-cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/overview.md.txt) 已進入[有限預覽](https://cloud.google.com/products#product-launch-stages)。它將 Agent Platform 治理擴展至在 Google Cloud 之外、符合 Cloud Native Computing Foundation（CNCF）標準的 Kubernetes 叢集上執行的代理程式，例如 Amazon Elastic Kubernetes Service（Amazon EKS）、Azure Kubernetes Service（AKS）、Red Hat OpenShift 與裸機叢集。您的代理程式維持在原地執行，但您可以從單一位置治理它們：為每個代理程式賦予可驗證的身分、在 Agent Registry 中註冊代理程式與 MCP 伺服器，並使用現有的服務網格或網路堆疊，將其 LLM、MCP 與 A2A 流量路由至本機 Agent Gateway 代理伺服器。這些代理伺服器會執行存取與 Model Armor 安全性政策，並將存取記錄與代理程式追蹤傳送至 Cloud Logging 與 Cloud Trace。

Agent Gateway for cross-cloud 在有限預覽期間免費提供。與其搭配設定的其他產品（例如 Model Armor、Cloud Logging 與 Cloud Trace）按標準費率計費。如要申請存取權，請填寫[存取申請表單](https://docs.google.com/forms/d/e/1FAIpQLSeUpnNRtYQjLRblii-KoUbJJ7DjEV6fvQAfO21IAXgVSqFjpw/viewform)。

如需更多資訊，請參閱[設定 Agent Gateway for cross-cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt)。

## 2026 年 11 月 10 日

功能 **語意治理政策的跨專案治理**

您可以在多專案（hub-and-spoke）架構中使用語意治理政策，集中治理部署在多個 Google Cloud 專案中的代理程式。當您以 `AGENT_MANAGEMENT` 功能設定 Resource Manager 管理邊界時，中央管理專案中的 Agent Registry 會自動探索所有成員專案中的代理程式，並保留其執行階段身分。接著，您可以在管理專案中佈建單一 Agent Gateway 與語意治理政策引擎，為成員專案的代理程式撰寫並執行政策。

如需更多資訊，請參閱[跨多個專案治理代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#cross-project-governance)與[跨專案邊界](https://docs.cloud.google.com/agent-registry/boundaries-and-topology.md.txt)。
功能 **Provisioned Throughput 支援更詳細的訂單狀態**

Provisioned Throughput 在 Google Cloud 主控台中支援更精細的訂單狀態，已[正式推出（GA）](https://cloud.google.com/products#product-launch-stages)。除了 `Pending review`、`Approved`、`Active` 與 `Expired` 之外，您還可以追蹤 `Declined`、`Cancelled` 與 `Terminated` 等訂單生命週期狀態。如需更多資訊，請參閱[查看訂單狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput.md.txt#check-order-status)。
修正 **CodeMender 更新（v0.20.0）**

此版本為 CodeMender 帶來以下更新：

- **錯誤修正**：
  - 修正大型存放庫，以及行尾混用 LF 與 CRLF 的專案在驗證期間套用修補失敗的問題。
  - 修正掃描錯誤處理：掃描無法讀取的目錄時，現在會正確呈現權限遭拒錯誤，而非回報零個發現項目。

如需更多資訊，請參閱 [CodeMender 文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt)。
功能 **Gemini 4 Carbon 與 Gemini 4 Carbon for cyber（GA）**

[Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt)（`gemini-4-carbon`）與 [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber)（`gemini-4-carbon-cyber-permissive`）已[正式推出（GA）](https://cloud.google.com/products#product-launch-stages)。Gemini 4 Carbon 是 Google 針對程式設計、金融、法律、網路安全與科學等複雜真實任務的前沿模型，具備統一的 1,048,576 token 輸入與輸出上限、使用 `continuation_token` 高達 1,048,576 token 的長解碼、可設定的思考層級（`LOW`、`MEDIUM` 與 `HIGH`）、含持久快取的隱含上下文快取、Microsoft Office 與 OpenDocument 檔案輸入，以及 [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt#google-models) 支援。Gemini 4 Carbon for cyber 是防禦性網路安全變體，需透過 [Fairwind Program](https://deepmind.google/fairwind-program/) 允許清單才能使用。

## 2026 年 11 月 9 日

功能 **Gemini 3.8 Flash 在加拿大與日本的區域支援**

[Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)（`gemini-3.8-flash`）已在加拿大（`northamerica-northeast1`）與日本（`asia-northeast1`）[正式推出（GA）](https://cloud.google.com/products#product-launch-stages)。在 Gemini Enterprise Agent Platform 上，這兩個區域都支援區域端點、區域內 ML 處理以符合資料落地要求，以及 Provisioned Throughput。

如需更多資訊，請參閱[部署與端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations)與[資料落地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency)。
功能 **Anthropic Claude 模型的快速模式已正式推出**

受支援的 Anthropic Claude 模型[快速模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fast-mode.md.txt)已[正式推出（GA）](https://cloud.google.com/products#product-launch-stages)，首先推出的是 [Claude Fable 5.2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fable-5-2.md.txt)（`claude-fable-5-2`）。您可以在線上隨用隨付預測請求中設定 `"speed": "fast"`，為對延遲敏感的代理式工作流程加速輸出 token 產生。

如需更多資訊，請參閱[Anthropic Claude 模型的快速模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fast-mode.md.txt)。
功能 **Anthropic 的 Claude Fable 5.2**

[Claude Fable 5.2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fable-5-2.md.txt)（`claude-fable-5-2`）已在 Model Garden [正式推出（GA）](https://cloud.google.com/products#product-launch-stages)，包括支援[快速模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fast-mode.md.txt)（`"speed": "fast"`）。
功能 **Meta Muse 模型預覽版**

[Meta 的 Muse Wonder](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta/muse-wonder-1-0.md.txt)（`meta/muse-wonder-1.0`）、[Meta 的 Muse Ember](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta/muse-ember-1-0.md.txt)（`meta/muse-ember-1.0`）與 [Meta 的 Muse Spark 1.3](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta/muse-spark-1-3.md.txt)（`meta/muse-spark-1.3`）已提供[預覽版](https://cloud.google.com/products#product-launch-stages)。它們透過與 OpenAI 相容的 Responses API 在全域端點上提供服務。三個模型都接受文字與圖片輸入，支援推理、函式呼叫、結構化輸出與 1M token 上下文視窗。

如需更多資訊，請參閱 [Meta 的 Muse 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta.md.txt)。

## 2026 年 11 月 6 日

功能 **Google Cloud 主控台中的專屬 Memory Bank 功能**

您現在可以從 Google Cloud 主控台的專屬 **Memory Bank** 頁面建立、設定與檢查 Agent Platform Memory Bank 執行個體，並使用更新後的記憶體管理控制項管理 Agent Runtime 中已部署的代理程式：

- **Memory Bank 清單與建立**：在 **Memory Bank** 頁面（與 **Deployments** 頁面上的已部署代理程式分開）查看與管理獨立的記憶庫，編輯基本資訊或標籤、刪除執行個體，並按一下 **Create memory bank**，以預設記憶體設定及 Google 代管或 Cloud KMS 加密建立執行個體。
- **記憶檢查與篩選**：在 **Memories** 分頁中，在 **Unstructured** 與 **Structured** 檢視之間切換，以 `key:value` 範圍配對或範圍標籤篩選記憶，編輯或刪除非結構化記憶，在 **Memory details** 面板中檢查結構化記憶設定檔與底層事實，並選取 **View revisions** 檢查修訂記錄。
- **執行個體與結構定義設定**：在 **Configuration** 分頁中，查看與編輯 **Details**、**Generation**（記憶擷取開關、觀點，以及受管理或自訂主題）、**Retrieval**（嵌入模型，可在儲存第一筆記憶前設定）與 **Retention**（到期與修訂記錄 TTL），或按一下 **Schemas** 新增與編輯設定檔結構定義。
- **代理程式整合程式碼片段**：按一下 **Link to an agent**，取得安裝指令與預先填入內容的 Python 程式碼（已填入您的專案、區域與記憶庫 ID），用於與 Agent Development Kit（ADK）連接或擷取記憶。
- **Agent Runtime 記憶更新**：在 **Deployments** 頁面上，已部署代理程式的 **Memories** 分頁包含 `key:value` 範圍篩選與 **View revisions**，以及 **Memory bank** 區段下 **Service configuration** 中的 **Generation**、**Retrieval** 與 **Retention** 設定控制項。

如需更多資訊，請參閱[設定 Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup)、[擷取記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories)、[記憶設定檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/profiles)與[記憶修訂](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/revisions)。

## 2026 年 11 月 5 日

功能 **Gemini Omni 1.2 Flash**

[Gemini Omni 1.2 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt)（`gemini-omni-1.2-flash`）已[正式推出（GA）](https://cloud.google.com/products#product-launch-stages)。Gemini Omni 1.2 Flash 是全模態基礎模型，可處理文字、圖片與影片輸入，透過 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 產生文字與附同步音訊的高畫質影片。

Gemini Omni 1.2 Flash 帶來以下功能：

- **獨立影片放大**：使用 `task: "upscale"`，將先前產生的影片從 360p 放大至 720p 或 1080p，從 720p 放大至 1080p 或 4K。請參閱[放大影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/upscale-videos.md.txt)。

- **延長影片產生與編輯時長**：在文字轉影片、圖片轉影片、參考轉影片與影片編輯工作中，產生或編輯長達 15 秒的影片（首尾影格插值與影片延展最長 10 秒）。

- **參考導引的影片編輯與延展**：編輯或延展影片時，可連同輸入影片提供最多 2 張參考圖片。請參閱[編輯影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/edit-videos.md.txt)與[延展影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/extend-videos.md.txt)。

- **確定性產生與計費標籤**：指定 `seed` 以獲得可重現的影片輸出，並為 Interactions API 請求附加自訂 `labels`。

- **Standard PayGo 與 Provisioned Throughput**：可透過 [Standard 隨用隨付（PayGo）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt) 與 [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/gemini-omni-models.md.txt) 使用（每 GSU 每秒 685 token）。

功能 **Gemini 4 Argon 的 Interactions API 長解碼**

[Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt)（`v1beta1`）上高達 1,048,576 token（扣除輸入 token）的長解碼，已為 [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt)（`gemini-4-argon` 與 `gemini-4-argon-cyber-permissive`）[正式推出（GA）](https://cloud.google.com/products#product-launch-stages)。您可以使用 Google Gen AI SDK 中的自動接續（Python `google-genai >= 2.34.0`、JavaScript/TypeScript `@google/genai >= 2.32.0`、Go `>= 1.77.0`、Java `>= 1.80.0`）、伺服器管理的背景執行（`background=true`），或自訂的已儲存（`store=true`）與無狀態（`store=false`）`continuation_token` 迴圈，將單輪輸出擴展至超過每區段上限（串流 65,536 或非串流 32,768 token）。

程式碼範例、接續選項與實作規則，請參閱 [Gemini 4 Argon 開發人員指南中的長解碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-argon.md.txt#long-decodes)。
修正 **CodeMender 更新（v0.18.0）**

此版本為 CodeMender 帶來以下更新：

- **驗證工具回合防護**：為 `cm verify` 工作階段新增探索性工具回合上限，避免無限制的指令執行迴圈。
- **更新提示中的版本說明連結**：當 CodeMender 提示更新至較新的 CLI 版本時，新增 DevSite 版本說明的直接連結。
- **Agent IAM 診斷指南**：為服務帳戶與 CI/CD 環境，在 CLI 設定與錯誤訊息中新增可執行的 `roles/aiplatform.agentsUser` IAM 繫結指令。
- **錯誤修正**：
  - 提升代理程式工作階段的可靠性，包括驗證與已恢復的工作階段。
  - 提升跨 shell 環境的相容性。
  - 改善互動式啟用期間的登入流程。
  - 改善服務暫時無法使用時的錯誤回報。
  - 包括安全性與穩定性改善。

如需更多資訊，請參閱 [CodeMender 文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt)。

## 2026 年 11 月 4 日

功能 **Provisioned Throughput 支援監督式微調模型（GA）**

Provisioned Throughput [對監督式微調模型的支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt#supervised-fine-tuned-model-support)已[正式推出](https://cloud.google.com/products#product-launch-stages)。微調模型推論的消耗率可包含與該模型微調推論價格溢價成正比的溢價。
功能 **AlphaGenome gRPC 與統一 HTTP 服務支援**

AlphaGenome（`alphagenome-004`）現在在 Gemini Enterprise Agent Platform 上支援統一的 HTTP/2 gRPC 串流與分塊二進位 protobuf HTTP 串流：

- 在共用端點上透過 gRPC 直接串流壓縮的二進位張量區塊（連接埠 `8081` 上的 `PredictionService.StreamDirectRawPredict`），並在專屬端點上透過 HTTP 串流分塊二進位 protobuf 載荷（連接埠 `8080` 上的 `streamRawPredict`），涵蓋全部七個 `DnaModelService` 方法（`predict_sequence`、`predict_interval`、`predict_variant`、`score_variant`、`score_interval`、`score_ism_variants` 與 `output_metadata`）與 11 種基因體模態，降低 1 MB 軌道預測的延遲。
- 支援電腦模擬飽和突變生成的並行多變體評估（`score_ism_variants`），不會發生 HTTP 閘道逾時。
- 透過統一的 `alphagenome_cloud_sdk` Python SDK，在 gRPC 與 HTTP 用戶端上支援模型折疊選擇（`ALL_FOLDS`、`FOLD_0`、`FOLD_1`、`FOLD_2` 與 `FOLD_3`）。
- 在 Model Garden 中保留 `alphagenome-003`，以向後相容既有的舊版 HTTP 部署。

如需更多資訊，請參閱 [AlphaGenome 文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome.md.txt)。

## 2026 年 11 月 2 日

功能 **在全域端點上提供微調過的 Gemini 3.x 模型**

在 `global` 端點上提供微調過的 Gemini 3.x 模型已[正式推出（GA）](https://cloud.google.com/products#product-launch-stages)。您可以使用 Model Registry 的 `models:copy` API 將微調過的 Gemini 3.x 模型複製到 `global` 區域，將其部署至全域服務端點，並將推論請求直接傳送至 `aiplatform.googleapis.com`。

如需更多資訊，請參閱[關於 Gemini 模型的監督式微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning.md.txt)與[使用監督式微調微調 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt#copy-tuned-model)。

## 2026 年 10 月 30 日

功能 **電腦使用工具已正式推出**

[電腦使用工具](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/computer-use)已[正式推出（GA）](https://cloud.google.com/products#product-launch-stages)。此版本帶來全面的人在迴路（HITL）安全治理，讓開發人員可以選擇性設定或覆寫特定確認政策（例如金融交易或資料修改），同時讓管理員能使用 `configurableComputerUseToolSafetyPolicies` 限制，強制實施全組織的防護措施。

功能 **推論請求中繼資料記錄（GA）**

推論請求中繼資料記錄已正式推出。Gemini Enterprise Agent Platform 可為您的專案所服務的每個推論請求寫入一筆 Cloud Logging 條目。每筆條目記錄模型、區域、用量選項、token 數量、Provisioned Throughput 用量、延遲與錯誤代碼。條目僅記錄中繼資料，絕不包含提示詞或回應。記錄功能支援使用 `generateContent` 與 `streamGenerateContent` 的 Gemini 模型，以及使用 `rawPredict` 與 `streamRawPredict` 的 Claude 模型。

您可以在 Google Cloud 主控台、Provisioned Throughput 頁面或使用 REST API 開啟記錄功能。在主控台開啟記錄也會開啟詳細指標，以一秒解析度繪製 Provisioned Throughput 流量圖。開啟記錄後，模型可觀測性儀表板會為隨用隨付流量的圖表新增 1 秒解析度選項。如要將用量歸因於某個團隊、應用程式或租戶，請在請求標頭加上 `x-goog-agent-platform-observability-label-` 前綴，並在 Observability Analytics 中使用 SQL 查詢這些條目。

如需更多資訊，請參閱[記錄推論請求中繼資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging)。
## 2026 年 10 月 28 日

變更 **Gemini Enterprise 應用程式使用單一區域 Agent Registry 執行個體**

對於 Gemini Enterprise 應用程式，建議將每個 Agent Gateway 關聯至與閘道位於相同專案與區域的單一區域 Agent Registry 執行個體。`global` 與 `us` 應用程式請使用 `us-central1` 登錄庫，`eu` 應用程式請使用 `europe-west1` 登錄庫。

本說明更新了 [2026 年 9 月 9 日](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes#September_09_2026) 的條目。如需更多資訊，請參閱[註冊您的代理程式與目的地資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway#agent-registry)。
修正 **CodeMender 更新（v0.17.0）**

此版本為 CodeMender 帶來以下更新：

- **支援套件診斷**：推出 `cm support-bundle`，將環境中繼資料、設定政策、健康報告與工作階段記錄收集至壓縮封存檔，簡化疑難排解。
- **純文字輸出模式**：新增持久性 `--plain` 旗標（可透過 `CM_PLAIN` 環境變數或 `config.yaml` 中的 `output.plain` 設定），抑制裝飾性表情符號、ANSI 轉義序列與 Unicode 邊框，以相容螢幕閱讀器與 CI/CD 記錄管線。
- **設定失敗專屬結束代碼**：為設定與驗證失敗指派不同的結束代碼（例如憑證問題為代碼 10），避免 CI/CD 管線將環境設定問題與安全發現項目混淆。
- **量身訂做的 CI/CD 憑證指南**：在 GitHub Actions、GitLab CI、Buildkite 與 Jenkins 等自動化 CI/CD 系統中執行時，提供針對環境的驗證指南，而非互動式登入提示。
- **單行 JSONL 統計**：為 `cm stats` 新增 `--jsonl` 旗標，輸出附模型與團隊歸因的單行 JSON 記錄，與 Cloud Logging 及記錄彙總管線無縫整合。
- **精細的沙箱與政策旗標**：以正交旗標（`--sandbox=false`）與可設定的指令政策，取代功能過載的 `--unrestricted` 旗標，將容器沙箱與執行安全控制分離。
- **沙箱設定保護**：在 `cm fix` 與 `cm verify` 期間，於可寫入的執行沙箱內以唯讀方式掛載 `.git/hooks`、`.git/config` 與 `.codemender`，防止存放庫安全性政策遭到修改。
- **錯誤修正**：
  - 當指令在停用沙箱隔離且略過互動核准的情況下執行時，新增安全警告。
  - 在主機探索與修復檔案操作中強制執行 `allowedRoots` 路徑邊界，防止透過懸空符號連結進行遍歷。
  - 在 `cm fix` 期間向修復代理程式提供確切的發現項目行範圍，消除手動掃描檔案的額外負擔。
  - 更新 `cm report import`，將沒有位置資料的發現項目正確視為檔案層級發現項目，而非預設為第一行。
  - 確保 `cm session cancel` 將請求路由至工作階段的原始區域，不受本機環境覆寫影響。
  - 修正 `cm verify` 中的發現項目狀態追蹤，讓不可利用的判定更新本機狀態資料庫，而非讓發現項目保持未結案。

如需更多資訊，請參閱 [CodeMender 文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt)。

## 2026 年 10 月 27 日

功能 **Gemini Robotics ER 2（預覽版）**

[Gemini Robotics ER 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er.md.txt)（[`gemini-robotics-er-2-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2.md.txt)）已提供[預覽版](https://cloud.google.com/products#product-launch-stages)。Gemini Robotics ER 2 是以 Gemini 3.5 Flash 為基礎、為機器人應用打造的具身推理視覺語言模型，包括[空間推理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/spatial.md.txt)、[代理式程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/agentic.md.txt)、[任務協調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/orchestration.md.txt)與[影片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/video-understanding.md.txt)。
功能 **xAI 的 Grok 4.7 已正式推出**

[Grok 4.7](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/grok/grok-4-7.md.txt) 現已在全域端點與美國多區域端點上[正式推出（GA）](https://cloud.google.com/products#product-launch-stages)，可用於正式環境。

## 2026 年 10 月 26 日

功能 **控制語意治理政策的使用者意圖比對**

您現在可以透過在授權擴充功能中繼資料上設定 `sgpUserIntentMatching` 鍵，開啟或關閉語意治理政策的使用者意圖比對。使用者意圖比對預設為開啟；將該鍵設為 `DISABLED` 即可關閉。關閉後，對間接提示詞注入的防護會降低。設定該鍵後，政策評估記錄會在 `sgpUserIntentMatchingMode` 欄位中回報每次評估使用的模式。

如需更多資訊，請參閱[控制使用者意圖比對](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#control-intent-matching)。
功能 **Gemini 圖片生成模型的 Cloud Storage 輸出支援**

[Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt)（`gemini-nano-banana-2.1`）、[Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt)（`gemini-3.1-flash-image`）、[Gemini 3.1 Flash-Lite Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt)（`gemini-3.1-flash-lite-image`）與 [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt)（`gemini-3-pro-image`）的直接 Cloud Storage 輸出持久化已[正式推出（GA）](https://cloud.google.com/products#product-launch-stages)。您可以在 `generateContent` 與 `streamGenerateContent` 請求中設定 `outputConfig.outputUriPrefix`，並將 `generationConfig.responseFormat[].image.delivery` 設為 `"URI"`，把產生與編輯的圖片直接寫入 Cloud Storage 值區，並在 `fileData.fileUri` 中收到物件 URI，而非內嵌位元組。如需更多資訊，請參閱[將產生的圖片儲存至 Cloud Storage](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation.md.txt#save-generated-images-cloud-storage)。
功能 **Gemini 3.8 Flash TTS 與 Gemini 3.8 Flash-Lite TTS 已正式推出（GA）**

[Gemini 3.8 Flash TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts.md.txt)與 [Gemini 3.8 Flash-Lite TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts) 已在 `global` 位置與 `us`、`eu` 多區域[正式推出（GA）](https://cloud.google.com/products#product-launch-stages)。這些模型支援結構化的說話者與風格中繼資料、內嵌聲音標記、多說話者對話與串流。[聲音設計](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design)與[聲音複製](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-replication)功能仍維持預覽版。

如需更多資訊，請參閱[使用 Gemini TTS 產生語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview)。
功能 **語意治理政策支援更多模型供應商**

語意治理政策現在會評估使用 Gemini 以外供應商模型的代理程式所發出的工具呼叫。政策引擎會讀取每個供應商的請求與回應格式，因此無論您的代理程式使用哪個模型，相同的政策都適用。支援的 API 包括 Gemini Developer API 與 Gemini Enterprise Agent Platform 上的 Gemini 模型、Anthropic Messages API、Gemini Enterprise Agent Platform 上的 Claude 模型、OpenAI Chat Completions API、Mistral AI API、Gemini Enterprise Agent Platform 上與 OpenAI 相容的端點（包括 Llama 模型），以及 vLLM 等自行代管的 OpenAI 相容伺服器。不支援串流的模型回應。

如要治理這些供應商，請更新授權政策的 `when` 條件，使其符合每個供應商的請求路徑。更新後的條件也會比對包含查詢字串的請求。

如需更多資訊，請參閱[支援的模型供應商](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview.md.txt#supported-providers)與[將政策引擎連接至 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#connect-policy-engine)。

## 2026 年 10 月 21 日

修正 **CodeMender 更新（v0.16.0）**

此版本為 CodeMender 帶來以下更新：

- **預設深度掃描（`cm find`）**：`cm find` 現在預設執行並行的逐檔深度掃描（`--deep`），在各存放庫中提高漏洞召回率。如要改為執行單一工作階段快速掃描，請傳入 `--quick` 旗標（`cm find --quick`）。`cm stats` 現在依模式（`--deep`、`--quick` 與 `--diff`）細分掃描用量。
- **預檢健康檢查（`cm health`）**：新增 `cm health` 指令（附 `--json`、`--strict` 與 `--timeout` 旗標），在執行掃描前驗證憑證、設定、端點可達性與專案授權。
- **擴充檔案探索**：`cm find` 現在會掃描 `.hh`、`.hxx`、`.inl` 與 `.ipp` C++ 標頭、附支援語言 shebang（`python`、`node`、`ruby` 與 `php`）的無副檔名指令碼、巢狀的 `build/`、`target/`、`obj/` 與 `bin/` 原始目錄，以及 `spec/`、`locale/` 與 `i18n/` 下的正式環境程式碼。
- **錯誤修正**：
  - 將 `cm verify` 的檔案寫入限制在專案根目錄內的 `.exploit/`，並在還原工作區時略過遺失或超出範圍的工作階段構件。
  - 將單輪檔案讀取上限設為 256 KiB 並提供分頁提示，限制大型檔案的統一差異產生，並將 `run_command` 的預設與最大逾時提高至 120 秒與 300 秒。
  - 修正沙箱化工作階段無法將工具呼叫條目寫入 `~/.codemender/audit.log` 的問題。
  - 更新多檔案 `--deep` 與 `--diff` 掃描：當一或多個檔案掃描失敗時，回報 `INCOMPLETE` 狀態。

如需更多資訊，請參閱 [CodeMender 文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt)。

## 2026 年 10 月 19 日

功能 **Gemini 3 模型的監督式微調已正式推出**

Gemini 3 模型的[監督式微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning.md.txt)已[正式推出（GA）](https://cloud.google.com/products#product-launch-stages)。

主要更新包括：

- **Gemini 3.5 Flash Lite 支援**：除了 Gemini 3.5 Flash（`gemini-3.5-flash`）與 Gemini 3.1 Flash Lite（`gemini-3.1-flash-lite`）之外，現在也支援 [Gemini 3.5 Flash Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)（`gemini-3.5-flash-lite`）的監督式微調。
- **支援區域**：Gemini 3 模型的微調工作與微調模型服務，支援 `us` 與 `eu` 多區域端點。
- **客戶管理的加密金鑰（CMEK）**：支援使用[客戶管理的加密金鑰（CMEK）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt)保護微調工作資源與微調模型。

如需更多資訊，請參閱[關於 Gemini 模型的監督式微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning.md.txt)與[使用監督式微調微調 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt)。

## 2026 年 10 月 14 日

功能 **Gemini Nano Banana 2.1 的 Priority PayGo 支援**

[Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt)（`gemini-nano-banana-2.1`）在 `global` 端點上的 [Priority 隨用隨付（PayGo）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt)已[正式推出（GA）](https://cloud.google.com/products#product-launch-stages)。
修正 **CodeMender 更新（v0.15.0）**

此版本為 CodeMender 帶來以下更新：

- **強化 SARIF 2.1.0 回報**：更新 `cm report` 的 SARIF 輸出，加入標準化規則描述元、嚴重性屬性與存放庫相對構件位置，提升 GitHub Code Scanning 相容性。
- **模型呼叫指標**：為 `cm stats --json` 新增模型呼叫追蹤，提供總計、每工作階段與每回合的呼叫次數。
- **錯誤修正**：
  - 修正已完成回合的 token 用量在錯誤或取消結束路徑中未納入工作階段記錄的問題。

如需更多資訊，請參閱 [CodeMender 文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/codemender)。
功能 **DeepSeek-V4.1-Flash 已進入公開預覽**

DeepSeek 的 DeepSeek-V4.1-Flash 已在 Model Garden 中以全代管模型（MaaS）形式提供。該模型接受文字與圖片輸入，鎖定代理式與程式設計任務，支援高達 1M token 的上下文視窗。

如需更多資訊，請參閱 [DeepSeek-V4.1-Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/deepseek/deepseek-v41-flash.md.txt)。

## 2026 年 10 月 13 日

功能 **CodeMender 中的 Gemini 4 Argon（預覽版）**

CodeMender 現在支援 Gemini 4 Argon。使用方式是將 `--model gemini-4-argon` 傳入 `cm find`、`cm verify` 或 `cm fix`。Gemini 3.8 Flash 仍是預設模型。

如需更多資訊，請參閱[指定模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt#specifying-the-model)。
功能 **Gemini 4 Argon 與 Gemini 4 Argon Cyber Permissive**

[Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt)（`gemini-4-argon`）已[正式推出（GA）](https://cloud.google.com/products#product-launch-stages)。Gemini 4 Argon 是 Google 的前沿模型，擅長處理程式設計、金融、法律、網路安全與科學等領域的複雜真實任務深度工作。它支援統一的 1,048,576 token 輸入與輸出上限、可設定的思考層級（`LOW`、`MEDIUM`、`HIGH`）、在 `GenerateContent` API 上使用接續 token 高達 1,048,576 token 的[長解碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-argon.md.txt#long-decodes)，以及已 GA 的[代理式影片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt#agentic-video-processing)。

[Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber)（`gemini-4-argon-cyber-permissive`）是 Gemini 4 Argon 針對防禦性網路安全用途的版本，也已 GA，需透過 [Fairwind Program](https://deepmind.google/fairwind-program/) 允許清單才能使用。

- **已知問題（長解碼）**：`GenerateContent` API（`generateContent` 與 `streamGenerateContent`）上的長解碼（`continuation_token`）僅支援 `v1beta1` API（不支援 `v1`）。Google Gen AI SDK 預設使用 `v1beta1`，除非在 `http_options` 中指定 `api_version='v1'`；直接 REST 呼叫請使用 `v1beta1` 端點路徑。

如需更多資訊，請參閱[開始使用 Gemini 4](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-4.md.txt)與 [Gemini 4 Argon 開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-argon.md.txt)。

## 2026 年 10 月 12 日

修正 **CodeMender 更新（v0.14.0）**

此版本為 CodeMender 帶來以下更新：

- **更好的 Pull Request 掃描**：`cm find --diff` 現在能捕捉被移除的安全控制，並給予大型檔案更多時間（可用 `--diff-job-timeout` 設定）。
- **統一工作階段**：`--deep` 與 `--diff` 掃描現在在 `cm session list`、`cm report` 與 `cm stats` 中以單一工作階段呈現。
- **`cm verify` 中的已移動程式碼**：`cm verify` 現在能找到自 `cm find` 以來移動過的程式碼，並更新發現項目的位置。
- **引導式啟用**：`cm` 現在會開啟啟用頁面並等待啟用，而非直接結束。
- **新的 `cm find` 旗標**：`--deep-max-turns` 限制 `--deep` 掃描中每個檔案的探索步驟，`--enable-bash` 允許在掃描期間執行 shell 指令。
- **改善偵測**：每個檔案有更多不同的發現項目，弱雜湊與隨機性的 CWE 分類更精確。
- **錯誤修正**：
  - 修正透過巢狀符號連結抵達的存放庫掃描問題。
  - 修正不存在檔案的發現項目與過度合併的發現項目。
  - `cm verify` 建立的 shell 指令碼現在可執行。

如需更多資訊，請參閱 [CodeMender 文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt)。

## 2026 年 10 月 7 日

功能 **Anthropic 的 Claude Haiku 5.5**

[Claude Haiku 5.5](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/haiku-5-5.md.txt)已在 Model Garden 提供。
修正 **CodeMender 更新（v0.13.0）**

此版本為 CodeMender 帶來以下更新：

- **一致的發現項目去重**：改善重複 `cm find`、`--deep`、`--diff` 與 `--parallel` 掃描之間的發現項目去重一致性。
- **錯誤修正**：
  - 修正去重後的發現項目可能出現在 `cm report --status DISMISSED` 中的問題。
  - 改善並行 `cm find --diff` 與 `cm find --deep` 掃描期間的本機狀態可靠性。
  - 更新串流錯誤處理，讓不可重試的錯誤立即失敗，而非重試。
  - 確保工作階段被中斷（`Ctrl+C`）時，本機工作階段狀態與記錄能乾淨地儲存。

如需更多資訊，請參閱 [CodeMender 文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt)。

## 2026 年 10 月 6 日

功能 **Gemini Nano Banana 2.1**

[Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt)（`gemini-nano-banana-2.1`）已[正式推出（GA）](https://cloud.google.com/products#product-launch-stages)。Gemini Nano Banana 2.1 針對高速多模態圖片產生與編輯最佳化，在 `1K`、`2K` 與 `4K` 輸出解析度下提供更佳的視覺品質、提示詞遵循度與文字呈現。

## 2026 年 10 月 5 日

修正 **CodeMender 更新（v0.12.0）**

此版本為 CodeMender 帶來以下更新：

- **隱藏檔案掃描**：為 `cm find` 新增 `--include-hidden` 旗標（或在 `config.yaml` 的 `scan` 下設定 `include_hidden`），將 `.github/` 與 `.config/` 等隱藏目錄與檔案納入漏洞掃描。
- **更大的檔案支援**：將預設檔案探索大小上限（`max_file_size_kb`）從 500 KB 提高至 2 MiB，讓 `cm find` 不再略過大型原始檔案。使用舊版 500 KB 預設值的現有設定會自動升級，且 `--deep` 與 `--diff` 掃描現在可以讀取超過 64 KB 檔案的內嵌預覽之外內容。
- **每種掃描模式都有報告輸出**：`cm find --output` 現在會為標準、`--deep`、`--parallel` 與 `--diff` 掃描寫入掃描報告。
- **範圍限定修正**：`cm fix` 現在會防止代理程式修改 CI/CD 管線、靜態分析設定、建置定義，以及不在所修復漏洞範圍內的存放庫設定檔案。
- **精確的工作階段 token 用量**：`cm` 現在會回報工作階段所有回合的 token 總用量，而非僅最後一個回合，讓 `cm stats` 與工作階段匯出中的 token 計數與計費用量相符。
- **錯誤修正**：
  - 修正 `cm report` 與 `cm stats` 中的重複發現項目，並停止合併在同一行回報的不同漏洞類型。
  - 修正多工作者 `cm find --deep` 掃描期間的 `database is locked` 錯誤。
  - 要求有具體可行的利用方式才以高信心回報發現項目，降低誤報。
  - 將 `cm find --deep` 與 `cm find --diff` 工作者的工作階段納入 `cm stats`。
  - 修正 `cm verify` 將相對發現項目與利用構件路徑以目前工作目錄而非專案根目錄解析的問題。

如需更多資訊，請參閱 [CodeMender 文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt)。

## 2026 年 9 月 30 日

功能 **Agent Gateway 與 Cloud Trace 整合（預覽版）**

Agent Gateway 在[預覽版](https://cloud.google.com/products#product-launch-stages)中與 Cloud Trace 整合，為代理程式工作負載提供端對端請求可觀測性。啟用 Cloud Trace 後，您可以瞭解請求如何從您的代理程式出發，經過閘道，並跨越 Google Cloud 服務、工具、代理程式與 MCP 伺服器傳遞。

如需更多資訊，請參閱[使用 Cloud Trace](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway.md.txt#use-cloud-trace)。
功能 **xAI 的 Grok 4.7**

[Grok 4.7](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/grok/grok-4-7.md.txt)已在 Model Garden 提供[預覽版](https://cloud.google.com/products#product-launch-stages)。
修正 **CodeMender 更新（v0.11.0）**

此版本為 CodeMender 帶來以下更新：

- **分層位置設定**：新增使用 `CM_LOCATION` 環境變數或 `config.yaml` 中的 `location` 設定服務位置（預設為 `global`），取代 `--location` 指令列旗標。
- **CI 閘門嚴重性驗證**：更新 `cm find`，預先驗證 `--fail-on` 嚴重性值（`CRITICAL`、`HIGH`、`MEDIUM`、`LOW` 或 `NONE`），而非默默忽略拼寫錯誤的嚴重性。
- **沙箱化 VCS 分支與強化**：在 `--architecture` 工作階段的預設沙箱化工作者內啟用 `vcs_branch` 建立與候選分支清理，並強化 VCS 範本展開，防止 shell 中繼字元與指令注入。
- **錯誤修正**：
  - 在 `cm find` 與共識執行期間正規化漏洞類型大小寫與相對檔案路徑，防止重複發現項目。
  - 延長 HTTP 429 重試退避（支援 `Retry-After`，配額補充視窗最長 60 秒）並自動重新連接串流，提升速率限制下的掃描韌性。
  - 在中斷（`SIGINT`/`SIGTERM`）時保留獨立的 `cm find`、`cm verify` 與 `cm fix` 工作階段，讓中斷的執行可用 `cm session resume` 恢復，同時仍取消並行共識工作者的操作。

如需更多資訊，請參閱 [CodeMender 文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/codemender)。
功能 在 Gemini Enterprise Agent Platform 中提供代理程式拓撲的 App Topology API 現已[正式推出](https://cloud.google.com/products#product-launch-stages)

此次推出帶來以下變更：

- 新的查詢產生器，可在 **Topologies** 頁面上自訂建議的快速查詢或建立您自己的查詢。自訂查詢可讓您探索與代理程式相關的更多資料，例如身分、警示、漏洞與底層基礎架構。詳情請參閱[查看專案的拓撲](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology/view-project-topology.md.txt)。
- Agent Registry 中[單一代理程式拓撲](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology/view-agent-registry-topology.md.txt)的精簡體驗。與代理程式之間只有單跳流量的拓撲會自動在頁面載入。

## 2026 年 9 月 29 日

功能 **語意治理政策的自訂拒絕訊息**

您現在可以在語意治理政策上設定固定的**拒絕訊息**，在政策拒絕請求時向最終使用者顯示，取代政策拒絕理由。訊息最長可達 1,000 個字元，可在 Google Cloud 主控台的政策建立或編輯頁面設定，或使用 REST API 在政策資源上設定 `agentResponseCustomization.denialMessage`。

當單一請求觸發多個政策的拒絕時，政策引擎會合併已設定的拒絕訊息、去除重複，並對未設定訊息的觸發政策回退至通用訊息。

如需更多資訊，請參閱[設定語意治理政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt)與[資訊暴露風險](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview.md.txt#natural-language-constraints-nlc)。

## 2026 年 9 月 28 日

功能 **Anthropic 的 Claude Sonnet 5.5**

[Claude Sonnet 5.5](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/sonnet-5-5.md.txt)已在 Model Garden 提供。
功能 **Provisioned Throughput：支援變更訂單範圍與延長期限**

Provisioned Throughput 現在直接支援從自助主控台透過取代與替換操作，變更訂單範圍或延長訂單期限。

如需更多資訊，請參閱[重組訂單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput.md.txt#restructure-order)。
功能 **Interactions API 支援 Gemini 3 模型（預覽版）**

Gemini Enterprise Agent Platform 上的 Interactions API 在[預覽版](https://cloud.google.com/products#product-launch-stages)中支援 Gemini 3 模型。

如需更多資訊，請參閱 [Interactions API 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt)。
功能 **Gemini 3.8 Flash TTS 與 Gemini 3.8 Flash-Lite TTS（預覽版）**

[Gemini 3.8 Flash TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-tts.md.txt)與 [Gemini 3.8 Flash-Lite TTS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-lite-tts) 已在全域端點提供[預覽版](https://cloud.google.com/products#product-launch-stages)。這些模型支援結構化說話者與風格中繼資料、內嵌聲音標記、多說話者對話、串流、[聲音設計](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design)與[聲音複製](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-replication)。

如需更多資訊，請參閱[使用 Gemini TTS 產生語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview)。

## 2026 年 9 月 25 日

功能 **語意治理政策支援 VPC Service Controls（預覽版）**

語意治理政策與語意治理政策引擎在[預覽版](https://cloud.google.com/products#product-launch-stages)中支援 [VPC Service Controls](https://docs.cloud.google.com/vpc-service-controls/docs/overview.md.txt)。您可以將語意治理政策與政策引擎納入服務範圍，在治理代理程式工具呼叫時協助降低資料外洩風險。

如需更多資訊，請參閱 [Gemini Enterprise Agent Platform 的 VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls#add-restricted-services)與[語意治理政策總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview)。

## 2026 年 9 月 24 日

功能 **Gemini 3.8 Live**

Gemini 3.8 Live 已正式推出。此版本在語音品質、模型可靠性與代理程式協調方面有所改善。

如需更多資訊，請參閱以下內容：

- [Gemini 3.8 Live](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt)
- [Gemini Live API 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt)
功能 **Meta 的 Muse Spark 1.3**

[Meta 的 Muse Spark 1.3](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta/muse-spark-1-3.md.txt)已提供[預覽版](https://cloud.google.com/products#product-launch-stages)。Meta 的 Muse Spark 1.3 是為代理式工作流程與競爭性程式設計訓練的推理模型。它提供更高的首次嘗試準確度、可靠的內建工具呼叫與 MCP 支援，以及適用於多步驟任務的 1M token 長上下文。
修正 **CodeMender 更新（v0.10.0）**

此版本為 CodeMender 帶來以下更新：

- **影響感知 PR 差異掃描**：為 `cm find` 新增 `--diff` 與 `--staged` 旗標，稽核修改過的 Pull Request 區塊與 1 跳鄰近檔案，同時抑制既有漏洞。
- **SARIF 報告匯出與 CI 閘門**：為 `cm report` 新增 SARIF v2.1.0 匯出（`--format sarif`、`--output`）與依嚴重性的 CI 閘門（`--fail-on`），將掃描結果整合至 CI/CD 管線與程式碼掃描工具。
- **調適性混合深度掃描**：為 `cm find` 新增 `--deep` 與 `--deep-workers` 旗標，結合確定性檔案修剪、並行套件批次分析與分類後驗證，提高漏洞召回率與精確度。
- **自訂工作區目錄**：新增對 `CM_HOME` 環境變數的支援，可覆寫預設的 `~/.codemender` 目錄，用於設定、本機狀態（`state.db`）、備份與構件。
- **錯誤修正**：
  - 要求建置與測試驗證（`build.command`）在 `cm fix` 期間成功，才將修補標記為已套用、發現項目標記為已修正。
  - 穩定多次掃描之間的漏洞指紋，並將 `cm verify` 直接繫結至目標發現項目 ID，防止重複發現項目。
  - 使用 `cm session resume` 重新連接進行中的工作階段時，自動還原已設定的工作階段模型。
  - 更新 `cm verify`，在執行前將 `.exploit` 加入 `.gitignore`，讓取消的驗證工作階段不會留下未追蹤的概念驗證指令碼。

如需更多資訊，請參閱 [CodeMender 文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt)。

## 2026 年 9 月 22 日

功能 **Anthropic 的 Claude Opus 5.5**

[Claude Opus 5.5](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/opus-5-5.md.txt)已在 Model Garden 提供。

## 2026 年 9 月 21 日

修正 **CodeMender 更新（v0.9.0）**

此版本為 CodeMender 帶來以下更新：

- **互動式 HTML 安全報告**：全面改造 `cm report --format html`，提供現代化互動式儀表板，具備嚴重性指標卡、附行號的語法醒目標示程式碼片段，以及內嵌修補差異檢視器。新增 `--open`（`-o`）旗標，可自動在預設瀏覽器中開啟產生的報告。
- **擴充語言支援**：在預設探索設定與初始化範本中，新增 C#（`.cs`）、Rust（`.rs`）、Kotlin（`.kt`、`.kts`）、Ruby（`.rb`）與 PHP（`.php`）的開箱即用漏洞掃描支援。
- **每回合延遲指標**：強化 `cm stats` 與工作階段匯出，可回報每回合延遲明細，區分等待模型推論與本機工具執行的時間。
- **錯誤修正**：
  - 改善長時間存放庫掃描期間的工作階段可靠性與錯誤復原。
  - 修正從舊版 CLI 升級時的本機工作區狀態相容性問題。

如需更多資訊，請參閱 [CodeMender 文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt)。

## 2026 年 9 月 18 日

功能 **xAI 的 Grok 4.6 已正式推出**

[Grok 4.6](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/grok/grok-4-6.md.txt)現已[正式推出（GA）](https://cloud.google.com/products#product-launch-stages)，可在全域端點與美國多區域端點上用於正式環境。
重大變更 **Agent Platform SDK for Python 2.0.1 版已提供**

Agent Platform SDK for Python（`google-cloud-agentplatform`）2.0.1 版現已提供。此版本將生成式 AI 模組遷移至 Google Gen AI SDK，將代理程式介面從 `google-cloud-aiplatform` 解耦為專屬套件，並引入重構的命名空間。

詳情與從 `google-cloud-aiplatform` 遷移的說明，請參閱 [Agent Platform SDK for Python 2.0.1 版遷移指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/sdk-migration.md.txt)。

## 2026 年 9 月 17 日

功能 **Gemini Omni Flash 支援有狀態與串流影片產生（預覽版）**

Gemini Omni Flash 在 Interactions API 中支援有狀態（`store: true`）與伺服器傳送事件（SSE）串流（`stream: true`）影片產生，處於[預覽版](https://cloud.google.com/products#product-launch-stages)。您可以將產生的影片與互動狀態暫時儲存在伺服器上、透過 SSE 連線串流狀態更新與最終輸出，或使用單次或串流 GET 請求擷取已完成的非同步互動。

如需更多資訊，請參閱[從文字產生影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-text)。

## 2026 年 9 月 16 日

功能 **CodeMender 更新（v0.8.0）**

此版本為 CodeMender 帶來以下更新：

- **Gemini 3.8 Flash 為預設模型**：Gemini 3.8 Flash（`gemini-3.8-flash`）現已支援並設為 CodeMender CLI 工作階段的預設模型，提供更快的推論與更佳的推理。CLI 中的一次性通知會在新預設啟用時告知使用者。
- **工具載荷防護**：為檔案讀取（2 MiB）與程式碼庫 grep 搜尋（512 KiB）引入安全輸出上限，並提供置中的比對上下文視窗，消除載荷溢位錯誤並提升大型存放庫掃描期間的穩定性。
- **錯誤修正**：
  - 修正 Windows 上 shell 偵測與指令執行在存放庫重置與利用驗證期間，當 Git Bash 安裝在標準登錄或非 PATH 位置時可能失敗的問題。
  - 修正 `cm verify` 中已驗證發現項目在工作階段完成或恢復時可能回報「未找到」，或無法持久保存信心與狀態的問題。
  - 修正 `cm verify` 期間 grep 斷言中無效正規表示式轉義，導致產生的驗證指令碼出現語法錯誤的問題。
  - 透過確保串流 HTTP 連線及時釋放，防止長時間工作階段期間的 HTTP 409 租約衝突錯誤。

如需更多資訊，請參閱 [CodeMender 文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt)。
功能 **Gemini 3.8 Flash Cyber 已在允許清單 GA 中提供**

Gemini 3.8 Flash Cyber 是 Gemini 3.8 Flash 模型的後訓練版本，專為網路安全用途量身打造。Gemini 3.8 Flash Cyber 已在允許清單後 GA 提供。

如需更多資訊，請參閱 [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber)。

## 2026 年 9 月 15 日

功能 **Google Cloud 主控台中的強化學習微調（預覽版）**

您可以在 Google Cloud 主控台中建立、監控與測試 Gemini 模型的強化學習微調工作（[預覽版](https://cloud.google.com/products#product-launch-stages)）。在 **Models > Tuning** 頁面中，您可以設定 Python 程式碼或以模型為基礎的獎勵函式，在啟動工作前以範例提示詞測試獎勵邏輯，即時追蹤訓練與評估指標，並在 Agent Studio 中測試微調過的檢查點。

如需更多資訊，請參閱[快速入門：使用主控台進行強化學習微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/quick-start-console.md.txt)。

## 2026 年 9 月 14 日

淘汰 **Gemini 模型淘汰與退役日期更新**

以下 Gemini 模型的退役與淘汰日期已更新：

- **Gemini 2.5 Flash Image（`gemini-2.5-flash-image`）**：已淘汰，預定於 2027 年 3 月 15 日退役（自 2026 年 10 月 2 日延長）。請遷移至 [Gemini 3.1 Flash-Lite Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt)（`gemini-3.1-flash-lite-image`）。
- **Gemini 3.1 Flash-Lite Image（`gemini-3.1-flash-lite-image`）**：退役日期預定為 2027 年 6 月 28 日或更晚。

如需更多資訊，請參閱 [Gemini 模型版本與生命週期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions.md.txt)。
修正 **CodeMender 更新（v0.7.0）**

此版本為 CodeMender 帶來以下更新：

- **網路串流韌性**：透過自動重新連接與暫時性錯誤復原，改善長時間掃描與修復工作流程期間的 CLI 工作階段穩定性。
- **設定一致性**：在設定檔案與 CLI 掃描旗標之間，將目錄排除規則標準化至 `scan_config.exclude_dirs` 之下。
- **錯誤修正**：
  - 修正 `cm report` 在摘要表中將 `DISMISSED` 發現項目錯誤分類為 `OPEN` 的問題。
  - 透過防止子工作者程序嘗試在磁碟上建立內部工作階段記錄，解決沙箱權限遭拒錯誤。
  - 強化沙箱指令政策，防止目錄遍歷與指定存放庫根目錄之外相鄰目錄的檔案檢查。

如需更多資訊，請參閱 [CodeMender 文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt)。
功能 **Claude 的 Cyber Verification Program 已提供預覽版**

Anthropic 的 Cyber Verification Program（CVP）已在 Gemini Enterprise Agent Platform 提供[預覽版](https://cloud.google.com/products#product-launch-stages)。CVP 讓經過驗證的組織能將受支援的 Claude 模型（Claude Opus 4.7、Claude Opus 4.8、Claude Sonnet 5 與 Claude Opus 5）用於正當的防禦性網路安全任務，並解除預設的雙重用途限制。

如需更多資訊，請參閱 [Claude 的 Cyber Verification Program](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/cyber-verification-program)。

## 2026 年 9 月 10 日

功能 **Standard PayGo 新增 Tier 4**

Standard PayGo 用量層級新增 Tier 4，適用於每 30 天期間支出超過 $50,000 的情況，Tier 3 則界定為每 30 天期間 $2,000 至 $50,000。詳情請參閱 [Standard PayGo 用量層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt#usage-tiers-and-throughput)。
變更 **Priority PayGo 移除爬升限制**

Priority PayGo 輸送量上限即刻可用，沒有爬升期，且超過上限的流量僅在沒有備用容量以優先方式提供服務時，才會降級至 Standard PayGo。詳情請參閱 [Priority PayGo 輸送量上限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo#throughput-limits)。
功能 **Provisioned Throughput：支援多個待處理訂單與變更要求**

Provisioned Throughput 現在直接支援從自助主控台同時排程多個新訂單，以及在同一專案內跨多個訂單提出變更要求。

如需更多資訊，請參閱[購買 Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput.md.txt)。

## 2026 年 9 月 9 日

功能 **Computer Use 與 Shell 沙箱已正式推出**

Gemini Enterprise Agent Platform 中的 [Computer Use](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/computer-use.md.txt) 與 Shell 沙箱現已正式推出（GA）。此版本也為 Agent Platform 沙箱帶來以下新功能：

- **Shell 沙箱**：使用直接 API `/exec` 呼叫，在隔離的 Linux 容器中執行不受信任的 shell 指令、安裝套件並操作檔案。如需更多資訊，請參閱 [Shell 沙箱快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/shell-sandbox-quickstart.md.txt)。

- **VPC Service Controls 與 Private Service Connect**：以 VPC Service Controls、私有輸入端點（PSC-E）與私有輸出路由（PSC-I）保護沙箱資料並隔離網路邊界。如需更多資訊，請參閱[使用沙箱設定 VPC Service Controls 與 Private Service Connect](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/configure-vpc-sc.md.txt)。

- **客戶管理的加密金鑰（CMEK）**：使用 Cloud KMS 金鑰保護靜態沙箱資料，包括磁碟儲存與快照檢查點。如需更多資訊，請參閱[為沙箱設定客戶管理的加密金鑰（CMEK）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/configure-cmek.md.txt)。

- **暫停與恢復沙箱**：為閒置沙箱取消排程運算資源，同時保留檔案系統狀態與連線身分，並在數秒內恢復。如需更多資訊，請參閱[管理沙箱](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/manage-sandboxes.md.txt#pause-a-sandbox)。

功能 **Priority PayGo 現在支援美國與歐盟多區域端點**

除了 `global` 端點之外，您現在也可以將 Priority PayGo 請求傳送至 `us` 與 `eu` 多區域端點。

如需更多資訊，請參閱 [Priority PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt)。
功能 **Agent Gateway 支援 VPC Service Controls**

Agent Gateway 現在會對代理程式通訊強制執行 VPC Service Controls 範圍規則。當您[使用 VPC 連線設定 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity) 時，代理程式流量會透過您的私有 VPC 網路路由，確保組織的 VPC-SC 範圍規則也適用於所有代理程式流量。

請注意，設定 VPC 連線是為 Agent Gateway 部署啟用 VPC Service Controls 範圍強制執行的必要條件。連線範本必須設定為 `ALL_TRAFFIC` 輸出模式。

> [!IMPORTANT]
> **重要：** VPC Service Controls 僅支援 2026 年 9 月 8 日之後建立、且使用[代理程式連線範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity)設定 VPC 連線的 Agent Gateway 部署。

功能 **Agent Gateway 支援多個 Agent Registry 執行個體**

Agent Gateway 現在可讓您將最多兩個 Agent Registry 執行個體（一個全域登錄庫，以及一個區域或多區域登錄庫）關聯至單一 Agent Gateway 執行個體。如需更多資訊，請參閱[註冊您的代理程式與目的地資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway#agent-registry)。

> [!IMPORTANT]
> **重要：** 此功能有一項更新。更正後的說明請參閱 [2026 年 10 月 28 日](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes#October_28_2026) 的條目。

## 2026 年 9 月 8 日

功能 **Agent Gateway 中 VPC 連線的代理程式連線範本**

Agent Gateway 現在使用*代理程式連線範本*（`agentConnectivityTemplate`）來設定與管理與 VPC 網路的輸出連線。連線範本可讓您選擇將所有輸出代理程式流量（`ALL_TRAFFIC`），或僅將流向特定私有 IP 位址範圍的流量（`PRIVATE_RANGES_ONLY`）路由至您的 VPC 網路。如需更多資訊，請參閱[為 Agent Gateway 設定 VPC 連線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity)。

## 2026 年 9 月 2 日

功能 **Gemini 3.8 Flash 已正式推出**

[Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt) 現已正式推出（GA），可用於正式環境。

如需 3.8 Flash 的更多資訊，請參閱[模型頁面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash)。
功能 **Provisioned Throughput 支援 Gemini Omni**

Provisioned Throughput 支援 Gemini Omni。詳情請參閱[支援的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt)。
修正 **CodeMender 更新（v0.6.0）**

此版本為 CodeMender 帶來以下更新：

- **機器可讀指標**：為 `cm stats` 新增 `--json` 旗標，匯出彙總與每工作階段指標（`CACHE_HIT%`、`THINK_RATIO%`、`TOOL_CALLS`、`DURATION`）。
- **工作階段深入查看**：新增 `cm stats --session <id>`，檢查特定工作階段逐回合的 token 消耗。
- **錯誤修正**：
  - 在遍歷期間略過二進位封存與非常規檔案，提升程式碼庫搜尋可靠性。
  - 修正 `cm report import` 在原生 JSON 報告或參照新檔案的發現項目上失敗的問題。
  - 修正預覽模式可能在使用者確認前於磁碟上建立空目錄的問題。
  - 防止工作區重置失敗時出現錯誤的驗證判定。

如需更多資訊，請參閱 [CodeMender 文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt)。
功能 **自主代理程式排程的 Deferred 層級（預覽版）**

*deferred 層級*已提供預覽版。deferred 層級會自動排入不敏感於延遲的背景代理程式工作負載，並排程在離峰時段執行。

主要功能與優點包括：

- **50% token 折扣**：deferred 工作負載所消耗的 token 享有 50% 折扣。
- **減少速率限制**：減輕長時間背景任務期間的資源耗盡（429）錯誤與基礎架構壓力。
- **支援的代理程式**：
  - **Deep Research Agent**：在 Python SDK 中傳入 `service_tier="deferred"`，或在 REST API 互動請求中傳入 `"service_tier": "deferred"`。

如需更多資訊，請參閱[自主代理程式排程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/efficiency/autonomous-scheduling.md.txt)。

## 2026 年 9 月 1 日

功能 **Anthropic 的 Claude Fable 5.1 現已提供**

[Claude Fable 5.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fable-5-1.md.txt)已在 Model Garden 提供。
變更 **嵌入 SKU 即將變更**

Memory bank 使用以下嵌入模型 SKU：

- 6E46-5623-C0B6
- C15D-A68F-5C1E
- 2D07-D52C-A93B

個別 SKU 的詳細資訊請參閱 [Google Cloud Platform SKU](https://cloud.google.com/skus)。
功能 **代理式影片處理現已提供預覽版**

Gemini 3.5 Pro 及後續模型現在支援代理式影片處理，模型會動態瀏覽影片內容，而非以固定速率擷取影格。這可降低長篇影片的 token 用量並提升答案品質。在影片輸入上設定 `processing: "agentic"`（Interactions API）或 `media_processing: "AGENTIC"`（GenerateContent API），或使用模型預設值。

詳情請參閱[影片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding#agentic-video-processing)。
變更 **代理程式計量的定價更新**

工作階段與記憶庫運算計量已對 Agent Platform 運算 SKU 生效。如需更多資訊，請參閱 [Gemini Agent Platform 定價](https://services.google.com/fh/files/emails/b_502770571_gemini_enterprise_agent_platform_pricing.pdf)。

## 2026 年 8 月 31 日

功能 **Gemini 3.1 Flash Image 與 Gemini 3 Pro Image 更新**

此版本為 Gemini 3.1 Flash Image 與 Gemini 3 Pro Image 帶來功能更新與擴大的端點可用性：

- **多區域端點支援**：[Gemini 3.1 Flash Image（`gemini-3.1-flash-image`）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt) 現已在美國（`us`）與歐盟（`eu`）多區域端點上提供，涵蓋模型可用性、ML 處理、Provisioned Throughput 與 PayGo Standard。

- **4K 圖片輸出 GA**：產生 4K 解析度圖片現已為 [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt) 與 [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt) [正式推出（GA）](https://cloud.google.com/products#product-launch-stages)。

- **影片輸入 GA**：從影片輸入產生圖片現已為 [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt) [正式推出（GA）](https://cloud.google.com/products#product-launch-stages)。

如需更多資訊，請參閱以下內容：

- [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt)
- [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt)
- [模型位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#multi-region)
功能 **IAM Unified Access Policies 已正式推出（GA）**

Gemini Enterprise Agent Platform 的 IAM Unified Access Policies（存取政策）已[正式推出（GA）](https://cloud.google.com/products#product-launch-stages)。Agent Gateway 使用 Identity-Aware Proxy 與存取政策，治理代理程式主體與目的地資源（例如 Model Context Protocol（MCP）伺服器、其他代理程式，以及已註冊或未註冊的端點）之間的代理式通訊。

主要功能包括：

- 單一存取政策內的多個允許與拒絕規則，建立精細的行為防護。
- 規則中的 Common Expression Language（CEL）條件，依工具名稱、唯讀限制、HTTP 方法與 URL 路徑屬性執行存取標準。
- 試運行與強制模式，在封鎖代理程式流量前驗證與稽核政策評估。
- 使用相互 TLS（mTLS）與附持有證明（DPoP）的 Context-Aware Access（CAA），實現端對端代理程式身分驗證與授權。

如需更多資訊，請參閱 [IAM 存取政策總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap.md.txt)。

## 2026 年 8 月 27 日

功能 **CodeMender 更新（v0.5.0）**

此版本為 CodeMender 帶來以下更新：

- **模型支援**：支援 Gemini 3.6 Flash（`gemini-3.6-flash`）與 Gemini 3.7 Flash（`gemini-3.7-flash`，預設）。
- **不受限制的驗證**：為 `cm verify` 新增 `--unrestricted` 旗標，在隔離環境中進行利用驗證時略過指令政策限制。
- **錯誤修正**：
  - 改善長時間工作階段的可靠性。
  - 改善跨作業環境的 shell 解析。
  - 權限遭拒錯誤訊息更清楚。
  - 修正 CodeMender 沙箱因相對路徑而以錯誤無法初始化的問題。

如需更多資訊，請參閱 [CodeMender 文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt)。
功能 **Gemini Omni 1.1 Flash 已進入公開預覽**

[Gemini Omni 1.1 Flash（`gemini-omni-1.1-flash-preview`）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-1-flash.md.txt)已提供[預覽版](https://cloud.google.com/products#product-launch-stages)。Gemini Omni 1.1 Flash 是為影片、圖片與文字任務設計的多模態模型，針對支援音訊與影片編輯的高速影片產生最佳化。

## 2026 年 8 月 24 日

功能 **GLM 5.2 已進入公開預覽**

Z.ai 的 GLM 5.2 已在 Model Garden 中以全代管模型（MaaS）形式提供。該模型鎖定長時程代理式與程式設計任務，支援 1M token 上下文視窗。

如需更多資訊，請參閱 [GLM 5.2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/zaiorg/glm-52)。

## 2026 年 8 月 21 日

功能 **xAI 的 Grok 4.6**

[Grok 4.6](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/grok/grok-4-6.md.txt)已在 Model Garden 提供[預覽版](https://cloud.google.com/products#product-launch-stages)。

## 2026 年 8 月 18 日

功能 **CodeMender 更新（v0.4.0）：模型支援**

此版本為 CodeMender 帶來以下更新：

- **移除 Gemini 3 Flash**：Gemini 3 Flash（`gemini-3-flash-preview`）不再受支援作為 CodeMender 的模型後端。CodeMender 支援 Gemini 3.5 Flash（預設）與 Gemini 3.1 Pro Preview。

如需更多資訊，請參閱[指定模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt#specifying-the-model)。

## 2026 年 8 月 15 日

功能 **以內建指標監控語意治理政策（預覽版）**

語意治理政策引擎的內建 Cloud Monitoring 指標已提供預覽版。您現在可以直接在 [Metrics Explorer](https://docs.cloud.google.com/monitoring/charts/metrics-explorer.md.txt) 中觀察政策引擎的請求輸送量、評估次數、延遲、判定分布（`ALLOW` 對 `DENY`）與 LLM token 消耗，透過 Cloud Monitoring v3 API 與 PromQL 查詢，並用於警示政策。

如需更多資訊，請參閱[監控語意治理政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/monitor-semantic-governance)。
功能 **AlphaFold 3 已正式推出**

AlphaFold 3 現已正式推出（GA），並可供獲核准的使用者用於商業研究用途。

AlphaFold 3 是 Google DeepMind 與 Isomorphic Labs 的深度學習模型，用於預測蛋白質、DNA、RNA、配體與離子的 3D 結構與交互作用。如需更多資訊，請參閱 [AlphaFold 3](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphafold-3.md.txt)。

## 2026 年 8 月 13 日

功能 **Gemini 3.7 Flash 已正式推出**

[Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt) 現已正式推出（GA），可用於正式環境。

如需 3.7 Flash 的更多資訊，請參閱[模型頁面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash)。
功能 **Agent Runtime：ADK 遙測指標**

以 Agent Development Kit（ADK）2.6.0 以上版本部署至 Agent Runtime 的代理程式，可以發出遵循 OpenTelemetry 生成式 AI 語意慣例的 `gen_ai` 應用程式指標。設定 `GOOGLE_CLOUD_AGENT_ENGINE_ENABLE_TELEMETRY` 環境變數，即可將這些指標連同代理程式追蹤與記錄一起，匯出至 Cloud Monitoring 作為使用者定義指標。

如需更多資訊，請參閱[設定監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/monitoring.md.txt#adk-metrics)。

## 2026 年 8 月 12 日

功能 **CodeMender CLI：預設啟用沙箱**

此版本更新 CodeMender CLI 的預設行為：

- **預設啟用沙箱**：CLI 現在預設在程序層級沙箱內執行指令，以保護您的工作站。您可以在 `config.yaml` 中停用沙箱、將 `--sandbox=false` 傳入 CLI 指令，或使用 `--unrestricted` 旗標略過沙箱。

如需更多資訊，請參閱[安裝 CLI 並進行設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment.md.txt)。

## 2026 年 8 月 4 日

功能 **程序層級沙箱與自動更新（預覽版）**

此版本為 CodeMender CLI 帶來程序層級沙箱、自動更新檢查與其他改善（預覽版）：

- **程序層級沙箱**：為了保護您的工作站免於意外的檔案修改或非預期的工具副作用，您現在可以在 OS 層級沙箱內執行所有代理程式提議的工具（例如編譯程式碼、執行測試或執行 shell 指令碼）。沙箱預設停用，以利順利解析相依性，但可以在 `config.yaml` 中持久啟用，或以新的 `--sandbox` 旗標逐指令啟用。
- **自動更新**：CLI 現在會在互動式終端機中執行時，於背景自動檢查更新（最多每 24 小時一次）。您也可以執行 `cm update`，強制立即檢查並套用更新。
- **Token 用量統計**：您現在可以使用 `cm stats` 子指令，查看本機工作階段的 token 用量摘要（輸入、輸出、快取、思考、工具使用）。
- **改善 Windows 支援**：獨立 CLI 現在在 Windows 上的執行支援有所改善。

如需更多資訊，請參閱[安裝 CLI 並進行設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment.md.txt)。

## 2026 年 7 月 29 日

功能 **Gemini Enterprise：意見回饋服務（預覽版）**

Gemini Enterprise Agent Platform 上的意見回饋服務已提供預覽版。意見回饋服務可讓您收集、分析與管理最終使用者的質性回饋，例如代理程式與使用者互動中的按讚與倒讚情緒及回饋標籤。您也可以在主控台中連同追蹤一起查看回饋條目，或將其匯出至 Cloud Trace，以對代理程式進行疑難排解。

如需更多資訊，請參閱[意見回饋服務總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/feedback-service)。

## 2026 年 7 月 24 日

功能 **Anthropic 的 Claude Opus 5**

[Claude Opus 5](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/opus-5.md.txt)已在 Model Garden 提供。

## 2026 年 7 月 21 日

功能 **Gemini 3.6 Flash 與 3.5 Flash-Lite 已正式推出（GA）**

[Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt)與 [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite) 現已正式推出（GA），可用於正式環境。這些模型旨在改進前代產品的功能，包括更佳的 token 用量與文件理解。詳情請參閱連結的模型資訊頁面。

此版本包含一些與先前 Flash 與 Flash-Lite 模型相比可能造成破壞的變更：

- **取樣參數**：不支援 temperature、top-K 與 top-P 的自訂值，設定後將被忽略。
- **懲罰參數**：不支援 frequency 與 presence 懲罰參數的自訂值。設定這些參數將導致 API 錯誤。
- **API 回合結構**：不再支援最後一個輸入回合角色為 `Model` 的 API 請求，將傳回錯誤：
  - **Interactions API**：輸入陣列中最後一個物件為 `"type": "model_output"` 的請求將失敗。
  - **GenerateContent API**：contents 陣列中最後一個物件為 `"role": "model"` 的請求將失敗。
淘汰 **開放模型端點淘汰**

以下開放模型端點已淘汰，將於 2026 年 10 月 21 日退役。如需更多資訊，請參閱[開放模型淘汰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deprecations/open-models)。

- `deepseek-ocr-maas`
- `deepseek-r1-0528-maas`
- `deepseek-v3.2-maas`
- `deepseek-v3.1-maas`
- `glm-5-maas`
- `glm-4.7-maas`
- `gpt-oss-20b-maas`
- `kimi-k2-thinking-maas`
- `llama-3.3-70b-instruct-maas`
- `minimax-m2-maas`
- `multilingual-e5-large-instruct-maas`
- `multilingual-e5-small-maas`
- `qwen3-235b-a22b-instruct-2507-maas`
- `qwen3-coder-480b-a35b-instruct-maas`
- `qwen3-next-80b-a3b-instruct-maas`
- `qwen3-next-80b-a3b-thinking-maas`
功能 **CodeMender 已進入公開預覽**

CodeMender 現已提供[預覽版](https://cloud.google.com/products#product-launch-stages)。CodeMender 是 AI 程式碼安全代理程式，能在您的程式碼庫中找出、驗證並修正深層漏洞。CodeMender 在大型語言模型（LLM）周圍包裹一層微調過的框架，使用 Google DeepMind 設計的提示詞、技能與協調邏輯，將模型轉變為專精於程式碼安全的代理式系統。

主要功能包括：

- **找出漏洞**：使用配備專門安全工具、由代理程式導引的 LLM 掃描您的程式碼庫，或從外部靜態分析工具匯入發現項目。
- **驗證漏洞**：在您的本機沙箱中建置程式碼並執行概念驗證（PoC）利用，確認可利用性並降低誤報。
- **修正漏洞**：自動產生、驗證並套用已對本機建置與單元測試驗證過的原始程式碼修補，防止迴歸。
- **管理工作階段與差異**：將掃描與修復嘗試追蹤為有狀態工作階段，檢查統一差異，並以 HTML、Markdown、JSON 或 SARIF 格式匯出詳細的發現項目報告。

如需更多資訊，請參閱 [CodeMender 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender)。
公告 **CodeMender 已進入公開預覽**

CodeMender 現已為特定客戶提供公開預覽。CodeMender 是 AI 驅動的程式碼安全代理程式，在您的本機工作站上執行，找出、驗證並修正程式碼庫中的安全漏洞。

此版本的主要功能包括：

- **掃描與找出**：掃描您的程式碼庫，尋找應用程式邏輯、記憶體管理與驗證漏洞，或從外部掃描器匯入發現項目。
- **驗證**：在本機建置程式碼並執行測試，確認發現項目是否可利用，將誤報降至最低。
- **修正**：自動產生安全修補，並在本機驗證後再套用至您的工作區。
- **安全控制**：執行人在迴路工作流程，預設所有磁碟寫入與指令執行都必須手動確認。

如需更多資訊，請參閱 [CodeMender 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender)。

## 2026 年 7 月 20 日

安全性 **Agent Studio 中伺服器端請求偽造（SSRF）的安全更新**

此版本修正了 Agent Studio 在 2026 年 7 月 1 日之前建立的 Web 應用程式中，自動產生的 `/api-proxy` 後端端點的伺服器端請求偽造（SSRF）漏洞。

如果您在 2026 年 7 月 1 日之前從 Agent Studio 下載、產生或部署了 Web 應用程式程式碼，請從 Agent Studio 重新產生應用程式並部署新版本。如需更多資訊，請參閱[快速入門：將您的 Agent Studio 提示詞部署為 Web 應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/deploy-vais-prompt)

更新後的後端程式碼包含嚴格的網域允許清單驗證，確保 `/api-proxy` 端點的目的地主機名稱以允許的 Google Cloud 網域結尾，例如 `*-aiplatform.clients6.google.com`

## 2026 年 7 月 17 日

重大變更 **Gemini 3.1 Flash Image Preview 與 3 Pro Image Preview 已退役**

Nano Banana 預覽模型 `gemini-3.1-flash-image-preview` 與 `gemini-3-pro-image-preview` 已退役，不再可存取。請更新您的程式碼，改用 `gemini-3.1-flash-image` 或 `gemini-3-flash-image`。

## 2026 年 7 月 15 日

功能 **Memory Bank 記憶設定檔已正式推出（GA）**

Memory Bank 中的記憶設定檔已正式推出（GA）。記憶設定檔可讓您產生結構化設定檔，這是以靜態結構定義構成、並使用 LLM 填入與更新的資料結構。透過定義固定結構定義，您可以確保代理程式能即時、低延遲地存取不斷演變的資訊，無需在工作階段期間進行昂貴的搜尋操作。

詳情請參閱[記憶設定檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/profiles)。

## 2026 年 7 月 9 日

功能 **2.5 Flash、2.5 Flash-Lite 與 3.1 Flash-Lite 預覽模型退役**

以下預覽模型端點已退役，不再可存取：

- `gemini-2.5-flash-lite-preview-09-2025`
- `gemini-2.5-flash-preview-05-2025`
- `gemini-3.1-flash-lite-preview`

如需如何遷移專案的資訊，請參閱[遷移至最新的 Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate)。

## 2026 年 7 月 8 日

淘汰 **Grok 4.1 模型淘汰**

Gemini Enterprise Agent Platform 上的 Grok 4.1 模型系列（包括 `xai/grok-4.1-fast-reasoning` 與 `xai/grok-4.1-fast-non-reasoning`）已淘汰，將於 2026 年 8 月 20 日關閉。此日期之後，Google Agent Platform 模型即服務（MaaS）將不再提供這些模型。具體而言，使用 Grok 4.1 模型 ID 向 `https://aiplatform.googleapis.com/v1/projects/<your-project>/locations/global/endpoints/openapi/chat/completions` 端點發出的 API 請求將失敗並傳回 `400` 錯誤。為了維持服務，請將應用程式遷移至較新的 xAI 模型（例如 Grok 4.2 或 Grok 4.3），或從 Google Cloud Model Garden 選擇其他模型。
功能 **Memory Bank IngestEvents 已正式推出（GA）**

Memory Bank `IngestEvents` API 已正式推出。`IngestEvents` API 將事件擷取與記憶產生解耦，讓您可以持續將內容串流至 Memory Bank，並設定記憶產生的觸發時機。

此 GA 版本包含以下功能：

- **在產生視窗之間延續上下文**：使用 `overlap_event_count` 參數，在下一個視窗開頭重新納入已處理的事件，讓記憶保持連貫。
- **設定擷取事件的記憶修訂**：使用 `revision_labels`、`revision_ttl` 或 `disable_memory_revisions`，自訂產生修訂的管理方式。
- **為記憶附加中繼資料**：使用 `metadata` 與 `metadata_merge_strategy` 設定參數，將結構化資訊與產生的記憶一併儲存。

詳情請參閱[擷取事件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/ingest-events.md.txt)。
功能 **Memory Bank 支援 Gemini Embedding 2**

Memory Bank 支援將 `gemini-embedding-2` 模型用於相似性搜尋設定。

當您將 `gemini-embedding-2` 設定為嵌入模型時，必須在模型的資源名稱中使用 `global`、`us` 或 `eu` 端點之一（例如 `projects/{project}/locations/us/publishers/google/models/gemini-embedding-2`）。Memory Bank 不支援對 `gemini-embedding-2` 使用區域位置（例如 `us-central1`）。

詳情請參閱[相似性搜尋設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup#similarity-search-config)。

## 2026 年 7 月 6 日

功能 **AlphaGenome 已為 Gemini Enterprise Agent Platform 推出**

AlphaGenome 是 Google DeepMind 最先進的基因體學基礎模型，現已可透過 Gemini Enterprise Agent Platform 部署與使用。

AlphaGenome 旨在解讀人類基因體的功能調控密碼，以單鹼基解析度分析大規模 DNA 序列，預測基因變異如何影響基因表現、染色質可及性與 RNA 剪接等分子與生物機制。如需如何在 Agent Platform 中使用 AlphaGenome 的資訊，請參閱[文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome.md.txt)。

## 2026 年 7 月 1 日

功能 **Provisioned Throughput：多個待處理新訂單 GA**

提交多個待處理訂單的功能已正式推出。您可以為相同模型與區域提交最多七個 Google 模型訂單。請參閱[多個待處理訂單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput#multiple)。

## 2026 年 6 月 30 日

功能 **Anthropic 的 Claude Sonnet 5**

[Claude Sonnet 5](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/sonnet-5.md.txt)已在 Model Garden 提供。

## 2026 年 6 月 29 日

功能 **Gemini 3.5 Flash 為 Memory Bank 預設模型**

Memory Bank 產生所用的預設模型現為 Gemini 3.5 Flash，而非 Gemini 2.5 Flash。相關資訊請參閱[設定 Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt)。
功能 **語意治理政策已進入公開預覽**

語意治理政策與政策引擎現已提供[預覽版](https://cloud.google.com/products#product-launch-stages)。語意治理政策提供智慧型安全與合規層，在執行階段依據使用者意圖與組織業務規則，評估 AI 代理程式提議的工具呼叫。

主要功能包括：

- **自然語言限制（NLC）**：以淺顯英文撰寫宣告式業務規則與安全防護，無需撰寫程式碼或重新部署代理程式應用程式。
- **分層意圖閘門**：在執行階段攔截代理程式工具呼叫，驗證其與受信任使用者意圖的一致性，防止未經授權的動作、失控的工具使用與資料外洩。
- **精細範圍**：將限制全域套用於代理程式的所有工具，或鎖定特定工具與參數（例如強制嚴格的財務上限或地理限制）。
- **Agent Skills 生命週期治理**：透過治理工作階段期間 Agent Skills（工具套件）的動態載入，保護代理程式免於上下文汙染與供應鏈利用。
- **試運行模式**：在對正式流量強制執行前，先在 Log Explorer 中測試並觀察政策判定。

如需更多資訊，請參閱[語意治理政策總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview.md.txt)。
功能 **Provisioned Throughput：電子郵件通知 GA**

取得 Provisioned Throughput 事件電子郵件通知的功能已正式推出。請參閱[取得電子郵件通知](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput#email-notifications)。

## 2026 年 6 月 26 日

功能 **Provisioned Throughput 新功能**

以下 Provisioned Throughput 功能已正式推出：

- **變更訂單**：請參閱[變更標準 Provisioned Throughput 訂單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput#change-order)。
- **排程新訂單**：建立訂單時設定開始日期與時間。請參閱[下標準 Provisioned Throughput 訂單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput#place-an-order)。
- **排程訂單變更**：變更訂單時設定開始日期與時間。請參閱[變更標準 Provisioned Throughput 訂單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput#change-order)。
- **拆分訂單**：將進行中的訂單拆分為兩個訂單。請參閱[拆分訂單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput#split-order)。

## 2026 年 6 月 25 日

公告 **Gemini Enterprise Agent Platform 上 Gemini Online Inference API SLA 的行政更正**

我們對 Gemini Enterprise Agent Platform 上的 Gemini Online Inference API [服務水準協議（SLA）](https://cloud.google.com/vertex-ai/generative-ai/sla?e=48754805) 進行了行政更正，處理一項文書問題。

## 2026 年 6 月 24 日

功能 **Agent Platform 中的 AI 安全性發現項目**

在 Gemini Enterprise Agent Platform 中查看 AI 安全性發現項目與態勢管理摘要已[正式推出](https://cloud.google.com/products#product-launch-stages)。

在此版本中，**Security** 儀表板推出了**熱門安全性發現項目**小工具。

此外，AI 安全性小工具中的特定功能已提供[預覽版](https://cloud.google.com/products#product-launch-stages)，包括：

- 代理程式執行階段（例如 Cloud Run）的漏洞發現項目與威脅監控
- 歷史內容違規趨勢（**Violations over time**）

如需更多資訊，請參閱[查看安全性發現項目](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/view-security-findings)。
功能 **Agent Gateway 的 Model Armor 已正式推出**

您可以在 Agent Gateway 資源上啟用 Model Armor，將組織的內容安全防護套用於通過閘道的提示詞與回應。此功能已正式推出（[GA](https://cloud.google.com/products#product-launch-stages)）。

如需更多資訊，請參閱[在閘道上設定 Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor)。

## 2026 年 6 月 22 日

變更 **Gemini 3.1 Flash Lite 與 Gemini 3.5 Flash 的監督式微調已進入公開預覽**

`gemini-3.1-flash-lite` 與 `gemini-3.5-flash` 模型現已提供監督式微調，處於[預覽版](https://cloud.google.com/products#product-launch-stages)。Gemini 3.1 Flash Lite 與 Gemini 3.5 Flash 的模型微調僅限於 `us-central1` 與 `europe-west4`，微調模型服務僅限於 `us` 與 `eu` 多區域端點。

如需更多資訊，請參閱[關於監督式微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-supervised-tuning)。
功能 **Provisioned Throughput 支援監督式微調的 Gemini 3 模型推論**

Provisioned Throughput 可使用相同配額確保監督式微調推論。Gemini 3 模型的監督式微調推論消耗率高於基礎模型推論。詳情請參閱[這裡](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt#supervised-fine-tuned-model-support)。

## 2026 年 6 月 18 日

功能 **Agent Gateway 已正式推出**

Agent Gateway 是 Gemini Enterprise Agent Platform 生態系統的網路元件。它保護並治理所有代理式互動的連線，無論互動發生在使用者與代理程式之間、代理程式與工具之間，或代理程式彼此之間。

詳情請參閱 [Agent Gateway 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview)。
功能 **Agent Observability 已正式推出（GA）**

此版本直接在代理程式管理工作流程中，提供已部署代理程式與 Model Context Protocol（MCP）伺服器效能、行為與健康狀況的可見性。

此版本的主要更新包括：

- **預設開啟追蹤**：在 Agent Engine 上新部署的 Agent Development Kit（ADK）代理程式，現在預設啟用 OpenTelemetry 追蹤，簡化可觀測性設定流程，無需手動設定。
- **儲存優先順序**：Google Cloud Storage（GCS）是 Google Cloud 主控台中的預設儲存選擇，而非 Cloud Logging。建議您將多模態提示詞與回應載荷儲存在 Cloud Storage（GCS）值區中。此方案對大型載荷提供穩健支援，並實現精細的生命週期管理。
- **強化追蹤**：檢查逐步的工作階段執行，並查看追蹤區間的有向無環圖（DAG）。

如需更多資訊，請參閱以下內容：

- [可觀測性總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/overview.md.txt)
- [查看代理程式追蹤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/traces.md.txt)
- [設定追蹤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/tracing.md.txt)
功能 **Agent Registry 已正式推出（GA）**

Agent Registry 已[正式推出（GA）](https://cloud.google.com/products#product-launch-stages)。Agent Registry 是集中式目錄，用於探索與註冊代理程式及 Model Context Protocol（MCP）伺服器。

Agent Registry 在 GA 推出階段提供以下功能：

- **API v1 與用戶端程式庫**：Agent Registry API 的 `v1` 版本已提供。雲端用戶端程式庫提供 C#、Go、Java、Node.js、PHP、Python 與 Ruby 版本。
- **A2A v1 支援**：Agent Registry 支援 Agent-to-Agent（A2A）通訊協定 `1.0` 版，除了既有的 `0.3` 結構定義支援外，還可讓您在 `supportedInterfaces` 陣列內明確宣告傳輸端點與繫結。
- **Terraform 支援**：應用程式預設憑證（ADC）的 Terraform 指令碼已進入正式推出階段。您可以使用 Terraform 設定與管理您的代理程式、MCP 伺服器、端點與繫結。

**已知限制：**

- **Access Transparency 與 Access Approval**：提供 Google 人員何時存取您內容可見性的 [Access Transparency](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/overview.md.txt) 記錄，以及 [Access Approval](https://docs.cloud.google.com/assured-workloads/access-approval/docs/overview.md.txt) 控制，尚不適用於 Agent Registry 設定。
- **資料落地**：如果您在組織政策中設定了[資源位置限制](https://docs.cloud.google.com/organization-policy/restrict-locations.md.txt)，Agent Registry 會在您註冊資源時執行該限制。不過，資料落地合規回報的偵測控制有限。

如需更多資訊，請參閱 [Agent Registry 總覽](https://docs.cloud.google.com/agent-registry/overview.md.txt)。
功能 Agent Identity API（`agentidentity.googleapis.com`）已提供[預覽版](https://cloud.google.com/products#product-launch-stages)。這個新 API 取代舊版 IAM Connectors API（`iamconnectors.googleapis.com`），用於管理驗證供應商與代理程式身分。

在預覽遷移期間，兩個 API 並行運作。既有的驗證供應商會自動鏡像至新的 V2 資源階層（`authProviders/`），讓您無需停機即可遷移 IAM 政策、代理程式程式碼與用戶端應用程式。

## 2026 年 6 月 17 日

功能 **Memory Bank 與 Sessions 全域及多區域端點 GA**

Memory Bank 與 Sessions 對多區域與全域端點的支援現已正式推出（GA）。如需更多資訊，請參閱[代理程式支援的位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt#multi-regional-and-global-endpoints)。請注意，如果您的 Memory Bank 或 Sessions 執行個體設定為使用全域端點，則無法使用客戶管理的加密金鑰（CMEK）。

## 2026 年 6 月 15 日

功能 **Gemini 3.5 Flash 的強化學習微調已進入公開預覽**

`gemini-3.5-flash` 模型現已提供強化學習微調，處於[預覽版](https://cloud.google.com/products#product-launch-stages)。Gemini 3.5 Flash 的模型微調僅限於 `us-central1` 與 `europe-west4`，微調模型服務僅限於 `us` 與 `eu` 多區域端點。

如需更多資訊，請參閱[關於強化學習微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning.md.txt)。

## 2026 年 6 月 9 日

功能 **Anthropic 的 Claude Fable 5**

[Claude Fable 5](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fable-5.md.txt)已在 Model Garden 提供。

## 2026 年 6 月 2 日

公告 **濫用監控與零資料保留文件更新**

濫用監控、零資料保留與負責任 AI 的文件已更新，以符合 Advanced AI Safety Addendum。這些更新包括 Advanced AI 安全、合作夥伴專屬條款，以及 Claude Mythos 與 Opus 等模型請求回應記錄的新詳情。

如需更多資訊，請參閱：

- [濫用監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt)
- [零資料保留](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention.md.txt)
- [負責任的 AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)

## 2026 年 6 月 1 日

重大變更 **Gemini 2.0 Flash 與 Gemini 2.0 Flash-Lite 已停用**

Gemini 2.0 Flash 與 2.0 Flash-Lite 已停用，不再提供。這包括模型服務與 Provisioned Throughput。請使用 Gemini 3.1 Flash-Lite、Gemma 4 或更新的 Gemini 版本。

## 2026 年 5 月 28 日

功能 **Agent Platform Gemini 3.1 Flash Image 與 Gemini 3 Pro Image**

Gemini Enterprise Agent Platform Gemini 3.1 Flash Image 與 Gemini 3 Pro Image 已[正式推出](https://cloud.google.com/products#product-launch-stages)。

在此版本中，Gemini 3.1 Flash Image 與 Gemini 3 Pro Image 支援 4K 圖片輸出，處於[預覽版](https://cloud.google.com/products#product-launch-stages)。

此版本也支援 Gemini 3.1 Flash Image 的影片輸入，處於[預覽版](https://cloud.google.com/products#product-launch-stages)。您可以使用影片輸入產生影片的縮圖或代表圖片。

如需更多資訊，請參閱以下內容：

- [Gemini 3.1 Flash Image（Nano Banana 2）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image)
- [Gemini 3 Pro Image（Nano Banana Pro）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image)
淘汰 **Agent Platform Gemini 3.1 Flash Image Preview 與 Gemini 3 Pro Image Preview 淘汰**

Gemini Enterprise Agent Platform Gemini 3.1 Flash Image Preview 與 Gemini 3 Pro Image Preview 已淘汰。建議您在 2026 年 7 月 17 日之前更新模型端點，以避免服務中斷。

以下是已停用的端點與建議的端點遷移：

| 已停用的端點 | 建議的端點遷移 |
|---|---|
| `gemini-3.1-flash-image-preview` | `gemini-3.1-flash-image` |
| `gemini-3-pro-image-preview` | `gemini-3-pro-image` |

功能 **Anthropic 的 Claude Opus 4.8**

[Claude Opus 4.8](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/opus-4-8.md.txt)已在 Model Garden 提供。

## 2026 年 5 月 27 日

功能 **選擇加入「啟用提示詞輸入與回應輸出記錄」時，代理程式記錄現在包含使用者 ID 記錄**

提示詞輸入與回應輸出記錄現在包含 `user.id` 欄位。此新增功能可更佳地追蹤異常的工具互動。

> [!IMPORTANT]
> **重要：** `user.id` 記錄包含於選擇加入「啟用提示詞輸入與回應輸出記錄」的情況，自 2026 年 5 月 22 日起生效，且需 Agent Development Kit（ADK）2.1 版以上。如果您在此變更前已選擇加入，您的記錄不包含 `user.id`。您需要重新部署代理程式並再次選擇加入，此設定才會生效。

設定詳情請參閱[為代理程式寫入追蹤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/tracing.md.txt#write-traces)。

## 2026 年 5 月 26 日

功能 **Gemini Deep Research Agent 已以預覽版推出**

Gemini Deep Research Agent 已以預覽版推出。Gemini Deep Research Agent 是受管理的 AI 代理程式，可在公開網路與私有企業資料之間規劃、執行與綜合複雜的多步驟研究工作流程，產生附引用的完整報告。

如需更多資訊，請參閱[使用 Gemini Deep Research Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/use-deep-research)。
功能 **Agent Platform 沙箱**

更多 Agent Platform [沙箱](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox.md.txt)功能現已提供：

- **[電腦使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/computer-use.md.txt)（預覽版）**：讓代理程式在隔離的 Web 瀏覽器環境中自動執行以瀏覽器為基礎的任務。您可以使用 API 控制瀏覽器，或使用 Chrome DevTools Protocol（CDP）直接連接。
- **[自訂容器沙箱](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/custom-containers.md.txt)（預覽版）**：自備容器（BYOC），以託管於 Artifact Registry 的專門相依性執行自訂工作負載。
- **[沙箱範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/manage-templates.md.txt)（預覽版）**：將沙箱規格定義為可重複使用的範本，依賴預熱池實現快速、可靠的啟動。
- **[沙箱快照](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/manage-snapshots.md.txt)（預覽版）**：儲存沙箱環境的確切狀態（包括相依性與檔案系統），並將其還原至新的沙箱。
功能 **識別內容安全違規最多的代理程式**

**Security** 儀表板會顯示 Model Armor 偵測到內容違規次數最多的前 10 名代理程式。清單顯示每個代理程式的代理程式 ID 與偵測到的違規次數。如需更多資訊，請參閱[監控內容安全](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/monitor-content-security)。

## 2026 年 5 月 20 日

變更 **Gemini 3.1 Flash Lite 的監督式微調已提供（預覽版）**

`gemini-3.1-flash-lite` 模型現已提供有限支援的監督式微調。在此期間，Gemini 3.1 Flash Lite 的模型微調僅限於 `us-central1` 與 `europe-west4`，微調模型服務僅限於 `us` 與 `eu` 多區域端點。

如需更多資訊，請參閱[關於監督式微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-supervised-tuning)。
變更 **使用監督式微調時，在 Part 層級為資料設定媒體解析度**

監督式微調現在支援圖片、影片與 PDF 的 `Part` 層級 `mediaResolution` 宣告。`Part` 層級媒體解析度宣告也支援 `MEDIA_RESOLUTION_ULTRA_HIGH` 層級。

如需更多資訊，請參閱以下媒體類型專屬頁面：

- [文件微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tune_gemini/doc_tune)
- [圖片微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tune_gemini/image_tune)
- [影片微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tune_gemini/video_tune)

## 2026 年 5 月 19 日

功能 **Gemini 3.5 Flash 已正式推出（GA）**

詳情請參閱[模型規格頁面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)。
功能 **管理代理程式修訂與流量拆分**

代理程式修訂與流量拆分現已提供公開預覽。您可以建立已部署代理程式的不可變修訂，並在不同的有效修訂之間拆分流量。這可實現金絲雀部署與新代理程式版本的安全測試。如需更多資訊，請參閱[管理修訂與流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-revisions-and-traffic.md.txt)。
功能 **以 Skill Registry 管理與探索代理程式技能**

以 Skill Registry 管理與探索代理程式技能，處於公開預覽。這個安全、私有且低延遲的存放庫將技能儲存為自包含套件，包括指令、程式碼與文件，以增強代理程式能力。

如需更多資訊，請參閱：

- [Skill Registry 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry.md.txt)
- [建立與管理技能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry/create-manage.md.txt)
功能 **Agent Platform 上的 Managed Agents API 已以預覽版推出**

Agent Platform 上的 Managed Agents API 已以預覽版推出。

此功能可讓您建構與擴展自主代理程式，包括使用 Antigravity 框架從設定建構的代理程式。這些代理程式在全代管且隔離的沙箱環境中執行，配備工具與技能，並可透過專屬 API 互動。

如需更多資訊，請參閱以下內容：

- [Agent Platform 上的 Managed Agents API 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents.md.txt)
- [建立與管理代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/create-manage.md.txt)
- [與代理程式互動](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/interact-with-agents.md.txt)
- [Agent Platform 上的 Managed Agents API 沙箱環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/sandbox-environment.md.txt)
功能 **AI Content Detection API 已提供**

AI Content Detection API 已提供[預覽版](https://cloud.google.com/products#product-launch-stages)。詳情請參閱 [AI Content Detection](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/ai-content-detection.md.txt)。
功能 **Gemini 的 Provisioned Throughput 現在支援延遲 SLA**

Provisioned Throughput 現在提供每秒 token 數延遲 SLA，涵蓋從第一個傳回 token 到最後一個的產生速度。

如需更多資訊，請參閱 [Gemini Enterprise Agent Platform Online Inference 服務水準協議（SLA）](https://cloud.google.com/vertex-ai/generative-ai/sla?e=48754805)。
變更 Memory Bank 與 Sessions 對多區域與全域端點的支援處於[預覽版](https://cloud.google.com/products#product-launch-stages)。詳情請參閱 [Agent Platform 中代理程式支援的位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt#multi-regional_and_global_endpoints)。

## 2026 年 5 月 14 日

功能 **Priority PayGo 已正式推出（GA）**

Priority PayGo 是一種用量選項，提供比標準 PayGo 更一致的效能，且無需 Provisioned Throughput 的預先承諾。它非常適合流量模式波動或不可預測的業務關鍵工作負載。

如需更多資訊，請參閱 [Priority PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt)。

## 2026 年 5 月 11 日

變更 您可以購買 **Gemma 4 的 Provisioned Throughput**。詳情請參閱[支援的開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models#open-models)清單。

## 2026 年 5 月 8 日

變更 **Gemini Distillation Service 搶先體驗**

我們推出 Gemini Distillation Service 搶先體驗。如需申請存取權的資訊，請參閱 [Gemini Distillation Service](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/distillation)。
變更 **Provisioned Throughput 訂單頁面的改善** 現在可以：

- 使用 Start Date 欄查看所有已排程訂單。
- 使用欄名稱篩選與排序訂單。
- 將所有訂單資料下載為 CSV 檔案（包括所有區域）。

請參閱[查看標準 Provisioned Throughput 訂單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput#view-orders)。

## 2026 年 5 月 7 日

變更 **Gemini 3.1 Flash-Lite 現已正式推出**

我們最具成本效益的 Gemini 模型 **3.1 Flash-Lite** 已結束預覽，現已正式推出。此模型的技術資訊請參閱[模型資訊卡](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)。
變更 您可以購買 **Gemini 3.1 Flash-Lite 的 Provisioned Throughput**。詳情請參閱 [Provisioned Throughput 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/overview)。

## 2026 年 5 月 6 日

修正 修正了**音軌擷取（僅 Gemini Embedding 2）**的問題，該問題中 `audio_track_extraction` 功能無法運作。如需更多資訊，請參閱 [Issue #504505771](https://issuetracker.google.com/504505771)。
變更 **Agent Platform Gemini 3.1 Flash Image 與 Gemini 3 Pro Image**

Gemini Enterprise Agent Platform Gemini 3.1 Flash Image Preview 與 Gemini 3 Pro Image Preview 帶來以下變更：

- 兩個模型都升級以改善 4K 輸出與效率
- Gemini 3.1 Flash Image Preview 與 Gemini 3 Pro Image Preview 現在最多傳回 1 張思考圖片。
- Gemini 3.1 Flash Image Preview 的 image_size 參數現在接受 "512"、"512p"、"512P"、"512PX"、"512px"，以產生 0.5MP 解析度的輸出圖片。
- Gemini 3.1 Flash Image Preview 的預設思考層級變更為 Minimal。

## 2026 年 4 月 28 日

功能 **Gemini Live API 轉錄品質改善**

您現在可以使用 `[input/output]_audio_transcription.language_codes` 欄位，改善多語言自動語音辨識（ASR）的轉錄品質。

如需更多資訊，請參閱[為工作階段啟用音訊轉錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session.md.txt#enable-audio-transcription)。
功能 **Live API 的非同步函式呼叫**

非同步函式呼叫現已在 Gemini Live API 提供[公開預覽](https://cloud.google.com/products#product-launch-stages)。您可以與對話並行執行函式、管理背景處理，並以包括 `SILENT`、`WHEN_IDLE` 與 `INTERRUPT` 在內的政策處理函式回應。如需更多資訊，請參閱 [Gemini Live API 的非同步函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/asynchronous-function-calling)。

## 2026 年 4 月 22 日

變更 **Vertex AI 至 Gemini Enterprise Agent Platform 名稱變更**

下表列出所有已從 Vertex AI 轉換的功能及其在 Agent Platform 中的新名稱。

#### 按一下展開名稱變更清單

| Vertex AI 名稱 | Agent Platform 名稱 |
|---|---|
| Vertex AI Platform | Agent Platform |
| Generative AI on Vertex AI | Generative AI |
| Vertex AI Studio | Agent Studio |
| Vertex AI API | Agent Platform API |
| Vertex AI Model Garden | Model Garden |
| Vertex AI Models as a Service (MaaS) | MaaS |
| (Gemini/Veo) on Vertex AI | (Gemini/Veo) on Agent Platform |
| (Claude/Llama/DeepSeek/etc.) on Vertex AI | (Claude/Llama/DeepSeek/etc.), available on Agent Platform |
| Pre-trained APIs on Vertex AI | Pre-trained APIs on Agent Platform |
| (Provisioned Throughput/Pay-as-you-go/etc.) on Vertex AI | (Provisioned Throughput/Pay-as-you-go/etc.) on Agent Platform |
| Gemini Live API on Vertex AI | Gemini Live API on Agent Platform |
| Vertex AI Search | Agent Search |
| Vertex AI Search for Industry | Agent Search for Industry |
| Vertex AI Search for Commerce | Agent Search for Commerce |
| Recommendations from Vertex AI Search | Recommendations |
| Vertex AI Conversation | Agent Conversation |
| Vertex AI RAG Engine | RAG Engine |
| Vertex AI Vector Search | Vector Search |
| Vertex AI Vector Search 2.0 | Agent Retrieval |
| Vertex AI Agent Engine | Agent Runtime |
| Vertex AI Studio App Builder | App Builder in Agent Studio |
| Vertex AI Agent Engine Memory Bank | Agent Platform Memory Bank |
| Vertex AI Agent Engine Sessions | Agent Platform Sessions |
| Vertex AI Agent Engine Code Execution | Agent Platform Code Execution |
| Grounding with Google \[...\] in Vertex AI | Grounding with Google \[...\] in Agent Platform |
| Grounding with Google \[...\] in Vertex AI Search | Grounding with Google \[...\] in Agent Search |
| Grounding with Google \[...\] in Vertex AI Studio | Grounding with Google \[...\] in Agent Studio |
| Vertex AI Training | Agent Platform Managed Training |
| Vertex AI Serverless Training | Agent Platform Serverless Training |
| Vertex AI Training Clusters (VTC) | Managed Training Clusters |
| Ray on Vertex AI | Ray on Agent Platform |
| Reinforcement Learning from Human Feedback (RLHF)/Reinforcement Learning (RL) on Vertex AI | Reinforcement Learning on Agent Platform |
| Vertex AI Neural Architecture Search | Neural Architecture Search on Agent Platform |
| Vertex AI Prediction/Vertex AI Inference | Agent Platform Inference |
| Vertex AI Vision | Agent Platform Vision |
| Vertex AI Batch Inference | Agent Platform Batch Inference |
| Vertex AI Online Inference | Agent Platform Online Inference |
| Vertex AI Endpoints | Agent Platform Endpoints |
| Vertex AI Forecasting/Forecasting with AutoML | Forecasting on Agent Platform |
| Vertex AI Pipelines | Agent Platform Pipelines |
| Vertex AI Notebooks | Agent Platform Notebooks |
| Vertex AI Colab Enterprise | Agent Platform Colab Enterprise |
| Vertex AI Workbench | Agent Platform Workbench |
| Vertex AI Workbench Instances | Agent Platform Workbench Instances |
| Vertex AI Feature Store | Agent Platform Feature Store |
| Vertex AI Model Registry | Agent Platform Model Registry |
| Vertex AI Model Evaluation | Agent Platform Model Evaluation |
| Gen AI evaluation service on Vertex AI | Gen AI evals |
| Vertex AI AutoML (Vision/Video/Tables) | Agent Platform AutoML |
| Data Labeling on Vertex AI | Data Labeling |
| Vertex AI on GDC | Agent Platform on GDC |
| Vertex AI Experiments | Experiments on Agent Platform |
| Vertex AI Model Monitoring | Model Monitoring on Agent Platform |
| Vertex AI Media Studio | Agent Media Studio |
| Vertex AI | Agent Platform |
| Vertex AI Generative AI | Agent Platform Generative AI |

變更 **Gemini Enterprise Agent Platform 首次發行**

此次首次發行包括（但不限於）以下發行或變更：

- 變更 **Vertex AI** 現已成為 Gemini Enterprise Agent Platform 的一部分。Vertex AI 的模型支援資訊現位於 [Gemini Enterprise Agent Platform > Models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/overview) 之下。
- 變更 **Agent Builder** 現已成為 Gemini Enterprise Agent Platform 的一部分。功能已重新命名如下：
  - **Agent Engine** 現為 [**Agent Runtime**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime.md.txt)。
  - **Agent Builder Sessions** 為 [**Agent Platform Sessions**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions.md.txt)。
  - **Memory Bank** 現為 [**Agent Platform Memory Bank**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank.md.txt)。
- 變更 **Agent Runtime** 現在支援長時間執行的操作（最長 7 天）。
- 變更 **Agent Runtime** 現在支援次秒級冷啟動。
- 變更 **Agent Runtime** 的佈建時間已縮短至不到 1 分鐘。
- 發行 使用 **Agent Runtime** 部署代理程式時，您現在可以使用自己[自訂建構的容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes/gemini-enterprise-agent-platform/build/runtime/setup#byoc)。
- 變更 [建立 Session](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/manage-with-api) 時，您可以指定自己的工作階段 ID。
- 發行 Memory Bank 現在支援持續事件串流，並可依事件數量或閒置時間等可設定標準自動觸發記憶產生。如需更多資訊，請參閱[擷取事件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/ingest-events)。
- 發行 Memory Bank 現在透過修訂資源，自動維護記憶的不可變版本記錄。如需更多資訊，請參閱[記憶修訂](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes/gemini-enterprise-agent-platform/scale/memory-bank/revisions)。
- 發行 [**Agent Identity**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview) 正式推出。Agent Identity 可協助您的代理程式安全地向 MCP 伺服器、雲端資源、端點與其他代理程式驗證身分，無論是以自身身分行事，或代表最終使用者行事。
- 發行 [**Agent Gateway**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt) 私人預覽。Agent Gateway 是 Gemini Enterprise Agent Platform 生態系統的網路元件。它保護並治理所有代理式互動的連線，無論互動發生在使用者與代理程式之間、代理程式與工具之間，或代理程式彼此之間。
- 發行 [**Agent Registry**](https://docs.cloud.google.com/agent-registry/overview) 公開預覽。Agent Registry 是集中式整合目錄，可讓您在 Google Cloud 內儲存、探索與治理 Model Context Protocol（MCP）伺服器、工具與 AI 代理程式。
- 發行 新的 [**IAM 治理政策**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes/gemini-enterprise-agent-platform/govern/policies/overview) 已提供私人預覽。
- 發行 [**Agent Observability**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/overview) 預覽版。Gemini Enterprise Agent Platform 中的 Agent Observability 提供已部署代理程式與 Model Context Protocol（MCP）伺服器效能、行為與健康狀況的全面可見性。透過監控關鍵指標、追蹤執行路徑，並整體觀察您的多代理程式系統，您可以診斷問題、最佳化資源消耗並提升代理程式的可靠性。
- 發行 [**Gemini Embedding 2**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/embedding-2)（`gemini-embedding-2`）正式推出。
- 發行 [**Gemini Deep Research Agent**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/deep-research) 是預先建構的代理程式，旨在協助您規劃、執行與綜合多步驟研究任務。它使用 Gemini 3.1 Pro，透過同時在三個不同高保真資料流中接地研究，彌合公開網路資料與私有企業上下文之間的差距。
- 發行 [**Agent Platform 遠端 MCP 伺服器**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/use-agent-platform-mcp) 正式推出。Agent Platform 已支援 Model Context Protocol（MCP）使用。
- 變更 **Google Cloud 主控台導覽**：Agent Platform（原 Vertex AI）與 Data Analytics 下的導覽選單已更新，以集中代理式產品與功能。已加入書籤的連結將透過自動重新導向繼續運作。
問題 以下已知問題影響 Gemini Enterprise Agent Platform：

- **音軌擷取（僅 Gemini Embedding 2）**：`audio_track_extraction` 功能無法運作。如需更多資訊，請參閱 [Issue #504505771](https://issuetracker.google.com/504505771)。

## 2026 年 3 月 31 日

安全性 **Cloud Storage 暫存值區驗證的安全更新**

Gemini Enterprise Agent Platform 的 Python SDK（`google-cloud-aiplatform`）存在安全問題，在未指定明確暫存值區的情況下暫存本機模型構件時，可能允許 Cloud Storage 值區搶註。

此問題已透過為 Cloud Storage 中的預設暫存值區新增值區擁有權驗證與隨機命名而解決。`google-cloud-aiplatform` SDK 的使用者應升級至 1.165.1 版以上，或確保在呼叫 `Model.upload()` 時指定屬於其專案的明確 `staging_bucket`。
