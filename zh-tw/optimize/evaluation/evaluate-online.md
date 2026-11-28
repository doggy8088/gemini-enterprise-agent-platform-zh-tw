---
title: "線上評估"
original_title: "Online evaluation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-online"
lastmod: "2026-11-20T00:25:38+00:00"
---

線上監控可讓您在生產環境中持續評估代理程式的品質。這種主動的做法有助於您發現 **quality drift**（品質漂移）——即代理程式效能隨時間可觀察到的下降——其成因可能是使用者行為或外部資料的變化。透過設定 **Online Monitors**，您可以使用預先定義與自訂指標，以非同步方式為即時 traces 評分，確保您的代理程式保持可靠，並符合您的效能標準。

## 事前準備

若要為您的代理程式啟用線上監控，請確認符合下列需求：

- 依 [Deploy an agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt) 的說明部署您的代理程式。
- 確認您的專案已啟用 **Cloud Trace**。
- （選用）若您打算以程式化方式建立 monitors，請參閱 [Evaluate your agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents.md.txt) 頁面中的 **Agent Platform SDK** 初始化說明。

> [!CAUTION]
> **Security Disclosure：** 線上評估仰賴專案層級的服務帳戶（P4SA）。任何有權建立 `OnlineEvaluator` 的使用者，都可以將其附加到同一專案內的任何代理程式。為避免潛在的權限提升，請確保 `OnlineEvaluator` 的建立僅限授權的管理員。

### 遙測需求

線上監控要求您的代理程式匯出特定的 OpenTelemetry 訊號，以提供評估所需的脈絡：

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

## 線上 monitors 的運作方式

Online Monitors 在排程的評估迴圈上執行，通常每 10 分鐘一次。迴圈的步驟如下：

1. **Query：** 依您的篩選條件，從 **Cloud Trace** 與 **Cloud Logging** 取樣資料。
2. **Evaluate：** 使用 **Gemini Enterprise Agent Platform** Evaluation Service 執行已設定的指標。
3. **Report：** 將結果寫回 **Cloud Logging**，並將數值分數匯出至 **Cloud Monitoring**。

## 建立線上 monitor

1. 在 Google Cloud console 中，前往 **Agent Platform \> Agents \> Evaluation** 頁面。


   [前往 Evaluation](https://console.cloud.google.com/agent-platform/agent-evaluation)

   <br />

2. 選取 **Online monitors** 分頁，並按一下 **New monitor**。

3. **Specify Filter Traces：**

   - **Agent engine：** 從下拉式選單中選取您要監控的代理程式。
   - **Filter criteria：** 選擇要評估該代理程式的 **All traces**，或套用特定的 **Filter criteria**。
4. **Define Filter Criteria**（若使用篩選過的 traces）：

   - **Initial Inspection：** 選取時間範圍（例如 **Last 1 day**），預覽您的篩選條件所比對到的生產 traces。
   - **Filters：** 輸入條件以鎖定特定流量。您可以依 `Duration`（例如 `Duration > 2`）或 `Token usage` 等屬性篩選。
5. **Configure Metrics：** 加入您要持續追蹤的指標，例如 **Safety**。

6. **Set Sampling：**

   - **Sampling percentage：** 定義應評估的即時流量百分比。
   - **Max samples per run：** 設定上限以管理評估成本。
7. 按一下 **Create**。

## 管理 monitors

建立 monitor 後，您可以從 **Online monitors** 清單中管理它：

- **Status Toggle：** 按一下 **More options** 並選取 **Enable** 或 **Disable**，即可暫停評估而不刪除設定。
- **Pause and Resume：** 使用 **More options** 暫時停止評估。
- **Duplicate：** 以現有 monitor 預先填入的設定建立新的 monitor。
- **View Traces：** 按一下 monitor 的 **Sampled traces** 欄中的 **View traces** 連結，即可直接前往代理程式 **Traces** 分頁中篩選過的 traces。

## 在可觀測性資訊主頁中查看結果

若要將您的評估指標與其他效能訊號並列查看：

1. 在 Google Cloud console 中，前往 **Agent Platform \> Agents** 頁面。
2. 在左側導覽選單中，選取 **Deployments**。
3. 選取您的代理程式。


   [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)

   <br />

4. 在 **Dashboard** 檢視中，選取 **Evaluation** 子區段，即可查看您已設定指標的時間序列圖表，例如回應品質、安全性與幻覺率。

## 查看個別 traces 的結果

您也可以直接在 traces 檢視中，檢查特定對話的評估結果：

1. 在 Google Cloud console 中，前往代理程式的 **Traces** 分頁。
2. 從表格中選取 session 或 trace，以開啟詳細資訊面板。
3. 選取 **Evaluation** 分頁，即可查看該次互動的分數與推理（rationales）。

## 疑難排解線上 monitors

> [!WARNING]
> **Warning：** 您在專案中建立的第一個 Online Monitor 可能會暫時顯示 **Failed** 狀態，並附帶「permission denied」訊息。這是因為專案層級服務帳戶（P4SA）的權限需要幾分鐘才能傳播。無需採取任何行動：monitor 會繼續依排程執行，並在一次成功的評估執行後自動回到 **Active**。若 30 分鐘後狀態仍為 **Failed**，請確認服務帳戶的 IAM 角色。

若您的 Online Monitor 已啟用，但資訊主頁中沒有出現任何結果：

1. **Verify Telemetry：** 確認您的代理程式正確匯出所需的 OpenTelemetry spans 與 events。檢查 **Cloud Trace**，確認即時 traces 是否包含 `gen_ai.` 屬性。
2. **Check Filters：** 檢視您的 monitor 篩選條件。使用 **Initial Inspection** 功能，確認您的篩選條件與生產流量相符。
3. **Check Internal Logs：** Online Monitors 會將診斷資訊寫入 **Cloud Logging**。若評估失敗，會產生錯誤記錄。您可以在 **Logs Explorer** 中搜尋您的 monitor ID，或搜尋特定的 traces 與代理程式來找到這些記錄：

   ```bash
   resource.labels.online_evaluator="projects/YOUR_PROJECT_ID/locations/YOUR_REGION/onlineEvaluators/YOUR_MONITOR_ID"
   # Or search by trace or agent
   labels.trace="YOUR_TRACE_ID"
   labels.reasoning_engine_id="YOUR_AGENT_ID"
   ```
