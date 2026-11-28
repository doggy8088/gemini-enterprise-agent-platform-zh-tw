---
title: "手動將資料記錄到 TensorBoard"
original_title: "TensorBoard manually log data"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-manually-log-data"
lastmod: "2026-11-20T00:25:38+00:00"
---

TensorBoard 時間序列指標可以透過 Vertex AI Experiments 執行手動記錄。這些指標會在
Vertex AI Experiments 控制台中視覺化，或在您的 Vertex AI TensorBoard
實驗 Web 應用程式中呈現。

如需記錄指標與參數的詳細資訊，請參閱
[手動將資料記錄到實驗執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/log-data.md.txt)。

### Python

    from typing import Dict, Optional

    from google.cloud import aiplatform
    from google.protobuf import timestamp_pb2


    def log_time_series_metrics_sample(
        experiment_name: str,
        run_name: str,
        metrics: Dict[str, float],
        step: Optional[int],
        wall_time: Optional[timestamp_pb2.Timestamp],
        project: str,
        location: str,
    ):
        aiplatform.init(experiment=experiment_name, project=project, location=location)

        aiplatform.start_run(run=run_name, resume=True)

        aiplatform.log_time_series_metrics(metrics=metrics, step=step, wall_time=wall_time)

- `experiment_name`：為您的實驗提供名稱。
- `run_name`：提供執行名稱。
- `metrics`：字典，其中鍵為指標名稱、值為指標值。
- `step`：選用。此資料點在執行中的步驟索引。
- `wall_time`：選用。最終使用者產生此資料點時的實際時間戳記。若未提供，`wall_time` 會依 `time.time()` 的值產生。
- `project`：。您可以在 Google Cloud 控制台的[歡迎](https://console.cloud.google.com/welcome)頁面找到這些 ID。  
- `location`：實驗與 TensorBoard 執行個體的位置。若實驗或 TensorBoard 尚不存在，將在此位置建立。
