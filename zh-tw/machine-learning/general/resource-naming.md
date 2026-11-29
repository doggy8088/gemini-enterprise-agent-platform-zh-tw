---
title: "資源命名"
original_title: "Resource Naming"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/resource-naming"
lastmod: "2026-11-20T00:25:16+00:00"
---

您必須為所建立的每一個 Gemini Enterprise Agent Platform 模型和
端點指定名稱。命名
規則對這兩類資源都一致。每個名稱：

- 只能包含字母、數字、連字號和底線。
- 區分大小寫。
- 必須以字母開頭。
- 長度不得超過 128 個字元。

您應該建立能在資源清單中加以區分，或能依其所用資料集加以識別的名稱，例如：

- `USE_CASE-a-v1-model`
- `USE_CASE-a-v1-endpoint`
- `USE_CASE-a-v1-pipeline`
- `OWNER_NAME-USE_CASE-a-v1-model`
