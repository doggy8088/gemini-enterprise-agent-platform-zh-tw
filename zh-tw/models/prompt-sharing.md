---
title: "提示詞共用"
original_title: "Prompt sharing"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompt-sharing"
lastmod: "2026-11-20T00:25:09+00:00"
---

本文件說明如何在 Agent Studio 中儲存及共用提示詞。
共用提示詞能讓您與團隊成員協作、確保一致性，並為各種工作建立有效的提示詞庫。

共用的運作方式如下：

- 根據預設，所有 Gemini Enterprise Agent Platform 使用者（`roles/aiplatform.user`）都能完整存取專案中所有已儲存的
  提示詞。除非組織或專案對提示詞或資料集等特定資源設有限制，
  否則無須將已儲存的提示詞共用給專案中的其他使用者。

- Agent Platform 管理員（`roles/aiplatform.admin`）可以共用
  任何提示詞，Agent Platform 使用者則可以共用自己建立的提示詞。

- 只有 Agent Platform 使用者可以共用提示詞。若外部使用者
  受邀協作某個提示詞，他們無法將該提示詞再共用給
  其他使用者。

- 提示詞共用是以單一提示詞為單位，而非以專案為單位。受邀使用者只能存取
  受邀協作的提示詞，無法存取專案中的其他提示詞。

## 儲存提示詞

如要儲存提示詞供日後使用或共用：

1. 前往 Agent Studio。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal)
2. 撰寫新提示詞或開啟現有提示詞，然後按一下
   send「Submit」。

3. 按一下「Save」按鈕。

## 共用已儲存的提示詞

如要共用已儲存的提示詞：

1. 在 Agent Studio 中，前往 **Prompt management** 或
   **Chat playground**

   [前往 Prompt management](https://console.cloud.google.com/agent-platform/studio/saved-prompts)

   [前往 Chat playground](https://console.cloud.google.com/agent-platform/studio/multimodal)
2. 開啟已儲存的提示詞，然後按一下
   **Share** 按鈕。

   若提示詞共用成功啟用，您會看到類似以下的視窗：

   ![提示詞共用視窗](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/prompt-sharing.png)

   提示詞共用後，受共用提示詞的收件者會收到
   類似以下的電子郵件通知：

   ![提示詞共用電子郵件](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/prompt-sharing-email.png)

## 停止共用提示詞

如要撤銷提示詞的存取權：

1. 開啟已儲存的提示詞，然後按一下 **Share** 按鈕。

2. 在主體旁邊選取 **Remove**，然後按一下 **Save**。

   ![停止共用提示詞](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/prompt-sharing-stop-sharing.png)

   請注意，刪除已儲存的提示詞會自動移除所有共用對象的存取權。

## 後續步驟

總覽

### [Agent Studio 功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/agent-studio-capabilities.md.txt)


Agent Studio 中實作的關鍵功能，有助於將創新想法轉化為生成式 AI 解決方案。

指南

### [從 Google AI Studio 遷移至 Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/migrate-google-ai.md.txt)


如何將 Google AI Studio 專案遷移至 Agent Studio 的相關資訊。

教學課程

### [將 Agent Studio 提示詞部署為網頁應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/deploy-vais-prompt.md.txt)


瞭解如何使用 Agent Studio 建立含有提示詞變數的提示詞；將提示詞部署為網頁應用程式；以及部署、監控及測試您的應用程式。
