---
title: "常見問題"
original_title: "FAQ"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/resources/faq"
lastmod: "2026-11-20T00:25:24+00:00"
---

上次更新：2025 年 9 月 4 日

## Gemini 一般常見問題

### 救命！我使用的模型不能用了！


如果你的應用程式最近開始出現與
無法使用的 Palm 或 Gemini 模型相關的錯誤，本節說明
如何轉換到受支援的模型。


Google 會定期發布新的改良版 AI 模型。為了替這些
進展讓路，舊模型會退役（或*淘汰*）。我們在淘汰模型時會提供
通知，並在終止模型存取前提供一段轉換期，但我們瞭解這仍可能造成中斷。

以下有兩個更新模型的選項：

1. 解決錯誤最快的方式，通常是將應用程式程式碼切換到其中一個[受支援的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions.md.txt)。測試所有關鍵功能，確認一切如預期運作，然後像平常一樣發布這項變更。
2. 如果你有較充裕的時間，可以考慮我們的[逐步遷移流程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate.md.txt)。這個流程會引導你升級到最新的 Gemini SDK，並包含最佳做法，協助你將切換期間的風險降到最低。你可以使用這個方法，將模型遷移的潛在風險降到最低，並確保你以最佳方式使用新模型。

### 如何進一步瞭解 Gemini 模型？


如要進一步瞭解可用的 Gemini 模型，請參閱
[Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)。

### 如何將 Google AI Studio 上的 Gemini 遷移到 Gemini Enterprise Agent Platform 上的 Agent Studio？


遷移到 Gemini Enterprise Agent Platform 後，你可以使用一系列
MLOps 工具，簡化 AI 模型的使用、部署與監控，提升效率與可靠性。如要將你的工作遷移到
Agent Platform，請將現有資料匯入並上傳到 Gemini Enterprise Agent Platform 上的 Agent Studio，並搭配 Gemini Enterprise Agent Platform 使用 Gemini API。


如需更多資訊，請參閱[從
Gemini on Google AI 遷移到 Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/migrate-google-ai)。

### Gemini Enterprise Agent Platform 上的 Gemini 是否支援組合式函式呼叫？


[組合式函式呼叫](https://ai.google.dev/gemini-api/docs/function-calling#compositional-function-calling)
僅在 [Google AI Studio](https://aistudio.google.com) 提供。

### Gemini 支援哪些位置？


如需 Gemini 模型支援位置的完整清單，請參閱
[位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。

### Gemini 的預設配額是多少？


**Gemini 2.5 Pro** 有每分鐘 10 次查詢（QPM）的限制。

## 監控

### 為什麼我送出請求時，API 資訊主頁上的配額用量卻顯示為 0%？


對於 Agent Platform 上的 Gemini 模型，我們採用 [Standard 隨用隨付](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)。
這種創新方式會自動管理
某個區域內所有使用者的容量，確保最佳效能，無須
手動調整配額或提出申請。因此，你不會在「配額與系統限制」
分頁中看到傳統的配額用量顯示。你的專案會依即時可用性，自動獲得必要的資源。


使用 [**Agent Platform Model Garden（監控）**
資訊主頁](https://console.cloud.google.com/monitoring/dashboards/integration/vertex_ai.vertex-ai-model-garden)監控用量。

## Provisioned Throughput

### 什麼時候應該使用 Provisioned Throughput？


對於在生產環境中需要穩定
輸送量的生成式 AI 應用程式，我們建議使用 Provisioned Throughput（PT）。PT 能確保
可預測且一致的使用者體驗，對時間敏感的
工作負載至關重要。此外，它提供確定性的每月或每週成本
結構，讓預算規劃更精確。


如需更多資訊，請參閱 [Provisioned Throughput 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt#when-to-use-provisioned-throughput)。

### Provisioned Throughput 支援哪些模型？


Provisioned Throughput 支援的模型清單，包括
輸送量、購買增量與消耗率，列在我們的
[支援的
模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models#google-models)頁面。


如要為合作夥伴模型（例如
Anthropic 的 Claude 模型）購買 Provisioned Throughput，你必須聯絡 Google；無法透過
Google Cloud 控制台訂購。如需更多資訊，請參閱
[合作夥伴模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt#partner-models)。

### 如何監控我的 Provisioned Throughput 用量？


有幾種方式可以測量你的 Provisioned Throughput 用量：

- 使用 [Model Garden 監控資訊主頁](https://console.cloud.google.com/monitoring/dashboards/integration/vertex_ai.vertex-ai-model-garden)
- 使用內建的[監控指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput.md.txt#metrics)


使用內建監控指標或 HTTP 回應標頭時，你可以在 Metrics Explorer 中[建立圖表](https://docs.cloud.google.com/monitoring/charts/metrics-explorer.md.txt)
來監控用量。

### 購買及使用 Provisioned Throughput 需要哪些權限？


請參閱[角色與權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput.md.txt#roles-and-permissions)。隨用隨付的相同權限也
適用於 Provisioned Throughput 的使用。


如果你在下訂單時仍遇到問題，你可能需要新增
下列其中一個角色：

- Agent Platform Administrator
- Vertex AI Platform Provisioned Throughput Admin

### 什麼是 GSU？


[*生成式 AI 規模單位*](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/measure-provisioned-throughput.md.txt#gsu-burndown-rate)（GSU）是一種抽象的輸送量佈建容量測量單位，
在所有支援 Provisioned Throughput 的 Google 模型之間固定且標準化。GSU 的價格與容量是固定的，但不同模型的輸送量可能有所不同，因為不同模型可能需要不同量的
容量才能提供相同的輸送量。

### 如何估算 Provisioned Throughput 所需的 GSU？


你可以透過下列方式估算 Provisioned Throughput 的需求：

- 收集你的需求
- **計算你的輸送量：** $$ \\begin{aligned} \\text{Throughput per sec} = \& \\\\ \& \\qquad (\\text{Inputs per query converted to input chars} \\\\ \& \\qquad + \\text{Outputs per query converted to input chars}) \\\\ \& \\qquad \\times \\text{QPS} \\end{aligned} $$
- **計算你的 GSU：** 使用購買控制台提供的[估算工具](https://console.cloud.google.com/agent-platform/provisioned-throughput/price-estimate)，計算在指定模型與詳細資訊下，涵蓋該用量所需的 GSU 數量。

> [!IMPORTANT]
> **重要事項：**請查看我們[估算 Provisioned Throughput 需求的範例](https://console.cloud.google.com/agent-platform/provisioned-throughput/price-estimate)中的詳細步驟。

### Provisioned Throughput 多久收費一次？


你會在月底收到該月 Provisioned Throughput 用量所產生費用的帳單。

### 啟用我的 Provisioned Throughput 訂單需要多久？

- 對於**小型訂單**或**小幅增量增加**，如果有可用容量，訂單會自動核准，並在幾分鐘內就緒。
- **較大的增量或訂單**可能需要較長時間，也可能需要我們直接與你聯繫，以便為你的訂單準備容量。我們的目標是在訂單提交後 1 週內對每個申請做出決定（核准或拒絕）。

### 我可以在下訂單前先測試 Provisioned Throughput 嗎？


雖然沒有直接的測試環境，但以有限數量 GSU 下一筆為期 1 週的訂單，是以符合成本效益的方式體驗其
好處並評估是否符合你需求的方法。


如需更多資訊，請參閱
[購買 Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput.md.txt#place-an-order)。

## 重複 token 問題

### 如何減少輸出 token 重複的問題？


如果你看到輸出 token 重複，請嘗試下列建議，協助
減少或消除這種情況。

| 說明 | 原因 | 建議的因應措施 |
|---|---|---|
| Markdown 表格中連字號重複 | 當表格內容很長時，模型會嘗試建立視覺上對齊的 Markdown 表格，就可能發生這種情況。不過，Markdown 中的對齊對正確算繪並非必要。 | 在提示詞中加入指示，為模型提供產生 Markdown 表格的具體準則。提供符合這些準則的範例。你也可以嘗試調整溫度。對於產生程式碼或 Markdown 表格這類高度結構化的輸出，較高的溫度已證明效果較好（\>= 0.8）。以下是你可以加入提示詞以防止此問題的一組範例準則： ``` # Markdown Table Format * Separator line: Markdown tables must include a separator line below the header row. The separator line must use only 3 hyphens per column, for example: |---|---|---|. Using more hypens like ---, ---, --- can result in errors. Always use |:---|, |---:|, or |---| in these separator strings. For example: | Date | Description | Attendees | |---|---|---| | 2024-10-26 | Annual Conference | 500 | | 2025-01-15 | Q1 Planning Session | 25 | * Alignment: Do not align columns. Always use |---|. For three columns, use |---|---|---| as the separator line. For four columns use |---|---|---|---| and so on. * Conciseness: Keep cell content brief and to the point. * Never pad column headers or other cells with lots of spaces to match with width of other content. Only a single space on each side is needed. For example, always do "| column name |" instead of "| column name                |". Extra spaces are wasteful. A markdown renderer will automatically take care displaying the content in a visually appealing form. ``` |
| Markdown 表格中 token 重複 | 與連字號重複類似，當模型嘗試將表格內容視覺對齊時就會發生這種情況。Markdown 中的對齊對正確算繪並非必要。 | - 嘗試在系統提示詞中加入類似以下的指示： ``` FOR TABLE HEADINGS, IMMEDIATELY ADD ' |' AFTER THE TABLE HEADING. ``` - 嘗試調整溫度。較高的溫度（\>= 0.8）通常有助於消除輸出中的重複或複製。 |
| 結構化輸出中換行字元（`\n`）重複 | 當模型輸入含有 Unicode 或跳脫序列（例如 `\u` 或 `\t`）時，可能導致換行重複。 | - 檢查提示詞中禁止的跳脫序列，並以 UTF-8 字元取代。例如，你的 JSON 範例中的 `\u` 跳脫序列，可能導致模型在輸出中也使用它。 - 指示模型允許的跳脫序列。加入類似這樣的系統指示： ``` In quoted strings, the only allowed escape sequences are \\, \n, and \". Instead of \u escapes, use UTF-8. ``` |
| 使用結構化輸出時文字重複 | 當模型輸出的欄位順序與定義的結構化結構定義不同時，可能導致文字重複。 | - 不要在提示詞中指定欄位順序。 - 將所有輸出欄位設為必填。 |
| 工具呼叫重複 | 如果模型遺失先前思考的上下文，和／或被迫呼叫無法使用的端點，就可能發生這種情況。 | 指示模型在其思考過程中維持狀態。將這段內容加入系統指示的末尾： ``` When thinking silently: ALWAYS start the thought with a brief (one sentence) recap of the current progress on the task. In particular, consider whether the task is already done. ``` |
| 非結構化輸出部分的文字重複 | 當模型卡在無法解決的請求上時，可能發生這種情況。 | - 如果已開啟思考功能，請避免在指示中明確指定如何思考問題。只要要求最終輸出即可。 - 嘗試較高的溫度 \>= 0.8。 - 加入「請簡潔」、「不要重複」或「答案只提供一次」等指示。 |
