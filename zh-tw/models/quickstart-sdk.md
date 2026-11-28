---
title: "SDK 快速入門"
original_title: "Quickstart SDK"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quickstart-sdk"
lastmod: "2026-09-16T08:26:41+00:00"
---

本指南說明如何透過 Google Gen AI SDK 加速你的開發工作流程，並結合 Google Developer Knowledge MCP 伺服器強化功能。將你的 AI 開發工具連接到 [Developer Knowledge MCP 伺服器](https://developers.google.com/knowledge/mcp)後，你就能快速建立原型並撰寫程式碼，同時獲得 Google 官方最新開發人員文件提供的情境輔助。透過這項連接，你可以與工具互動，取得 Gemini API 的正確程式碼範例、說明與疑難排解建議。

<br />

## 開始之前

開始之前，你需要完成下列步驟：

- 完成下列至少一項快速入門，確保你已設定 Google Cloud 專案並啟用 Agent Platform API：
  - [Agent Studio 的 Google Cloud 控制台快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/quickstart)
  - [Models 的 API 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start)
- 已安裝 AI 開發工具，並設定為可連接到 Developer Knowledge MCP 伺服器。範例包括 [Antigravity](https://antigravity.google/)、[Gemini CLI](https://geminicli.com/)，或 [IDE 中的 Gemini Code Assist](https://docs.cloud.google.com/gemini/docs/codeassist/overview)。透過這項連接，你的工具可以搜尋並擷取 Google 官方開發人員文件中的資訊。
- 為你偏好的語言[安裝 Google Gen AI SDK](https://ai.google.dev/gemini-api/docs/libraries#install)。

## 連接到 Developer Knowledge MCP 伺服器

若要讓你的 AI 助理即時擷取 Google 開發人員文件中的資訊，請設定與
[Developer Knowledge MCP 伺服器](https://developers.google.com/knowledge/mcp)的連接。
具體步驟會依工具而異（例如
Gemini CLI、搭配 Gemini Code Assist 的 VS Code，或
Cursor），但一般來說，都需要更新工具的設定檔，
加入伺服器 URL（`https://developerknowledge.googleapis.com/mcp`）以及
必要的驗證方式。

你可以使用
[應用程式預設憑證](https://cloud.google.com/docs/authentication/application-default-credentials)
（ADC），或 Google Cloud 專案的 API 金鑰進行驗證。ADC 是
Google Cloud 服務的建議驗證方式。請參閱
Developer Knowledge MCP 伺服器文件中的[選擇驗證方式](https://developers.google.com/knowledge/mcp#choose-auth-method)，
瞭解如何設定 ADC。

或者，如果你偏好使用 API 金鑰驗證，但還沒有
API 金鑰，請參閱
[建立 API 金鑰](https://developers.google.com/knowledge/mcp#create-api-key)。
接著，執行下列指令來設定 Gemini CLI，
並將 `YOUR_API_KEY` 換成你的 API 金鑰：

    gemini mcp add -t http -H "X-Goog-Api-Key: YOUR_API_KEY" google-developer-knowledge https://developerknowledge.googleapis.com/mcp --scope user

如需其他工具與驗證方式的完整說明，請參閱
[連接到 Developer Knowledge MCP 伺服器](https://developers.google.com/knowledge/mcp)。

## 提示詞範例

工具連接到 Developer Knowledge MCP 伺服器後，你在使用 Google Gen AI SDK 撰寫程式碼時，就可以向它尋求協助。以下是
一些可以搭配已設定好的 AI 工具使用的提示詞範例：

- 「使用 Python 版 Google Gen AI SDK，如何以
  Gemini 產生文字並處理潛在的 API 錯誤？」

- 「請顯示 Node.js 版 Google Gen AI SDK 的程式碼，呼叫
  Gemini API 來摘要一份長文件。根據官方文件，切分輸入內容的最佳做法是什麼？」

- 「我在 Cloud Run 上執行 Java Gen AI SDK 時遇到驗證錯誤。常見原因有哪些，又該如何
  疑難排解？」

- 「請使用 `google-genai` 程式庫草擬一個 Python 函式，為聊天應用程式串流
  Gemini 的回應。」

- 「使用 Go Gen AI SDK 呼叫
  Gemini API 時，我應該注意哪些目前的速率限制？請在
  Google Cloud 文件中找出具體細節。」

你的 AI 工具會使用 Developer Knowledge MCP 伺服器，根據官方文件提供答案與程式碼
片段。

## 後續步驟

- 探索 Google Gen AI SDK 的進階功能。
- 深入瞭解 Gemini API 文件。
- [查看 Agent Platform 定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)。
- 瞭解更多可透過 Developer Knowledge MCP 伺服器使用的其他工具。
