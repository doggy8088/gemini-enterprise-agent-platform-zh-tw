---
title: "管理已部署的代理程式"
original_title: "Managing Deployed Agents"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/managing-deployed-agents"
lastmod: "2026-11-20T00:25:24+00:00"
---

本文件說明如何解決您在[管理已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt)時可能遇到的錯誤。

## 篩選代理程式清單時發生錯誤

**問題**：

您收到類似以下的錯誤訊息：

    InvalidArgument: 400 Provided filter is not valid.

**可能原因**：

您的篩選條件格式不正確。

**建議解決方法**：

請更新篩選條件的格式，使其格式正確。舉例來說，您可能使用以下方式依顯示名稱篩選。這個篩選條件的格式不正確，因為缺少引號：

```python
from vertexai import agent_engines

agent_engines.list(filter=f'display_name={DISPLAY_NAME}')
```

在這種情況下，請將 `{DISPLAY_NAME}` 以雙引號括住：

```python
from vertexai import agent_engines

agent_engines.list(filter=f'display_name="{DISPLAY_NAME}"')
```
