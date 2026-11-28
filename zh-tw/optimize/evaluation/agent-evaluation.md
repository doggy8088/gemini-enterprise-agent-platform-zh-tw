---
title: "代理程式評估"
original_title: "Agent Evaluation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation"
lastmod: "2026-11-20T00:25:16+00:00"
---

> [!NOTE]
> 如要查看端對端代理程式評估的範例，
> 請在下列其中一個環境中執行「Multi-Turn Agent Evaluation with User Simulation, Metric Registration, and Auto Loss Analysis」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/multi_turn_agent_evaluation_with_user_simulation_metric_registration_auto_loss_analysis.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fevaluation%2Fmulti_turn_agent_evaluation_with_user_simulation_metric_registration_auto_loss_analysis.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/evaluation/multi_turn_agent_evaluation_with_user_simulation_metric_registration_auto_loss_analysis.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/multi_turn_agent_evaluation_with_user_simulation_metric_registration_auto_loss_analysis.ipynb)

<br />

本文件說明如何使用代理程式評估，來衡量並提升代理程式的效能、安全性與品質。

如需進一步瞭解模型評估，請參閱 [Gen AI 評估服務總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview)。

## 程序摘要

| 階段 | 活動 | 目標 |
|---|---|---|
| **Design** | 定義評估案例 | 指定代理程式工作與預期結果。 |
| **Execution** | 執行推論 | 產生真實世界或模擬的對話追蹤記錄。 |
| **Scoring** | 計算指標 | 使用自動評分器（Task Success、Safety）為追蹤記錄評分。 |
| **Refinement** | 最佳化代理程式 | 提出並驗證對指令或工具的改進。 |

## 評估程序

評估遵循一套結構化、反覆進行的工作流程：

1. **Define eval cases**：*評估案例*是一份定義代理程式工作的規格。評估案例可以包含一個或多個對話步驟、對話脈絡（代理程式的狀態），以及在推論期間模擬使用者回應的規格。
2. **Run inferences**：*推論*是評估案例的執行過程。如果評估案例包含對話計畫，推論期間會模擬使用者的回應。
3. **Generate traces**：每次推論執行都會將代理程式的行為擷取為追蹤記錄。*追蹤記錄*是代理程式行為的真實、不可變紀錄，包括模型輸入、回應與工具呼叫。
4. **Compute metrics**：*指標*是使用預先建置或自訂的評分器，為每筆追蹤記錄計算出的分數。某些指標（例如 **Exact Match**）是*以參考為基礎*的，需要附有參考答案的評估案例。其他指標（例如 **Helpfulness**）則是*無參考*的，僅就追蹤記錄本身進行評估。這種自動化評估讓您可以為從正式環境流量或外部記錄擷取的追蹤記錄評分，不受受管理測試環境的限制。
5. **Conduct analysis**：分析指標、評分標準與判定結果，以識別關鍵的代理程式問題、將代理程式問題連結回測試案例，並產生改進的深入分析。
6. **Optimize the agent**：使用最佳化功能管理整個評估週期。這個自動化程序會分析結果、提出對代理程式的改進建議，並反覆重新執行程序以驗證效能提升。

### 評估工作流程

您可以將評估整合進工作流程的兩個主要階段：

- **Local development iteration**：在本機評估以 Agent Development Kit（ADK）為基礎的代理程式，快速反覆調整提示詞工程與工具設定。
- **Deployed agent assessment**：透過分析歷史追蹤記錄，或對代理程式端點執行合成基準測試，衡量已部署代理程式的品質。

## 核心功能

代理程式評估可協助您建立初始的評估套件，即使尚無現有的測試資料也沒問題。下列功能有助於自動化產生測試案例與改進代理式系統的程序：

- **Scenario generation and user simulation**：根據代理程式的指令與工具定義，自動產生多樣化的多輪合成測試情境。這項自動化功能免去了手動撰寫初始測試案例的需要，讓您可以立即開始測試。

- **Environment simulation**：攔截特定的工具呼叫，以注入自訂行為、模擬資料或模擬錯誤（例如 HTTP 503 錯誤或延遲尖峰）。這項模擬功能讓您可以在不影響正式環境後端的情況下，驗證代理程式的韌性。

- **Multi-turn evaluation**：使用多輪自動評分器，自動評估完整的對話歷史紀錄。這些評分器會分析意圖擷取、動態產生評分標準，並提供客觀的驗證判定，協助確保指令遵循度。

- **Prompt optimization**：使用提示詞最佳化，以程式化方式產生並驗證改進後的系統指令。最佳化架構會識別失敗點，並反覆提出有針對性的更新。

## 搭配 AI 程式設計助理進行評估

如果您使用 Gemini CLI 或其他 AI 程式設計助理，可以安裝 Agent [skills](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry.md.txt)，讓助理學會本頁所述的代理程式評估方法。每個 skill 都會將評估工作流程、資料集結構、指標選用指引與失敗分析步驟直接帶入您的程式設計工作階段，讓助理無需離開編輯器即可建構、評分並改進評估。

安裝說明列於每個 skill 之後。

### Agents CLI eval skill

這是一套以 CLI 驅動的工作流程，使用 `agents-cli eval` 指令評估並最佳化 ADK 代理程式。此 skill 涵蓋：

- 準備評估資料集，並透過使用者模擬合成多輪情境
- 執行推論、為追蹤記錄評分，並分析失敗叢集
- 運用 eval-fix 迴圈反覆調整提示詞與工具

如要安裝，請執行下列指令：

```bash
npx skills add https://github.com/google/agents-cli --skill google-agents-cli-eval
```

### Agent Platform Gen AI evaluation service flywheel skill

這是一本以 SDK 驅動的操作手冊，透過 Gemini Enterprise Agent Platform Gen AI 評估服務評估並改進模型與代理程式，使用的是 Agent Platform GenAI Evaluation SDK（`client.evals.evaluate()`）。此 skill 涵蓋：

- 從工作階段追蹤記錄、DataFrame 或合成產生結果建構評估資料集
- 選用、設定並撰寫自訂指標，搭配 LLM-as-judge 評分
- 分析評分標準判定與損失模式，以推動具體改進

如要安裝，請執行下列指令：

```bash
npx skills add https://github.com/google/skills --skill agent-platform-eval-flywheel
```

## 後續步驟

- [模擬代理程式行為](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-simulated.md.txt)
- [執行評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents.md.txt)
- [管理評估指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/manage-metrics.md.txt)
- [查看評估結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/view-results.md.txt)
