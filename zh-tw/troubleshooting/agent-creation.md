---
title: "建立代理程式"
original_title: "Agent Creation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-creation"
lastmod: "2026-11-20T00:25:09+00:00"
---

本文件說明如何解決您在[建立代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-agent.md.txt)時可能遇到的錯誤。

## 內容生成錯誤

**問題**：

您收到類似以下的錯誤訊息：

    ValueError: Cannot get the Candidate text.
    Response candidate content part has no text.

**可能原因**：

此錯誤可能是因為您使用的 `langchain-google-vertexai` 版本與 `google-cloud-aiplatform` 不相容所致。需要 `langchain-google-vertexai` 版本 `1.0.2` 或更新版本。若要查看您正在使用的版本，請在終端機中執行以下指令：

```bash
pip show langchain-google-vertexai
```

**建議解決方式**：

安裝 `langchain-google-vertexai` 版本 `1.0.2`。此版本包含與 `google-cloud-aiplatform` 搭配運作所需的 [LangChain 工具呼叫](https://github.com/langchain-ai/langchain-google/pull/166)更新。若要更新您的 `langchain-google-vertexai` 版本，請在終端機中執行以下指令：

```bash
pip install langchain-google-vertexai --upgrade
```

執行更新指令後，在終端機中執行以下指令，確認您使用的是版本 `1.0.2` 或更新版本：

```bash
pip show langchain-google-vertexai
```

如果您是在筆記本執行個體中（例如 Jupyter、Colab 或 Workbench），可能需要重新啟動執行階段，才能使用更新後的套件。

## 自備容器（BYOC）首次建立錯誤

**問題**：

您第一次在目前所在的區域，透過 Google Cloud 專案中的 [BYOC](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#from-container-image) 部署代理程式，並收到類似以下的錯誤訊息：

    Reasoning Engine resource <reasoning-engine-id> failed to start and cannot serve traffic.

**可能原因**：

失敗很可能是 Gemini Enterprise Agent Platform 上 Agent Runtime 內部 IAM 佈建所致。這些變更需要一些時間才能完成並傳播。

**建議解決方式**：

重新嘗試相同的代理程式部署請求，即可成功。
