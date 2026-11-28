---
title: "離線評估"
original_title: "Offline evaluation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-offline"
lastmod: "2026-11-20T00:25:16+00:00"
---

離線評估可讓您透過分析開發或生產期間擷取的歷史資料，衡量代理程式的效能、安全性與品質。您可以針對一組預先定義或自訂的指標，評估個別的 **Traces**（單一執行路徑）或完整的 **Sessions**（多輪對話歷程）。

<br />

## Traces 與 sessions

- **Trace：** 代理程式行為的事實性、不可變紀錄，包括模型輸入、回應與工具呼叫。trace 代表單一執行路徑。
- **Session：** 涵蓋使用者與代理程式之間的完整多輪互動。使用 sessions 可評估脈絡保留能力與對話流程隨時間的表現。

## 事前準備

為確保離線評估所需的資料與環境就緒，請完成下列事項：

- 確認您已部署可運作的 **Agent Runtime**，並已啟用 **Cloud Trace**。
- 設定 **Cloud Storage** 值區以儲存評估結果。您只需提供此路徑一次，後續執行時會預先填入。
- 若您打算使用 **Agent Platform SDK** 進行評估，請依 [Evaluate your agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents.md.txt) 的說明初始化用戶端。

### 遙測需求

離線評估要求您的代理程式匯出特定的 OpenTelemetry 訊號，以提供評估所需的脈絡。這些需求與 [Online Monitors](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-online.md.txt#telemetry-requirements) 的需求相同：

1. **Invoke agent span**：必須包含下列屬性：

   - `gen_ai.agent.name`：代理程式的識別碼。
   - `gen_ai.agent.description`：代理程式用途的簡短說明。
   - `gen_ai.conversation.id`：特定對話工作階段的唯一識別碼。
2. **Inference events**：`gen_ai.client.inference.operation.details` 事件必須擷取：

   - `gen_ai.input.messages`：傳送給代理程式的提示詞。
   - `gen_ai.output.messages`：代理程式產生的回應。
   - `gen_ai.system_instructions`：底層的系統提示詞。
   - `gen_ai.tool.definitions`：代理程式可用工具的中繼資料。

若您使用 **Agent Development Kit**，必須設定下列環境變數來啟用這些遙測功能：

```bash
OTEL_SEMCONV_STABILITY_OPT_IN='gen_ai_latest_experimental'
OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT='EVENT_ONLY'
```

#### 在 Cloud Storage 中記錄媒體

若您的代理程式使用多模態資料（例如圖片或大型文件），建議將輸入與輸出記錄在 **Cloud Storage** 值區中，而不是直接嵌入 trace spans。設定下列環境變數以啟用此功能：

```bash
OTEL_INSTRUMENTATION_GENAI_UPLOAD_FORMAT='jsonl'
OTEL_INSTRUMENTATION_GENAI_COMPLETION_HOOK='upload'
OTEL_INSTRUMENTATION_GENAI_UPLOAD_BASE_PATH='gs://STORAGE_BUCKET_NAME/PATH'
```

詳情請參閱 [Collect multimodal prompts and responses](https://docs.cloud.google.com/stackdriver/docs/instrumentation/collect-view-multimodal-prompts-responses.md.txt)。

## **從 registry 建立評估**

1. 在 Google Cloud console 中，前往 **Agent Platform \> Agents \> Evaluation** 頁面。


   [前往 Evaluation](https://console.cloud.google.com/agent-platform/agent-evaluation)

   <br />

2. 按一下 **New evaluation**。

3. 依您的評估目標，選取 **Traces** 或 **Sessions** 分頁。

4. 使用篩選圖示與時間選擇器篩選資料（例如依 **Version** 或「Last 2 weeks」），並選取您要評估的特定 ID。

5. 按一下 **Continue**。

6. （選用）在 **Evaluation name** 欄位中，輸入評估的名稱，或使用預先填入的預設值。

7. 在 **Output private data path** 欄位中，輸入您的 **Cloud Storage** 值區 URI。首次使用後，此路徑會在後續執行時預先填入。

8. 依預設，四項核心指標都會加入。您可以視需要新增或移除指標。

9. 按一下 **Evaluate agent**。

## 評估單一 trace 或 session

在檢查個別執行路徑時，您可以直接觸發評估：

1. 在 Google Cloud console 中，前往 **Agent Platform \> Agents** 頁面。
2. 在左側導覽選單中，選取 **Deployments**。
3. 選取您的代理程式。[前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)

4. 選取 **Traces** 分頁。
5. 按一下 **Session view** 或 **Trace view** 以檢查執行路徑。
6. 從表格中選取特定列，以開啟詳細資訊面板。
7. 選取 **Evaluation** 分頁。
8. 若該 trace 或 session 尚未評估，按一下 **Evaluate** 以執行臨時評估。

## 查看評估結果

評估完成後，您可以分析結果，找出效能落差與系統性問題：

- **查看某次執行的結果：** 在 Google Cloud console 中，前往 **Agent Platform \> Agents \> Evaluation** 頁面並選取 **Evaluations** 分頁。按一下評估名稱以查看詳細報告。

  [前往 Evaluation](https://console.cloud.google.com/agent-platform/agent-evaluation)
- **深入查看 traces：** 在結果報告中，按一下任一列即可直接前往相關聯的 trace，檢查分數背後的推理（rationales）。

詳情請參閱 [Analyze evaluation results](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/view-results.md.txt)。
