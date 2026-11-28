---
title: "連線至 Knowledge MCP 伺服器"
original_title: "Connect to the knowledge MCP server"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/connect-to-the-knowledge-mcp-server"
lastmod: "2026-11-20T00:25:09+00:00"
---

本指南說明如何運用 Google Gen AI SDK，並結合 Google Developer Knowledge MCP 伺服器，加速您的開發工作流程。將 AI 驅動的開發工具連線至 [Developer Knowledge MCP 伺服器](https://developers.google.com/knowledge/mcp)後，您就能在 Google 官方最新開發人員文件的脈絡協助下，快速建立原型並撰寫程式碼。透過這項連線，您可以與工具互動，取得 Gemini API 的正確程式碼範例、說明與疑難排解建議。

<br />

## 事前準備

開始之前，您需要完成下列步驟：

- 完成下列任一快速入門，確保您已設定 Google Cloud 專案並啟用 Agent Platform API：
  - [Agent Studio 的 Google Cloud 控制台快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/quickstart.md.txt)
  - [Models 的 API 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start.md.txt)
- 已安裝 AI 驅動的開發工具，並設定為可連線至 Developer Knowledge MCP 伺服器。例如 [Antigravity](https://antigravity.google/)、[Gemini CLI](https://geminicli.com/)，或 [IDE 中的 Gemini Code Assist](https://docs.cloud.google.com/gemini/docs/codeassist/overview.md.txt)。這項連線可讓您的工具搜尋並擷取 Google 官方開發人員文件中的資訊。
- 為您偏好的語言[安裝 Google Gen AI SDK](https://ai.google.dev/gemini-api/docs/libraries#install)。

## 連線至 Developer Knowledge MCP 伺服器

若要讓 AI 助理即時擷取 Google 開發人員文件中的資訊，請設定與 [Developer Knowledge MCP 伺服器](https://developers.google.com/knowledge/mcp)的連線。具體步驟會依工具而異（例如 Gemini CLI、搭配 Gemini Code Assist 的 VS Code，或 Cursor），但一般來說，都需要更新工具的設定檔，加入伺服器 URL（`https://developerknowledge.googleapis.com/mcp`）與必要的驗證方法。

您可以使用[應用程式預設憑證](https://cloud.google.com/docs/authentication/application-default-credentials)（ADC）或 Google Cloud 專案的 API 金鑰進行驗證。ADC 是 Google Cloud 服務建議的驗證方法。設定 ADC 的方法請參閱 Developer Knowledge MCP 伺服器文件中的[選擇驗證方法](https://developers.google.com/knowledge/mcp#choose-auth-method)。

或者，如果您偏好使用 API 金鑰驗證，但還沒有 API 金鑰，請參閱[建立 API 金鑰](https://developers.google.com/knowledge/mcp#create-api-key)。接著執行下列指令設定 Gemini CLI，並將 `YOUR_API_KEY` 替換為您的 API 金鑰：

```bash
gemini mcp add -t http -H "X-Goog-Api-Key: YOUR_API_KEY" google-developer-knowledge https://developerknowledge.googleapis.com/mcp --scope user
```

其他工具與驗證方法的完整說明，請參閱[連線至 Developer Knowledge MCP 伺服器](https://developers.google.com/knowledge/mcp)。

## 提示詞範例

工具連線至 Developer Knowledge MCP 伺服器後，您在使用 Google Gen AI SDK 撰寫程式碼時，就可以向它尋求協助。以下是您可以對已設定好的 AI 工具使用的提示詞範例：

- 「使用 Python 版 Google Gen AI SDK 時，如何用 Gemini 產生文字，並處理可能發生的 API 錯誤？」

- 「請給我用 Node.js 版 Google Gen AI SDK 呼叫 Gemini API 摘要長文件的程式碼。依照官方文件，將輸入分塊的最佳做法是什麼？」

- 「在 Cloud Run 上執行時，我的 Java Gen AI SDK 出現驗證錯誤。常見原因有哪些，又該如何排解？」

- 「請用 `google-genai` 程式庫撰寫一個 Python 函式，為聊天應用程式串流 Gemini 的回應。」

- 「使用 Go Gen AI SDK 呼叫 Gemini API 時，我應該注意目前的哪些速率限制？請在 Google Cloud 文件中找出具體細節。」

您的 AI 工具會透過 Developer Knowledge MCP 伺服器，依據官方文件提供解答與程式碼片段。

## 後續步驟

- 探索 Google Gen AI SDK 的進階功能。
- 深入了解 Gemini API 文件。
- [查看 Agent Platform 定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)。
- 進一步了解可透過 Developer Knowledge MCP 伺服器使用的其他工具。