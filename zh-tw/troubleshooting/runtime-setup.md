---
title: "Runtime 設定"
original_title: "Runtime Setup"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/runtime-setup"
lastmod: "2026-11-20T00:25:16+00:00"
---

本文件說明如何解決您在為 Agent Runtime [設定環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt)時可能遇到的錯誤，內容涵蓋套件匯入問題的疑難排解步驟。

## 匯入 Agent Platform SDK 時發生錯誤

如果您無法匯入適用於 Python 的 Agent Platform SDK，可能是由下列其中一個問題所造成：

### Agent Platform SDK for Python 版本過舊

**問題**：

您收到類似以下的錯誤訊息：

    ImportError: cannot import name 'reasoning_engines' from 'vertexai.preview'

或

    ImportError: cannot import name 'agent_angines' from 'vertexai'

**可能原因**：

如果您的 `google-cloud-aiplatform` 套件版本早於 `1.82.0`（適用於 `agent_engines`）或 `1.47.0`（適用於 `reasoning_engines`），就可能發生此問題。如需檢查 `google-cloud-aiplatform` 套件的版本，請在終端機中執行下列指令：

```bash
pip show google-cloud-aiplatform
```

**建議解決方法**：

請在終端機中執行下列指令，更新您的 `google-cloud-aiplatform` 套件：

```bash
pip install google-cloud-aiplatform --upgrade
```

執行下列指令，確認更新後的版本為 `1.82.0` 或更新版本：

```bash
pip show google-cloud-aiplatform
```

如果您是在筆記本執行個體中操作（例如 Jupyter、Colab 或 Workbench），可能需要重新啟動執行階段，才能使用更新後的套件。

## 401 授權錯誤

**問題**：

您收到類似以下的錯誤訊息：

    Error Code: "401"
    Error Details: "Context-Aware Access requirements are not met"

OR

    Agent Engine Error: An error occurred during invocation. Exception: API request failed with status 401:
    Request had invalid authentication credentials. Expected OAuth 2 access token, login cookie or other valid authentication credential.

**可能原因**：

預設情況下，當您在 Agent Runtime 中使用 Agent Identity 時，會使用憑證綁定的存取 token 進行驗證，以防止 token 遭竊。401 錯誤可能在執行階段於下列兩種情境之一發生：

1. 使用者或代理程式嘗試在核發情境之外使用存取 token，例如在代理程式之間傳遞 token。
2. 代理程式呼叫與 mTLS 不相容的 API 端點，例如使用 telemetry.googleapis.com 而非 telemetry.mtls.googleapis.com。

**建議解決方法**：

對於情境 #1，如果您有在代理程式之間共用 token 的正當理由，可以選擇退出預設的 Context-Aware Access (CAA) 政策。此操作強烈不建議，因為會使代理程式容易遭受憑證竊取。

建立 Agent Runtime 執行個體時，設定下列環境變數，即可退出預設的 CAA 政策：

```python
config={
  "env_vars": {
    "GOOGLE_API_PREVENT_AGENT_TOKEN_SHARING_FOR_GCP_SERVICES": False,
  }
}
```

對於情境 #2，您同樣可以將 `GOOGLE_API_PREVENT_AGENT_TOKEN_SHARING_FOR_GCP_SERVICES` 變數設為 `False`，讓代理程式使用非 mTLS 的 API 端點，作為暫時的因應措施。在這種情況下，根本問題可能是 ADK 的已知問題。
