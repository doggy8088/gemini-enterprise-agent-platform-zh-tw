---
title: "PipelineState"
original_title: "PipelineState"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PipelineState"
lastmod: "2026-06-09T17:56:40+00:00"
---

# PipelineState

描述管線的狀態。

| 列舉 ||
|---|---|
| `PIPELINE_STATE_UNSPECIFIED` | 管線狀態未指定。 |
| `PIPELINE_STATE_QUEUED` | 管線已建立或已繼續，處理尚未開始。 |
| `PIPELINE_STATE_PENDING` | 服務正在準備執行管線。 |
| `PIPELINE_STATE_RUNNING` | 管線正在執行中。 |
| `PIPELINE_STATE_SUCCEEDED` | 管線已成功完成。 |
| `PIPELINE_STATE_FAILED` | 管線失敗。 |
| `PIPELINE_STATE_CANCELLING` | 管線正在取消中。自此狀態起，管線只能進入 PIPELINE_STATE_SUCCEEDED、PIPELINE_STATE_FAILED 或 PIPELINE_STATE_CANCELLED。 |
| `PIPELINE_STATE_CANCELLED` | 管線已被取消。 |
| `PIPELINE_STATE_PAUSED` | 管線已停止，可以繼續。 |
