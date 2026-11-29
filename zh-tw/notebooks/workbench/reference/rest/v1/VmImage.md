---
title: "VmImage"
original_title: "VmImage"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/VmImage"
lastmod: "2026-10-05T21:20:50+00:00"
---

自訂 Compute Engine 虛擬機器映像的定義，用於啟動環境直接安裝在 VM 上的筆記本執行個體。

| JSON representation |
|---|
| ``` { "project": string, // The following is a list of mutually exclusive fields. At most one of the // fields will be set in a response: "imageName": string, "imageFamily": string // End of mutually exclusive fields. } ``` |

| Fields ||
|---|---|
| `project` | `string` 必填。此 VM 映像所屬的 Google Cloud 專案名稱。格式：`{projectId}` |
| 外部 Compute Engine VM 映像的參照。以下是互斥欄位清單。在回應中最多只會設定其中一個欄位： ||
| `imageName` | `string` 使用 VM 映像名稱尋找映像。 |
| `imageFamily` | `string` 使用此 VM 映像系列尋找映像；將使用此系列中最新的映像。 |
| 互斥欄位結束。 ||
