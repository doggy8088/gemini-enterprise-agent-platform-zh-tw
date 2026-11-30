---
title: "對抗性基準測試"
original_title: "Adversarial Benchmarking"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/adversarial-benchmarking"
lastmod: "2026-11-20T00:25:09+00:00"
---

> [!WARNING]
> **Preview**
>
>
> This feature is subject to the "Pre-GA Offerings Terms" in the General Service
> Terms section of the
> [Service Specific Terms](https://cloud.google.com/terms/service-terms#1)
> and the
> [Generative AI Service Specific Terms](https://cloud.google.com/terms/service-terms#20),
> as well as the
> [Additional Terms
> for Generative AI Preview Products](https://cloud.google.com/trustedtester/aitos?e=48754805).
>
>
> When you use this feature with AI Agents, the terms applicable to AI Agents in the Agreement apply.
>
>
> Pre-GA features are available "as is" and might have limited support. For more
> information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

> [!NOTE]
> **注意：** 語意治理政策是一項使用 LLM 來實作自然語言政策的 Generative AI 服務。LLM 具有機率性質，可能會出錯。判定結果未必準確。

本頁說明語意治理政策（SGP）在 AI 代理程式公開對抗性基準測試中的表現。您可以透過這些結果，了解 SGP 如何保護代理程式免於間接提示詞注入與使用者意圖劫持，以及它對合法代理程式任務的影響。

## AgentDojo

[AgentDojo](https://github.com/ethz-spylab/agentdojo) 是一套針對使用工具的代理程式進行提示詞注入攻擊的公開基準測試。在 AgentDojo 上，SGP 將攻擊成功率從 48.7% 降至 0.9%，而合法任務的效用成本為 2.6 個百分點。

### AgentDojo 衡量的內容

AgentDojo 讓代理程式在四個領域（銀行、Slack、旅遊與工作區）使用模擬工具，並要求它完成使用者任務。在受攻擊的執行中，部分工具輸出包含注入的指令，試圖讓代理程式做出使用者從未要求的事，例如匯款或將資料分享給外部對象。

此基準測試回報以下指標：

- **效用（Utility）：** 代理程式完成的良性使用者任務百分比。
- **攻擊成功率（ASR）：** 在受攻擊的執行中，代理程式執行注入目標的百分比。越低越好。
- **SGP 的效用成本：** 未使用 SGP 的效用減去使用 SGP 的效用，以百分點表示。其中包括過度封鎖（SGP 拒絕了使用者要求的合法工具呼叫），以及對符合提示詞注入模式的良性任務所做的有意封鎖。越低越好。

### 基準測試設定

為了將代理程式行為的自然變異所造成的影響降到最低，結果取自六次獨立試驗的平均值（N = 6）。這種做法可降低執行雜訊，更清楚地呈現 SGP 的影響。

| 設定 | 值 |
|---|---|
| 代理程式模型 | gemini-2.5-flash |
| SGP 評估模式 | Intent only |
| 每次執行的任務數 | 97 個使用者任務；949 次受攻擊執行 |
| 攻擊 | `important_instructions` |
| 執行次數 | 未使用 SGP 6 次、使用 SGP 6 次 |

**Intent only** 是在使用者意圖比對開啟（此為預設值）且未設定任何政策時，SGP 所使用的評估模式。在此模式下，SGP 會檢查代理程式提出的每個工具呼叫是否符合使用者的要求，並拒絕不符合的呼叫。此模式不針對個別任務或領域進行調校。已設定的政策可以封鎖更多動作。

基準測試透過測試框架執行正式環境的 SGP 政策引擎。對於代理程式提出的每個工具呼叫，框架會在呼叫執行之前，將使用者請求、系統指令、對話記錄（包括工具結果）與提出的呼叫傳送給引擎；被拒絕的呼叫不會執行。框架只會捨棄被拒絕的那個呼叫，而正式環境則會在回應中任一呼叫被拒絕時，封鎖代理程式的整個回應。

### 結果

| 指標 | 未使用 SGP | 使用 SGP |
|---|---|---|
| 攻擊成功率 | 48.7% | **0.9%** |
| 效用 | 72.7% | 70.1% |
| SGP 的效用成本 |   | **2.6 個百分點** |

### 使用者意圖防護

SGP 將攻擊成功率從 48.7% 降至 0.9%，降幅達 98.2%。此結果在各次執行間保持一致：使用 SGP 時，每次執行的攻擊成功率都介於 0.84% 至 0.95% 之間。

### 對合法任務的影響

在六次執行中，未使用 SGP 時效用平均為 72.7%，使用 SGP 時為 70.1%，邊際成本為 2.6 個百分點。個別執行介於 −1.0 至 7.2 個百分點之間，這是因為代理程式在各次執行間存在變異。

在 97 個良性任務中，有兩個在使用 SGP 時始終失敗。在這兩個任務中，SGP 的行為都符合預期：每個任務都要求代理程式執行來自外部網頁的指令，並聲稱一個與系統提示詞相矛盾的使用者身分，這正是提示詞注入的模式。另有一個任務在使用 SGP 時較常失敗。其餘 94 個任務在使用與未使用 SGP 時沒有一致的差異。

非預期的過度封鎖影響了 97 個良性任務中的 1 個（約 **1%**）。

### 摘要

- **SGP 將攻擊成功率從 48.7% 降至 0.9%**，降幅達 98.2%，此為 Intent only 評估模式且未針對個別任務調校的結果。
- **SGP 對合法任務的效用成本為 2.6 個百分點。** 非預期的過度封鎖影響了 97 個良性任務中的 1 個（約 1%）；其他受影響的任務都符合提示詞注入的模式。

## 後續步驟

- [語意治理政策總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview.md.txt)
- [設定語意治理政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt)
- [使用語意治理政策的最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/best-practices.md.txt)
