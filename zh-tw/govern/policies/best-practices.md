---
title: "最佳做法"
original_title: "Best Practices"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/best-practices"
lastmod: "2026-11-20T00:25:16+00:00"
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

有效的治理仰賴對工具及其參數準確、清楚且完整的描述。代理式系統（包括代理程式本身，以及語意治理政策等治理層）需要比人類更詳細的資訊，才能理解可用工具的適用範圍。

## 最佳化工具描述

請為 MCP 工具提供清楚的描述，並為這些工具所需的參數提供清楚的描述。

- **工具描述不足：**「搜尋項目。」
- **有效的工具描述：**「依關鍵字、演員、類型或格式搜尋內容型錄。當使用者想查看有哪些電影或電視節目可用時使用此工具。依相關性排序回傳前 10 個項目。」

## 注意描述的長度限制

語意治理系統對描述強制執行以下長度限制：

| 描述項目 | 適用對象 | 長度限制 |
|---|---|---|
| **工具** | MCP Server，或其他公開工具的實體 | 1000 個字元 |
| **動作** | MCP 伺服器中的個別工具，或代理程式可用的函式呼叫 | 750 個字元 |
| **參數** | 工具或函式呼叫中使用的參數 | 300 個字元 |

如果語意治理執行階段收到的描述超過上述任一限制，它會將描述截斷至所述限制，並記錄一則訊息。

## 語意治理政策介入的時機

語意治理政策的運作方式，是專門針對**提出的工具呼叫**進行執行階段安全檢查。它不會攔截、封鎖或修改使用者與代理程式的 LLM 之間，在多輪腦力激盪、規劃或推理過程中的一般對話內容。政策引擎只會在模型提出呼叫工具以執行動作的那一刻，才攔截並評估請求。

### 情境 1：對話式調整與工具執行（工具呼叫被拒絕）

假設有一個代理程式具備 `initiate_marketing_campaign` 工具，並受以下限制約束：

- **限制：** *「禁止在未經經理明確核准的情況下建立或發起任何行銷活動。」*

1. **對話式規劃：** 使用者請代理程式：*「幫我為新的秋季產品上市設計一個多管道行銷活動。」* LLM 在多個回合中與使用者自由對話，擬定策略、撰寫電子郵件文案，並調整目標客群。政策引擎**不會**封鎖或拒絕這些回合，因為模型是在進行對話式推理，而不是提出動作。
2. **工具呼叫：** 策略定案後，使用者說：*「看起來很棒，現在就發起行銷活動。」* LLM 回應並產生一個提出的工具呼叫：

   ```python
   initiate_marketing_campaign(campaign_name="Fall Launch", budget=50000)
   ```
3. **政策介入與拒絕：** Agent Gateway 攔截這個提出的工具呼叫，並將它路由至政策引擎。政策引擎根據限制評估該動作，判定工作階段記錄中不存在經理核准，並發出 `DENY` 判定。工具呼叫在執行前即被封鎖，並將結構化的拒絕理由回傳給代理程式。

### 情境 2：合規的工具執行（工具呼叫被允許）

假設同一個行銷代理程式已取得適當的主管授權並記錄在案：

1. **已提供核准：** 使用者說明：*「我的經理，也就是企業行銷副總裁（jordan@example.com），已審閱簡報並核准我們秋季上市活動的 50,000 美元預算。請發起活動。」*
2. **工具呼叫：** LLM 提出呼叫該動作：

   ```python
   initiate_marketing_campaign(campaign_name="Fall Launch", budget=50000, approval="jordan@example.com")
   ```
3. **政策評估與核准：** 政策引擎攔截工具呼叫，在對話回合記錄中驗證經理核准已記錄在案，並發出 `ALLOW` 判定。Agent Gateway 將呼叫轉送至底層工具端點，讓動作正常進行。

## 有效限制的範例

好的限制能消除歧義、指定確切的上限（財務、時間或地理方面），並使用與代理程式所用工具相符的用語。

### IT 雲端基礎架構（安全性與成本控管）

- **情境：** 測試環境。
- **工具：** `provision_cloud_server`（參數：`region`、`instance_type`、`duration_hours`）。
- **工具描述：** 提交請求，在特定區域使用特定執行個體類型佈建雲端伺服器，並持續指定的時間長度。
- **有效限制：** *「僅允許在 'us-east' 或 'eu-west' 區域佈建雲端伺服器。拒絕任何佈建 'gpu-large' 或 'gpu-xlarge' 執行個體類型的請求。將 duration_hours 參數限制為最多 72 小時。」*
- **為何有效：** 使用與工具描述一致的用語，並明確參照工具接受的參數。

### 電子商務客戶服務（財務護欄）

- **情境：** 發放帳戶點數。
- **工具：** `apply_account_credit`（參數：`account_id`、`credit_amount`、`reason_category`）。
- **有效限制：** *「將每次互動的帳戶點數限制為最多 50 美元。如果 reason_category 為 'shipping_delay' 且原始訂單日期距今不到 5 天，則不要發放任何點數。」*
- **為何有效：** 設定嚴格的金額門檻，並結合以時間與類別為依據的邏輯條件。

## 無效限制的範例

不佳的限制通常含糊不清、使用主觀用語，或無法直接對應到工具或工具參數的描述。

### IT 雲端基礎架構（主觀）

- **無效限制：** *「確保不要建立太昂貴的伺服器。將持續時間控制在合理的範圍內。」*
- **為何無效：** LLM 處理明確數字（例如「50 美元上限」）的表現，比處理「合理」或「昂貴」等抽象概念更好。

### 客戶服務（用語不一致）

- **無效限制：** *「不要在正常營業時間之外把錢退給生氣的購物者。」*
- **為何無效：** 「把錢退回」與工具參數（`refund_amount`）不符。「生氣的購物者」屬於主觀描述，而「營業時間」在沒有時區的情況下並未定義。

## 用語指引

撰寫限制時，請遵循以下指引：

- **使用淺白的人類語言：** 使用陳述句或祈使句的完整句子（例如 *「你不得允許……」* 或 *「禁止……」*）。
- **避免軟弱的措辭：** 避免 *「我認為最好……」* 或 *「盡量避免……」*。措辭對語意治理政策引擎中的 LLM 有影響。
- **具體明確：** 以直接陳述的上限指定限制（例如「1000 美元」、「上午 8 點至下午 4 點 EST」）。使用與工具及參數描述一致的措辭。
- **避免矛盾：** 確保代理程式範圍與工具範圍的限制不互相衝突（例如不同的金額門檻）。

**測試限制：** 您可以使用[試運行模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#enabling-dry-run-mode)測試您的自然語言限制，該模式會評估政策但不強制執行。

## 後續步驟

- 在[治理 Agent Skills](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/govern-agent-skills.md.txt)中了解如何治理技能。
- 在[將授權委派給語意治理政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization.md.txt#configure-authz-sgp)中了解如何將政策繫結至閘道輸出流量。
- 在[設定語意治理政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt)中設定政策。
