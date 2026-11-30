---
title: "JobState"
original_title: "JobState"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/JobState"
lastmod: "2026-06-09T17:56:58+00:00"
---

# JobState

描述工作的狀態。

| 列舉 ||
|---|---|
| `JOB_STATE_UNSPECIFIED` | 未指定工作狀態。 |
| `JOB_STATE_QUEUED` | 工作剛建立或已恢復，但處理尚未開始。 |
| `JOB_STATE_PENDING` | 服務正在準備執行工作。 |
| `JOB_STATE_RUNNING` | 工作進行中。 |
| `JOB_STATE_SUCCEEDED` | 工作已順利完成。 |
| `JOB_STATE_FAILED` | 工作失敗。 |
| `JOB_STATE_CANCELLING` | 工作正在取消。自此狀態起，工作只能轉為 `JOB_STATE_SUCCEEDED`、`JOB_STATE_FAILED` 或 `JOB_STATE_CANCELLED`。 |
| `JOB_STATE_CANCELLED` | 工作已取消。 |
| `JOB_STATE_PAUSED` | 工作已停止，可以恢復。 |
| `JOB_STATE_EXPIRED` | 工作已過期。 |
| `JOB_STATE_UPDATING` | 工作正在更新。只有處於 `RUNNING` 狀態的工作可以更新。更新後，工作會回到 `RUNNING` 狀態。 |
| `JOB_STATE_PARTIALLY_SUCCEEDED` | 工作部分成功，部分結果可能因錯誤而缺失。 |
