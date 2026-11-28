---
title: "品質快訊"
original_title: "Quality Alerts"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/quality-alerts"
lastmod: "2026-11-20T00:25:09+00:00"
---

當代理程式的效能低於定義的門檻時，品質快訊會通知您。您可以使用這些快訊來偵測**品質偏移**——也就是代理程式效能隨時間出現的可觀察下降。即使底層模型保持不變，也可能發生這種下降，原因通常是真實世界使用者行為的變化、資料模式的演變，或複雜提示詞鏈中的細微互動。

<br />

> [!NOTE]
> **為什麼要使用品質快訊？**
>
> - **自動偵測：** 無需手動抽查即可識別效能下降。
> - **主動回應：** 透過 Slack、電子郵件或 Pub/Sub 收到通知。
> - **可追溯性：** 將快訊政策直接連結回造成偏移的特定追蹤記錄。

<br />

當您設定 **Online Monitor** 時，系統會自動將數值評估分數匯出至 Cloud Monitoring。這些指標會在 Cloud Monitoring 中觸發**事件**。接著您可以建立**快訊政策**，在出現品質問題時通知您的團隊。

您可以為特定監控器建立具針對性的快訊政策：

1. 在 Google Cloud 控制台中，前往 **Agent Platform \> Agents** 頁面。
2. 在左側導覽選單中，選取 **Evaluation**。


   [前往 Evaluation](https://console.cloud.google.com/agent-platform/agent-evaluation)

   <br />

3. 選取 **Online monitors** 分頁。按一下某個監控器的 **More options**，然後選取 **Create alerting policy**。

4. 查看該監控器可用的 **Alerting policy templates**。

5. 選取您要啟用的範本。系統會為監控器上設定的每個指標提供一個範本。

6. **設定通知：** 選取您的 **Notification Channels**。如果您取消勾選 **Use notification channels**，系統仍會執行檢查，但不會主動通知使用者。您仍可在 **Monitoring \> Alerting** 頁面查看已觸發的事件。

7. 按一下 **Create**。

## 從資訊主頁建立建議快訊

Evaluation Dashboard 提供了一個捷徑，可為所有使用中的監控器啟用廣泛的品質防護機制：

1. 在 Google Cloud 控制台中，前往 **Agent Platform \> Agents** 頁面。
2. 在左側導覽選單中，選取 **Deployments**，然後選取您的代理程式。


   [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)

   <br />

3. 選取 **Dashboard** 分頁，然後選取 **Evaluation** 子區段。

4. 按一下右上角的 **Recommended Alerts** 按鈕。

5. 查看可用的範本，例如：

   - **Online Monitor - Low evaluation score：** 如果某個監控器的彙總分數過低，就會觸發。
   - **Individual Metric Alerts：** 針對 **Task Success** 或 **Tool Use Quality** 等指標的特定門檻。
6. 選取範本與通知管道，然後按一下
   **Create**。

## 以程式方式建立快訊

對於大規模部署，您可以使用 `gcloud` CLI 或 Cloud Monitoring API 來設定品質快訊。

### 使用 gcloud

從 JSON 或 YAML 設定檔建立快訊政策：

```bash
gcloud monitoring policies create --policy-from-file="policy.yaml"
```

以下是一個範例 `policy.yaml`，當平均 **Task Success** 分數在 30 分鐘的時間範圍內低於 80% 時就會觸發：

```yaml
displayName: "Low Task Success Score"
conditions:
- displayName: "Task Success < 0.8"
  conditionThreshold:
    filter: >
      metric.type="aiplatform.googleapis.com/online_evaluator/scores"
      AND metric.labels.evaluation_metric_name="task_success"
    comparison: COMPARISON_LT
    thresholdValue: 0.8
    duration: 1800s
    aggregations:
    - alignmentPeriod: 60s
      perSeriesAligner: ALIGN_MEAN
combiner: OR
enabled: true
notificationChannels:
- "projects/YOUR_PROJECT_ID/notificationChannels/CHANNEL_ID"
```

### 使用 Agent Platform SDK

```python
from google.cloud import monitoring_v3

client = monitoring_v3.AlertPolicyServiceClient()
project_name = f"projects/YOUR_PROJECT_ID"

policy = {
    "display_name": "Agent Quality Drift",
    "conditions": [{
        "display_name": "Low Evaluation Score",
        "condition_threshold": {
            "filter": (
                'metric.type="aiplatform.googleapis.com/online_evaluator/scores"'
            ),
            "comparison": monitoring_v3.ComparisonType.COMPARISON_LT,
            "threshold_value": 0.7,
            "duration": {"seconds": 3600},
            "aggregations": [{
                "alignment_period": {"seconds": 60},
                "per_series_aligner": monitoring_v3.Aggregation.Aligner.ALIGN_MEAN,
            }],
        },
    }],
    "combiner": monitoring_v3.AlertPolicy.ConditionCombinerType.OR,
    "enabled": True,
}

response = client.create_alert_policy(name=project_name, alert_policy=policy)
print(f"Created alerting policy {response.name}")
```

## 管理快訊政策

使用 **Cloud Monitoring** 控制台查看您的快訊政策所在位置，並微調其設定。每個事件都包含相關 Online Monitor 的標籤，協助您調查根本原因。


[前往 Alerting](https://console.cloud.google.com/monitoring/alerting)
