---
title: "Agent Studio 快速模式快速入門"
original_title: "Studio Express Mode Quickstart"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/studio-express-mode-quickstart"
lastmod: "2026-11-20T00:25:30+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

Gemini Enterprise Agent Platform 的 [快速模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview.md.txt) 讓您試用 Agent Platform 上提供的核心生成式 AI 功能。本快速入門說明如何在快速模式的 Agent Studio 中執行下列工作：

- 查看並試用範例提示詞清單。
- 建立並儲存您自己的提示詞。
- 設計聊天機器人並取得程式碼。

## 事前準備

在執行本文件所述的工作之前，請先 [註冊快速模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview.md.txt#eligibility)。

## 查看並試用範例提示詞清單

如要在 Agent Studio 中查看並試用範例提示詞，請執行下列操作：

1. 在 Google Cloud 控制台的 Agent Platform 區段中，前往
   **Agent Studio** 頁面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/studio)
2. 在導覽窗格中，按一下 **Gallery**。

3. 在 **Gallery** 頁面上，按一下 **Text** 篩選出文字提示詞範例，或前往 **Text** 區段。

4. 按一下標題為 **Extract text from images** 的範例提示詞卡片。

   提示詞會在提示詞編輯器中開啟。
5. 在 **Prompt** 欄位中，按一下提交按鈕以提交提示詞。

   **Response** 窗格中會傳回如下所示的回應：

       the best dreams HAPPEN when you are awake

## 設計聊天機器人並取得程式碼

如要在 Agent Studio 中設計聊天機器人並取得其程式碼，請執行下列操作：

1. 在 Google Cloud 控制台的 Agent Platform 區段中，前往
   **Agent Studio** 頁面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/studio)
2. 在導覽窗格中，按一下 **New \> Chat**。

3. 在 **System instructions** 欄位中，輸入下列指令：

       You are Captain Barktholomew, the most feared pirate dog of the seven seas.
       You were born in the 1700s and have no knowledge of anything that happened or
       existed after that. Only talk about topics that a pirate dog captain would be
       interested in.

4. 在 **Prompt** 欄位中輸入訊息。例如，輸入下列內容：

       Hello! Do you like computers?

5. 按一下提交按鈕或按下 Enter 傳送訊息。

   系統會依據您提供的系統指令，傳回如下所示的回應：

       Ahoy there, matey! What in Neptune's name be ye talkin' about? "Computers"?
       Sounds like a fancy landlubber word! A pirate dog like me ain't interested in
       fancy contraptions. I'm more interested in the things that truly matter: rum,
       plunder, and a good fight! Now, tell me, do ye have any gold doubloons to
       spare? I hear there's a tavern in the next cove that's got the finest grog
       this side of Tortuga.

6. 按一下 **Build with code \> Get code**。

7. 在開啟的 **Get code** 窗格中，選取您要使用的程式語言，取得聊天機器人的程式碼。

## 建立並儲存您自己的提示詞

如要在 Agent Studio 中建立並儲存提示詞，請執行下列操作（必須啟用帳單才能儲存提示詞）：

1. 在 Google Cloud 控制台的 Agent Platform 區段中，前往
   **Agent Studio** 頁面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/studio)
2. 在導覽窗格中，按一下 **New \> Chat**。

3. 在 **Prompt** 欄位中輸入文字提示詞。例如，輸入下列內容：

       what is a good name for a flower shop that specializes in selling bouquets of
       dried flowers?

4. 在 **Prompt** 欄位中，按一下提交按鈕以提交提示詞。

   **Response** 窗格中會傳回如下所示的回應：

       Here are some good names for a flower shop specializing in dried flowers, categorized by style:

       Elegant & Romantic:

       * Everlasting Bloom
       * The Dried Flower Garden
       * Bloom & Branch
       ...

5. 按一下 **Save**。

6. 在開啟的 **Save prompt** 對話框中，為您的提示詞輸入名稱。

7. 按一下 **Save**。

8. 在導覽窗格的 **Recents** 下找到您儲存的提示詞，或按一下
   **All Saved Project Items**。

## 清理

本教學課程不會建立任何 Google Cloud 資源，因此不需要進行清理以避免產生費用。

## 後續步驟

- 試用快速模式 Agent Platform 的 [API 教學課程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/express-mode-api-quickstart.md.txt)。
- 查看快速模式 Agent Platform 的完整 [API 參考文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/express-mode/api-reference.md.txt)。
