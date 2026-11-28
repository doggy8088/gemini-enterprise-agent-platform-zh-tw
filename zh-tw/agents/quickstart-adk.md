---
title: "ADK 快速入門"
original_title: "Quickstart ADK"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/quickstart-adk"
lastmod: "2026-11-20T00:25:30+00:00"
---

本文件示範如何使用 [Agent Development Kit (ADK)](https://adk.dev/) 與 [Agents CLI](https://github.com/google/agents-cli)，在 Agent Platform 中建構、評估並部署原型 AI 代理程式。ADK 是一個開放原始碼、程式碼優先的框架，用於建構精密的 AI 代理程式。Agents CLI 為 AI 開發工具提供統一且機器可讀的介面來與 ADK 互動，實現端對端的代理程式生命週期管理。它封裝了 ADK、代理程式評估與部署至 Google Cloud 的設計模式與最佳做法，讓 AI 開發工具能透過自然語言提示詞執行複雜操作。

<br />

透過 Agents CLI 搭配您偏好的 AI 開發工具（例如
Gemini CLI、Claude Code 或 Codex），您可以使用自然語言
提示詞來定義代理程式、在本機測試，並將原型代理程式部署到
Google Cloud 執行階段。

本教學課程將引導您建立一個「穴居人
壓縮器」代理程式，將冗長的文字轉換為簡潔的摘要，靈感來自
[caveman](https://github.com/JuliusBrussee/caveman)。

## 事前準備

請先完成下列先決條件：

1. 確認您擁有 Google Cloud 專案，並已啟用 Agent Platform API。
   若尚未完成，請完成下列其中一個快速入門：

   - [Agent Studio for Gemini Enterprise Agent Platform 的 Google Cloud 控制台快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/quickstart.md.txt)

   - [Models 的 API 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start.md.txt)

2. 安裝 AI 開發工具，例如
   [Antigravity](https://antigravity.google/)、
   [Gemini CLI](https://geminicli.com/)、Claude Code 或 Codex。
   與 Agents CLI 互動時需要使用此工具。

## 設定

1. 安裝 `uv`（Python 套件安裝工具）。操作說明請參閱 [uv 安裝指南](https://docs.astral.sh/uv/getting-started/installation/)。

2. 使用 `uvx`（隨 `uv` 一併提供）執行 Agents CLI 設定指令。這是您唯一需要直接執行的 Agents CLI 指令：

   ```bash
   uvx google-agents-cli setup
   ```
3. 開啟您的 AI 開發工具，例如 Antigravity。

## 建立專案骨架

使用下列提示詞指示您的 AI 開發工具：

    Use agents-cli to build an agent that compresses verbose text into concise, caveman-style summaries.

您的 AI 開發工具會啟用 `google-agents-cli-workflow` 與
`google-agents-cli-scaffold` 技能，並執行下列操作：

- 提出釐清問題，例如部署目標與安全限制。
- 撰寫 `DESIGN_SPEC.md` 檔案，記錄代理程式的用途。
- 建立專案骨架：

  ```bash
  agents-cli create caveman-agent --prototype --yes
  cd caveman-agent && agents-cli install
  ```

此流程會建立一個包含範本代理程式程式碼、測試與
評估集的專案。

## 建構代理程式

您的 AI 開發工具會編輯 `app/agent.py`，以穴居人壓縮器邏輯取代預設代理程式。它會運用 `google-agents-cli-adk-code`
技能來套用 ADK 設計模式。

產生的代理程式定義大致如下：

```python
root_agent = Agent(
   name="caveman_agent",
   model=Gemini(model="gemini-3.5-flash"),
   instruction="""You are a text compressor. Convert verbose input text into short, simple summaries with a caveman-like tone. Rules:
   - Omit articles, filler words, and politeness.
   - Use short sentences and simple words.
   - Preserve technical terms.
   - The tone should be abrupt and funny, but the core meaning must be retained.

   Example input:  "I would like to deploy the application to production environment."
   Example output: "Me deploy. Production. Now."
   """,
)
```

接著，您的 AI 開發工具會執行基本功能測試：

```bash
agents-cli run "Please help me understand the deployment options available for my project"
```

該測試的預期輸出如下：
> "Deploy options: Agent Runtime, Cloud Run, GKE. Pick one. Ship."

## 評估代理程式

若要評估代理程式，請使用下列
提示詞指示您的 AI 開發工具：

    Write evaluations for the caveman agent and run them.

您的 AI 開發工具會啟用 `google-agents-cli-eval` 技能，並
執行下列工作：

- 建立 `tests/eval/evalsets/caveman.evalset.json`，其中包含涵蓋壓縮品質、技術術語保留與語氣的測試案例。
- 在 `tests/eval/eval_config.json` 中設定 LLM-as-judge 評判標準。
- 執行評估：

  ```bash
  agents-cli eval run
  ```

若測試案例未通過，請向您的 AI 開發工具提供修正回饋。
例如：
> The response to the greeting test is too polite. Make it more brusque.

您的 AI 開發工具會調整代理程式的指令、重新執行
`agents-cli eval run`，並反覆迭代，直到達到期望的品質為止。

## 部署代理程式

若要將代理程式部署並執行於 Google Cloud，請如下指示您的 AI 開發
工具：

    Deploy this agent to Cloud Run.

您的 AI 開發工具會啟用 `google-agents-cli-deploy` 技能，並：

- 新增必要的部署基礎架構設定：

  ```bash
  agents-cli scaffold enhance --deployment-target cloud_run
  ```
- 部署代理程式：

  ```bash
  agents-cli deploy
  ```

代理程式現已部署在 Cloud Run 上。輸出內容包含
服務 URL，您可透過該 URL 存取代理程式。

## 觀察代理程式

Cloud Trace 預設為啟用狀態。若要查看追蹤記錄，請在 Google Cloud 控制台開啟
[Cloud Trace 探索工具](https://console.cloud.google.com/traces)，
並向您已部署的代理程式傳送請求。您將看到 LLM 呼叫與工具
執行的 span。

若要啟用更詳細的可觀測性，請指示您的 AI 開發工具：

    Set up observability infrastructure for my agent.

您的 AI 開發工具會佈建服務帳戶、Cloud Storage
值區與 BigQuery 資料集，並更新已部署的服務以
使用這些資源。詳情請參閱
[可觀測性指南](https://google.github.io/agents-cli/guide/observability/)。

## 操作摘要

下表彙總了提示詞以及您的
AI 開發工具所執行的對應操作：

| 使用者指令 | 您的 AI 開發工具操作 |
|---|---|
| "Build a caveman compressor agent" | 建立專案骨架、撰寫代理程式程式碼、在本機測試。 |
| "Write evals and run them" | 建立評估集、設定 LLM-as-judge、執行 `agents-cli eval run`。 |
| "Deploy this to Cloud Run" | 新增部署目標設定、部署至 Cloud Run。 |
| "Set up observability" | 佈建服務帳戶、Cloud Storage 值區與 BigQuery 資料集。 |

Agents CLI 技能為您的 AI 開發
工具提供必要的上下文，使其能運用適當的 ADK 模式、組織評估，
並設定部署。

## 後續步驟

使用下列提示詞探索更複雜的代理程式設計：

- **新增工具：** "Integrate a Google Search tool so the agent can access current information."
- **多代理程式系統：** "Create an agent that can interact with other agents using the `adk_a2a` template."
- **RAG：** "Build an agent that answers questions based on our documentation using the `agentic_rag` template."

進一步瞭解 Agent Platform：

- [ADK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/adk.md.txt)：建立、部署並協調代理程式架構。
- [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime.md.txt)：建立、部署並管理代理程式。
- [定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)：瞭解 Agent Platform 的定價。
- [Agents CLI 快速入門](https://google.github.io/agents-cli/guide/quickstart-tutorial/)
