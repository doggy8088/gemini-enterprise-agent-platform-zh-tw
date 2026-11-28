---
title: "比較提示詞"
original_title: "Compare prompts"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/compare-prompts"
lastmod: "2026-11-20T00:25:30+00:00"
---

Compare 功能可讓您查看不同的提示詞、模型或參數設定如何改變模型的輸出。您可以將每個提示詞及其回應並排檢視，以下列方式進行比較與分析：

- 使用新的提示詞。
- 使用另一個已儲存的提示詞。
- 使用基準真值（ground truth）。

> [!NOTE]
> **注意：** Compare 功能不支援含有媒體的提示詞，也不支援超過一次來回對話的聊天提示詞。

## 開始之前

如要使用 Compare 功能，請按照下列步驟操作：

1. 在 Google Cloud 控制台中，前往 **Create prompt** 頁面。

   [前往 Create prompt](https://console.cloud.google.com/agent-platform/studio/multimodal)
2. 選取 **Compare**。隨即顯示 **Compare** 頁面。

## 在 Compare 功能中建立提示詞

在 **Compare** 頁面上，您可以先建立一個提示詞，再選取另一個提示詞來比較結果。

如要建立提示詞，請按照下列步驟操作：

1. 在 **New Prompt** 欄位中輸入您的提示詞。

2. 按一下 **Submit prompts**。模型的回應會顯示在您輸入的提示詞文字下方。

3. 按一下 **Save as new**。隨即顯示 **Save prompt** 對話框。

4. 在 **Prompt name** 欄位中輸入新提示詞的名稱。

5. 在 **Region** 欄位中選取您的區域，或保留預設區域。

6. 如果適用客戶自行管理的加密金鑰 (CMEK)，請執行下列操作：

   1. 勾選 **Customer-managed encryption key (CMEK)** 核取方塊。
   2. 在 **Select a Cloud Key Management Service key** 欄位中選取一把金鑰。
7. 按一下 **Save**，將您的提示詞儲存到提示詞清單中，供 **Compare saved prompt** 頁面使用。

8. 按一下 **Submit prompts**，比較提示詞及其回應。

您可以更新提示詞，並將更新後的版本另存為新提示詞。

## 與新提示詞比較

如要將已儲存的提示詞與新提示詞比較，請按照下列步驟操作：

1. 按一下 **Compare new prompt**。隨即顯示 **Compare** 窗格。
2. 選用：按一下 **Switch model**，改用與預設模型不同的模型。
3. 選用：展開 **Outputs**。

##### Outputs：

1. 選用：如果您希望模型以特定格式（例如 JSON）輸出，請按一下 **Structured output** 切換開關。選取 **Structured output** 後，接地選項會關閉，因為結構化輸出不支援接地。
2. 選用：將 **Thinking budget** 變更為下列其中一個選項：
   - **Auto**：模型只在需要時才思考。模型會依當下需求調整思考或分析的程度。
   - **Manual**：您可以調整思考預算 token。
   - **Off**：不使用思考或預算。

<!-- -->

4. 選用：展開 **Tools**。

##### Tools：

1. 選取下列其中一個選項：
   - **Grounding: Google**：使用 Google 搜尋或 Google 地圖進行接地。
   - **Grounding: Your data**：使用 Gemini Enterprise Agent Platform 上的 RAG Engine、Gemini Enterprise Agent Platform 上的 Agent Search 或 Elasticsearch 進行接地。
     1. 如果您選取 **Grounding: Your data**，請選取您要使用的資料來源。

<!-- -->

5. 選用：展開 **Advanced**：

##### Advanced：

1. 選取 **Region**。
2. 選取 **Safety Filter Settings**。隨即顯示對話框。保留預設值 **Off**，或針對下列每個選項指定 **Block few**、**Block some** 或 **Block most**：
   - **Hate speech**：針對身分或受保護特徵的負面或有害言論。
   - **Dangerous content**：宣揚有害商品、服務與活動，或提供取得管道的內容。
   - **Sexually explicit content**：包含性行為或其他淫穢內容的敘述。
   - **Harassment content**：針對他人、帶有惡意、恐嚇、霸凌或辱罵性質的言論。
3. 按一下 **Save** 儲存設定並關閉對話框。
4. 在 **Temperature** 欄位中選取溫度。溫度控制 token 選取的隨機程度。溫度較低適合需要真實或正確回應的情況；溫度較高則可能產生多樣或出乎意料的結果。
5. 在 **Output token limit** 欄位中選取輸出 token 上限。輸出 token 上限決定單一提示詞可輸出的文字量上限。一個 token 約等於四個字元。
6. 在 **Max responses** 欄位中選取回應數量上限。每個提示詞產生的模型回應數量上限。不過，受安全篩選器或其他政策影響，回應仍可能遭到封鎖。
7. 在 **Top-P** 欄位中選取一個值。Top-p 會改變模型選取輸出 token 的方式。
8. 切換 **Stream model responses** 欄位的開關。選取後，回應會在產生時即時輸出。
9. 在 **Add stop sequence** 欄位中輸入停止序列。每輸入一個序列後按 **Enter**。

<!-- -->

6. 按一下 **Save** 儲存設定變更。
7. 按一下 **Apply**。
8. 按一下 **Submit prompts**，比較提示詞及其回應。

如要進一步瞭解每個模型的 token 上限，請參閱[控制思考預算](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking#budget)。

## 與另一個已儲存的提示詞比較

如要將已儲存的提示詞與另一個已儲存的提示詞比較，請按照下列步驟操作：

1. 按一下 **Compare saved prompt**。隨即顯示 **Existing Prompt** 窗格。
2. 最多可選擇兩個現有提示詞進行比較。

   1. 選取一個 **Prompt name**。如果清單中有許多提示詞，請按一下 **Filter** 欄位，選取您要篩選的屬性，輸入值後按 <kbd>Enter</kbd>。
   2. 按一下 **Apply**。**Compare** 頁面會將您選取的提示詞與您建立或選取來比較的其他提示詞並排顯示。
3. 按一下 **Submit prompts**，比較提示詞及其回應。

## 與基準真值比較

基準真值是您對提示詞偏好的答案。所有其他模型回應都會以基準真值答案為依據進行評估。

如要將已儲存的提示詞與基準真值比較，請按照下列步驟操作：

1. 按一下 **Ground truth**。隨即顯示 **Ground truth** 窗格。
2. 輸入您的基準真值，以產生額外的評估指標。
3. 按一下 **Save** 儲存基準真值。
4. 按一下 **Submit prompts**，比較提示詞及其回應。

將提示詞與基準真值比較時產生的評估指標，不受您所選區域的影響。

## 後續步驟

- 如要進一步瞭解如何評估模型，請參閱 [Gen AI 評估服務總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview)。
