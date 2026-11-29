---
title: "模型標籤"
original_title: "Model Labels"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/model-labels"
lastmod: "2026-11-11T18:02:05+00:00"
---

在 Gemini Enterprise Agent Platform Model Registry 的到達頁面中，您可以在單一檢視畫面中查看所有模型與預設模型版本。新增標籤可以協助您透過輕量鍵值識別碼來識別並整理模型。您可以在模型層級新增標籤，也可以在版本層級新增標籤。

標籤的開頭不得為 `vertex-ai-` 或 `goog-`。

### Console


請按照以下說明為模型新增標籤。

1. 在 Google Cloud 控制台中，前往 **Model Registry** 頁面。  
   [前往 Model Registry](https://console.cloud.google.com/agent-platform/models)
2. 在 Gemini Enterprise Agent Platform Model Registry 中，找到您要加上標籤的模型名稱。選取該特定模型的 **More actions** 選單。
3. 從下拉式選單中選取 **Edit labels**。
4. 按一下 **Add label** 動作按鈕，並新增您的鍵與值。例如，鍵可以代表一個值，例如 **created_by**，而值可以是 **datascientist1**。
5. 按一下 **Save**。


為模型版本新增標籤

1. 在 Google Cloud 控制台中，前往 **Model Registry** 頁面。  
   [前往 Model Registry](https://console.cloud.google.com/agent-platform/models)
2. 在 Gemini Enterprise Agent Platform Model Registry 中，選取含有您要加上標籤之版本的模型名稱。模型詳細資料頁面隨即開啟。
3. 選取您要加上標籤之特定模型版本的 **More actions** 選單。
4. 按一下 **Edit labels**。輸入您要套用到模型版本的新標籤名稱。
5. 按一下 **Save**。
