---
title: "快速入門"
original_title: "Quickstart"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/quickstart"
lastmod: "2026-11-23T22:54:20+00:00"
---

您可以使用 [Agent Studio](https://console.cloud.google.com/agent-platform/studio/) 為 Google 的
[Gemini](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt) 大型語言模型（LLM），以及
合作夥伴與開放模型設計、測試及管理提示詞。Agent Studio 支援在 Agent Platform 上以
[模型即服務（MaaS）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models.md.txt)
形式提供的特定合作夥伴與開放模型，
例如 Anthropic Claude 模型與 Meta 的 Llama 模型。

> [!NOTE]
> **注意：**首次使用合作夥伴與開放模型時，Agent Platform 會提示您接受供應商的條款與條件。每個合作夥伴與開放模型供應商都必須完成一次此程序，才能開始使用他們的模型。

在本快速入門中，您將進行以下操作：

- 使用生成式 AI 提示詞庫中的範例，將下列提示詞傳送至 Agent Platform API：
  - 摘要文字提示詞
  - 程式碼生成提示詞
- 查看用來生成回應的程式碼

## Agent Studio 中的範例提示詞

提示詞是以自然語言向語言模型提出的請求，
模型會據此生成回應。提示詞可以包含問題、指示、上下文
資訊、
[少樣本範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/introduction-prompt-design.md.txt#few_shot_examples)，
以及供模型補完的部分輸入內容。模型收到提示詞後，
會依所用模型的類型，生成文字、嵌入、程式碼、
圖片、影片、音樂等內容。

[Agent Studio](https://console.cloud.google.com/agent-platform/studio/)
[提示詞庫](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/prompt-gallery.md.txt) 中的範例提示詞皆經過預先設計，旨在
協助展示模型的功能。每個提示詞都已預先設定指定的
模型與參數值，您只要開啟範例提示詞並按一下
**Submit**，即可生成回應。

## 使用摘要文字提示詞測試 Gemini 模型

將摘要文字提示詞傳送至 Agent Platform API。摘要
任務會從文字中擷取最重要的資訊。您可以在
提示詞中提供資訊，協助模型建立摘要，也可以要求模型
自行建立摘要。

1. 在 Google Cloud 控制台的 Agent Platform
   區段中，前往 **Prompt Gallery** 頁面。  

   [前往 Prompt Gallery](https://console.cloud.google.com/agent-platform/studio/prompt-gallery)

2. 在 **Tasks** 下拉式選單中，選取 **Summarize**。

3. 開啟 **Audio Summarization** 卡片。

   這個範例提示詞包含一個音訊檔案，並要求以條列清單形式摘要檔案
   內容。
4. 請注意，在設定面板中，模型的預設值設為
   **gemini-3.7-flash**。您可以在
   **Model settings** 面板中選擇其他 Gemini 模型。

5. 按一下 **Submit** 以生成
   摘要。

   輸出內容會顯示在回應中。
6. 如要查看用來生成逐字稿
   摘要的 Gemini Enterprise Agent Platform 程式碼，請按一下 **Code**。

   在 **Get code** 面板中，您可以選擇偏好的語言來取得
   提示詞的範例程式碼，也可以將 Python 程式碼開啟於
   Colab Enterprise 筆記本中。

## 使用程式碼生成提示詞測試 Gemini 模型

將程式碼生成提示詞傳送至 Agent Platform API。程式碼生成任務
會使用自然語言描述來生成程式碼。

1. 在 Google Cloud 控制台的 Agent Platform
   區段中，前往 **Prompt Gallery** 頁面。  

   [前往 Prompt Gallery](https://console.cloud.google.com/agent-platform/studio/prompt-gallery)

2. 在 **Tasks** 下拉式選單中，選取 **Code**。

3. 開啟 **Generate code from comments** 卡片。

   這個範例提示詞包含一項 [系統指示](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction.md.txt)，
   用來告訴模型應如何回應，以及一些未完成的 Java 方法。
4. 請注意，在設定面板中，模型的預設值設為
   **gemini-3.7-flash**。您可以在
   **Model settings** 面板中選擇其他 Gemini 模型。

5. 如要透過在標示為
   `<WRITE CODE HERE>` 的區域生成程式碼來完成每個方法，請按一下 **Submit**。

   輸出內容會顯示在回應中。
6. 如要查看用來生成程式碼的 Gemini Enterprise Agent Platform 程式碼，
   請按一下 **Code**。

   在 **Get code** 面板中，您可以選擇偏好的語言來取得
   提示詞的範例程式碼，也可以將 Python 程式碼開啟於
   Colab Enterprise 筆記本中。

## 提示詞工作區中的自動意圖偵測

在 Agent Studio 中聊天或測試提示詞時，背景意圖偵測
會自動評估每則提交的訊息，判斷您是打算
建構自主代理程式還是應用程式。若偵測到意圖，
畫面會出現一個上下文橫幅，提供一鍵操作，讓您將請求轉換到
對應的建構工具。

### 意圖偵測的運作方式

每當您在聊天提示詞工作區中提交訊息時，背景
評估便會處理您的輸入：

- 偵測到代理程式意圖：畫面會出現附有 **Create agent** 操作的橫幅。

  - 若偵測引擎有足夠的上下文判斷您想建構哪一類代理程式，
    它會將您導向 Agent Designer，並自動提交
    您的種子提示詞，立即開始建構代理程式。

  - 畫布開啟時會帶有已生成的指示、系統設定與
    預先附加的工具，可供進一步編輯。

- 偵測到應用程式意圖：畫面會出現附有 **Create app** 操作的橫幅。

  - 按一下操作按鈕即可前往 App Builder 介面。

  - 若有可用的上下文，提示詞欄位會預先填入您的提示詞詳細資料。

  - 與代理程式流程不同，App Builder 絕不會自動提交建構；
    它會停留在該頁面，讓您檢閱並手動提交提示詞。

### 計費與定價

每次背景意圖偵測評估都會向您的 Google Cloud
帳戶收費：

- 使用的模型：意圖偵測由 Gemini 3.5 Flash-Lite 驅動，這是一款
  最佳化的輕量模型。

- 費用：由於模型輕量，每次偵測的收費
  極低。每次訊息評估約為 $0.002。

- 標準推論費用會另外就您的主要提示詞與
  回應計費。

### 使用意圖偵測建立代理程式

如要使用自動意圖偵測從聊天工作階段建立代理程式：

1. 在 Google Cloud 控制台中，  

   [前往 Agent Platform](https://console.cloud.google.com/agent-platform/agent-platform/studio/)

2. 在導覽選單中，依序按一下 **Studio** \> **+ New** \> **Chat** \>
   **New chat**。

3. 在工作區底部的提示詞欄位中，輸入一個提示詞，
   清楚表明您要建構代理程式的意圖，並說明
   代理程式的用途與任務。

   > [!NOTE]
   > **注意：**只有當您明確表達建構代理程式的意圖時，橫幅才會出現。

4. 按一下 **Submit**。

5. 當回應開始時，找到提示詞欄位上方的意圖偵測橫幅
   。

6. 在橫幅中，按一下 **Create agent**。

7. 在確認對話框中，按一下以繼續。Agent Studio 會在
   **Agent Designer** 中開啟視覺化畫布，並初始化您的代理程式流程。

8. 在側邊面板中，檢閱並設定已填入的設定：

   - **Details**：編輯代理程式名稱與說明。

   - **Instructions**：檢閱並調整系統指示。

   - **Tools**：驗證並設定已附加的工具（例如 Google Search）。

### 使用意圖偵測建立應用程式

如要使用自動意圖偵測從聊天工作階段建立應用程式：

1. 在 Google Cloud 控制台中，  

   [前往 Agent Platform](https://console.cloud.google.com/agent-platform/agent-platform/studio/)

2. 在導覽選單中，依序按一下 **Studio** \> **+ New** \> **Chat** \>
   **New chat**。

3. 在工作區底部的提示詞欄位中，輸入一個提示詞，
   清楚表明您要建構應用程式的意圖，並說明
   該應用程式。

   > [!NOTE]
   > **注意：**只有當您明確表達建構應用程式的意圖時，橫幅才會出現。

4. 按一下 **Submit**。

5. 當意圖偵測橫幅出現在提示詞欄位上方時，
   按一下 **Create app**。Agent Studio 會開啟 **App Builder** 工作區，並
   在輸入欄位中預先填入您的提示詞。

6. 視需要檢閱並編輯提示詞文字。

7. 在提示詞欄位中，按一下
   **Submit**，開始應用程式
   建構程序。

### 停用意圖偵測

如果您想在聊天時避免背景評估與每則訊息的偵測
費用：

1. 在 Google Cloud 控制台中，  

   [前往 Agent Platform](https://console.cloud.google.com/agent-platform/agent-platform/studio/)

2. 在導覽選單中，依序按一下 **Studio** \> **+ New** \> **Chat** \>
   **New chat**。

3. 在工作區標頭中，按一下 **Settings**（齒輪圖示）。

4. 在設定選單中，找到 **Detect build intent** 設定。

5. 按一下切換開關，將其切換至關閉位置。

停用後，系統不會執行背景偵測，建議橫幅不會出現，
也不會收取偵測費用。

## 後續步驟

總覽

### [建構總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build.md.txt)


了解如何在 Google Agent Platform 中建構代理程式。

指南

### [Agent Studio 功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/agent-studio-capabilities.md.txt)


了解 Agent Studio 的功能。

指南

### [將提示詞部署為網頁應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/deploy-vais-prompt.md.txt)


依照指南，從 Agent Studio 將您的提示詞部署為網頁應用程式。
