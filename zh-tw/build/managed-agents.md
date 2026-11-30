---
title: "Agent Platform 上的 Managed Agents API"
original_title: "Managed Agents"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents"
lastmod: "2026-11-20T00:25:09+00:00"
---

> [!WARNING]
> This product is a Pre-GA offering, subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the [Service Specific Terms](https://cloud.google.com/terms/service-terms#1), the "Agentic AI Services" terms in the [Service Specific Terms](https://cloud.google.com/terms/service-terms#1), and the [Additional Terms for Generative AI Preview Products](https://cloud.google.com/trustedtester/aitos). Pre-GA products and features may have limited support, and changes to pre-GA products and features may not be compatible with other pre-GA versions. For more information, see the [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).
>
> These Pre-GA products are in various stages of internal testing and review. As such, **do not use proprietary, sensitive, or other confidential data with these products**. These products are available to Customers solely for limited testing and evaluation, and you may not use them for commercial or production purposes.

Agent Platform 上的 Managed Agents API 讓您只需一次 API 呼叫，就能建構受管理、自主運作的代理程式。每個代理程式由 **Antigravity** 框架驅動，在沙箱環境中執行，能進行推理、規劃、使用代理程式技能、執行程式碼、搜尋網路，以及讀取和寫入檔案。

> [!NOTE]
> **注意：** 預覽期間的模型使用量按標準費率計費。詳情請參閱[定價頁面](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。

## 系統架構

Agent Platform 上的 Managed Agents API 運用兩個關鍵介面：

| API | 說明 |
|---|---|
| **[Agents API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/create-manage.md.txt)** | 管理代理程式的**控制平面**。使用它可從設定建立代理程式，並設定其執行環境，包括掛接外部資料來源與定義網路允許清單。系統會將這些設定套用至代理程式的沙箱執行環境。連結外部資料來源與工具需要驗證，相關限制詳見[安全性與最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents.md.txt#security-best-practices)。 |
| **[Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/interact-with-agents.md.txt)** | 這是**資料平面**，是執行階段與已部署代理程式通訊及互動的主要介面。它會連結至使用 Agents API 建立的代理程式。 |

![顯示 Agent Platform 上 Managed Agents API 系統架構的圖表。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/managed-agents-in-gemini-api-architecture.png) **圖 1.** Agent Platform 上 Managed Agents API 的系統架構。

為強化安全性，每個代理程式都在隔離的沙箱環境中運作。當您以外部來源（例如 Cloud Storage）自訂環境時，系統會視需求將這些檔案直接載入容器的檔案系統，代理程式也能將結果寫回 Cloud Storage。詳情請參閱 [Managed Agents API on Agent Platform 沙箱環境參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/sandbox-environment.md.txt)。

## 安全性與最佳做法

> [!NOTE]
> **注意：** Agents API 目前為預覽版，旨在供測試與評估使用。在任何敏感工作流程中依賴代理程式的動作與輸出之前，請先審查其內容；授予代理程式外部系統或資料的存取權時也應謹慎，以避免無法復原的非預期代理程式動作。

依預設，每個代理程式都在沙箱環境中執行動作，無法存取外部系統、網路或憑證。代理程式只能與其自身沙箱內的檔案、套件與資料互動。

這表示代理程式開箱即無法發出網路呼叫、存取資料庫，或觸及您的任何正式環境基礎架構。

沙箱之外的任何連線都必須由您（開發人員）明確設定。詳情請參閱
[設定網路存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/create-manage.md.txt#configure-network-access)。

### 網路存取權

> [!CAUTION]
> **警告：** 啟用網路存取權後，代理程式就能向外部服務發出傳出請求。

請僅在用途確實需要時啟用，並將存取範圍縮至最小。

為環境啟用網路存取權後，代理程式可以連線至外部 API、複製公開存放區並下載套件。啟用網路存取權之前，請考量以下事項：

- **避免暴露敏感端點。** 除非您已審查相關風險並準備好監控代理程式的活動，否則不要將代理程式指向內部服務、管理面板或資料庫。
- **審查代理程式的動作。** 啟用網路存取權後，請監控代理程式的互動情形——尤其是在初期開發階段——確認它只存取您預期的資源。

### 憑證最佳做法

如果您的工作流程需要代理程式向外部服務（例如 MCP 伺服器）進行驗證，您必須負責佈建這些憑證並設定其範圍。請遵循下列準則以降低風險：

- **使用最低權限憑證。** 建立僅具備代理程式所需權限的服務帳戶或 API 金鑰。避免傳入權限過大或具管理權限的憑證。
- **優先使用短期 token。** 盡可能使用有時效限制、會到期的憑證或 token，而非長期有效的 API 金鑰。
- **絕不傳入您不願意讓代理程式使用的憑證。** 代理程式可能會使用它能存取的任何憑證來完成您交付的任務。只提供您願意授予其完整存取範圍的憑證。
- **定期輪替憑證。** 將與代理程式共用的憑證比照任何程式化憑證處理——按固定排程輪替。

#### 連結外部工具與 API

Agents API 支援連結外部工具與 API（例如 MCP 伺服器），以擴充代理程式的功能。進行連結時：

- **仔細評估工具來源。** 只連結來自您信任來源的工具。惡意或撰寫不佳的工具可能暴露資料或執行非預期的動作。
- **設定工具權限範圍。** 以用途所需的最低權限設定工具。如果工具支援唯讀模式，除非需要寫入存取權，否則請使用唯讀模式。
- **先在隔離環境中測試。** 將工具連結至正式環境資料來源之前，先以範例或合成資料測試，確認代理程式的使用方式符合預期。

### 人工監督

代理程式能以高度自主的方式進行推理、規劃並執行多步驟工作流程。這固然強大，但也意味著您應施加適當的監督——尤其是對會修改資料或與外部系統互動的任務。

在部署之前，務必驗證關鍵輸出——例如產生的程式碼、資料轉換或設定變更。

## 支援與意見回饋

如需 Agent Platform 上 Managed Agents API 的支援與意見回饋，請寄信至公開討論群組
`managed-agents-in-agent-platform@google.com`。

## 後續步驟

指南

### [建立與管理代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/create-manage.md.txt)


瞭解如何使用 REST API 建立、更新、列出、取得及刪除代理程式。

參考資料

### [Managed Agents API on Agent Platform 沙箱環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/sandbox-environment.md.txt)


瞭解隔離的沙箱容器、權限，以及預先安裝的套件／工具。

指南

### [評估代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/evaluate.md.txt)


瞭解如何使用 GenAI Evaluation Service 評估以 Managed Agents API 建構的代理程式。
