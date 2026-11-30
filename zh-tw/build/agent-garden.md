---
title: "Agent Garden"
original_title: "Agent Garden"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/agent-garden"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

[Agent Garden](https://console.cloud.google.com/agent-platform/agent-garden) 是 Google Cloud Gemini Enterprise Agent Platform 中的精選
程式庫，提供預先建構的代理程式範例。這些範例旨在透過為常見 AI 模式提供高品質、可直接運作的範本，
協助開發人員快速著手建立 AI 代理程式。

Agent Garden 提供以下功能，簡化建構進階 AI 應用程式的流程：

- **可直接使用的範例**：例如 [Retrieval-Augmented Generation
  (RAG)](https://console.cloud.google.com/agent-platform/agent-garden/samples/retrieval-augmented-generation) 等範本，附帶預先設定好的邏輯。
- **可自訂的邏輯**：範例開箱即可使用，同時也提供 [GitHub 存取管道](https://github.com/GoogleCloudPlatform/generative-ai/tree/main/gemini/agents)，可取得原始碼進行深度自訂。
- **整合式基礎架構**：代理程式可與其他 Agent Platform 元件無縫協作，例如 **Gemini Enterprise Agent Platform 上的 RAG Engine**、**Gemini Enterprise Agent Platform 上的 Vector Search**，以及 **Gemini 模型**。
- **以用途為導向**：每個代理程式都針對特定任務量身打造，例如以文件為依據的客戶支援，或特定產業的研究彙整。

## 部署步驟

如要從 Agent Garden 部署代理程式範例，請按照下列步驟操作：

1. 前往 [Agent Platform 主控台](https://console.cloud.google.com/agent-platform/)，在左側選單的 **Agent Builder** 區段中選取 **Agent Garden**，即可存取 Agent Garden。
2. 選擇符合需求的範例。例如，[Retrieval-Augmented
   Generation
   (RAG)](https://console.cloud.google.com/agent-platform/agent-garden/samples/retrieval-augmented-generation) 範例非常適合建構以事實為依據的問答系統。
3. 設定下列環境設定：
   - **專案**：確認您位於正確的 Google Cloud 專案中。
   - **區域**：為部署作業選取支援的區域。
   - **模型選取**：選擇代理程式要使用的模型（例如 Gemini 3 Flash）。
4. 按一下 **Deploy**，然後選取[下一節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/agent-garden.md.txt#deployment-options)所述的其中一種部署選項。
5. 按一下 **Create** 或 **Confirm** 來初始化代理程式。系統會佈建必要的資源。您可以在通知列或「Agent Runtime」區段中追蹤進度。

### 部署選項

部署代理程式時，您可以選擇以下三種選項之一：

#### 使用 Agents CLI 部署

這是透過
[Agents CLI](https://google.github.io/agents-cli/guide/getting-started/)
從 Agent Garden 部署代理程式的標準且最直接的方式。
它適合學習者、原型開發與快速測試，因為它
提供具備監控基礎資源的部署解決方案。

- **工具與方法**：按下 **Deploy** 按鈕會開啟指令列介面 (CLI)，其中已填入指令。系統詢問時輸入區域即可。
- **目標環境**：將代理程式部署到 Agent Runtime 執行個體中。

#### 使用 Application Design Center 部署端對端實作

這個選項適用於大規模的企業級部署。它使用
App Design Center，提供低程式碼的視覺化「ClickOps」
設定體驗。您可以複製並自訂 Google 提供的範本，
例如 [Simple Agent Platform](https://docs.cloud.google.com/application-design-center/docs/simple-agent-platform.md.txt)
或 [Agent Platform with governance](https://docs.cloud.google.com/application-design-center/docs/agent-platform-with-governance.md.txt)。
接著使用自訂後的範本，為您部署的每個
代理程式統一架構標準。

- **目標環境**：將代理程式部署在應用程式中，應用程式是可投入正式環境的基礎架構與設定的複雜組合。
- **用途**：這個選項提供完整的企業部署堆疊，相較於較簡單的部署方式，具有以下顯著優勢：
  - 從第 0 天、第 1 天到第 2 天的受管理部署後體驗。
  - 營運資訊主頁、FinOps 成本最佳化與版本控制。
  - 安全性、法規遵循與 CI/CD/GitOps 整合。

#### 使用 Agents CLI 部署並註冊至 Gemini Enterprise

這個選項著重於讓可投入正式環境的代理程式能在企業生態系中被探索並受到治理。

- **流程**：先使用
  [Agents CLI](https://google.github.io/agents-cli/guide/getting-started/)
  等工具，將代理程式部署至受管理執行階段（例如
  Agent Runtime）。
  關鍵的第二步是向 Gemini Enterprise 註冊。

- **目標環境**：Gemini Enterprise 應用程式，使用
  Agent Platform Agent Runtime 作為執行階段。

- **用途**：註冊是關鍵的橋梁，能將
  代理程式的後端邏輯連結至 Gemini Enterprise
  協調調度層。

## 部署後與測試

部署完成後，您可以透過以下幾種方式與新代理程式互動：

- **預覽**：使用 **Open Agent** 按鈕，立即在聊天介面中測試代理程式的效能。
- **偵錯**：開啟 **Show debug panel**，查看代理程式背後的推理過程、工具呼叫與檢索步驟。
- **擴充**：使用 **Tools** 選單，將代理程式連結至外部 API 或私有資料存放區。

> [!TIP]
> **提示：** 如要修改核心行為，請使用範例頁面上的 [Open
> GitHub](https://github.com/GoogleCloudPlatform/generative-ai/tree/main/gemini/agents) 連結複製存放區，並使用 Agent Platform SDK 部署您的自訂版本。

## 參考程式碼範例與 GitHub 存放區

如要加速自訂代理程式開發、測試部署模式並探索正式環境架構，請參閱下列 Google Cloud 官方程式碼
存放區與參考範例：

- **[Agent Garden 生成式 AI 範例](https://github.com/GoogleCloudPlatform/generative-ai/tree/main/gemini/agents)**：位於 Google Cloud Generative AI 官方 GitHub 存放區中的預先建構代理程式範本、RAG 工作流程與多代理程式互動模式。
- **[Agent Development Kit (ADK) 程式碼食譜](https://github.com/google/adk-recipes)**：使用 ADK 建構代理程式的可投入正式環境食譜，包括資料庫工具箱、RAG 檢索、跨工作階段記憶體，以及以 Python 和 Java 實作的多代理程式協作。
- **[多租戶代理式 AI Terraform 藍圖](https://github.com/GoogleCloudPlatform/architecture-center-samples/tree/main/terraform-google-multi-tenant-agentic-ai)**：來自 Cloud Architecture Center 的宣告式 Terraform 設定檔與部署指令碼，可佈建具備集中治理、負載平衡與 Model Armor 的多租戶代理程式系統。
- **[Applied AI 工程範例](https://github.com/GoogleCloudPlatform/applied-ai-engineering-samples)**：以 Google Cloud AI 與代理程式技術建構的端對端企業解決方案範本與參考架構。
- **[Agent 快速入門套件](https://github.com/GoogleCloudPlatform/agent-starter-pack)**：企業代理程式部署的正式環境範本與 CI/CD 部署管道。
