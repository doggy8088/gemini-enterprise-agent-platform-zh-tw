---
title: "購買 Provisioned Throughput"
original_title: "Purchase Provisioned Throughput"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput"
lastmod: "2026-11-20T00:25:30+00:00"
---

本頁說明訂閱 Provisioned Throughput 前應考量的事項、下訂或查看 Provisioned Throughput 訂單所需的權限，以及下訂與查看標準 Provisioned Throughput 訂單的操作說明。

如果您想購買 Single Zone Provisioned Throughput，請[聯絡您的 Google Cloud 客戶代表](https://cloud.google.com/contact)尋求協助。如要進一步瞭解 Single Zone Provisioned Throughput，請參閱 [Single Zone Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/szpt.md.txt)。

## 購買前應考量的事項

為協助您決定是否購買 Provisioned Throughput，請考量以下事項：

- **您無法在期限中途取消訂單。**

  購買 Provisioned Throughput 是一項承諾，也就是說您無法在期限中途取消訂單。不過，您可以增加購買的 GSU 數量。如果您不慎購買了承諾方案，或設定有問題，請[聯絡您的 Google Cloud 客戶代表](https://cloud.google.com/contact)尋求協助。
- **您可以自動續訂訂閱。**

  提交訂單時，您可以選擇在期限結束時自動續訂訂閱，或讓訂閱到期。您也可以在特定情況下修改訂單的自動續訂行為。如要瞭解哪些情境下無法修改訂單，請參閱[無法變更訂單的情況](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput.md.txt#no-order-changes)。

  您可以將每月訂閱設定為每月自動續訂。每週期限不支援自動續訂。

  如要進一步瞭解，請參閱[變更標準 Provisioned Throughput 訂單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput#change-order)。您也可以[聯絡您的 Google Cloud 客戶代表](https://cloud.google.com/contact)尋求協助。
- **您可以經通知後變更自動續訂行為、模型、模型版本或區域。**

  在您選定專案、區域、模型、模型版本與自動續訂行為，且訂單經核准並啟用後，Provisioned Throughput 即會啟用（視可用容量而定）。您可以透過 Google Cloud 主控台[修改既有的 Provisioned Throughput 訂單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput#change-order)，變更自動續訂行為、模型、模型版本或區域。

  所有變更都會以商業上合理的努力處理，通常會在提出初始請求後 10 個工作日內完成。

  模型變更僅限於同一發布者。例如，您可以將 Provisioned Throughput 的模型指派從 Gemini 2.5 Flash 切換為 Gemini 2.5 Flash-Lite，但無法從 Gemini 2.5 Flash 切換為 Anthropic 的 Claude 3.5 Sonnet v2。
- **超額部分預設以隨用隨付計費。**

  如果您的輸送量超過 Provisioned Throughput 訂單金額，超額部分會以標準隨用隨付方式處理並計費。您可以逐請求控制超額部分。如要進一步瞭解，請參閱[使用 Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput.md.txt)。

如要瞭解定價資訊，請參閱 [Provisioned Throughput](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#provisioned-throughput)。

### 為預覽模型購買 Provisioned Throughput

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

只要模型的正式版尚未發布，您就可以為預覽中的 Google 模型購買 Provisioned Throughput。

如果您有使用中的預覽模型 Provisioned Throughput 訂單，而該模型的正式版已發布，您可以採取以下任一做法：

- 將訂單移至該模型的正式版。請注意，將訂單移至正式版模型後，您無法再將訂單切換回預覽模型。如要進一步瞭解如何變更訂單，請參閱[變更標準 Provisioned Throughput 訂單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput.md.txt#change-order)。

- 或者，只要預覽版本保持穩定，就繼續將 Provisioned Throughput 用於該模型的預覽版本。如要進一步瞭解穩定版與已淘汰模型，請參閱[模型版本與生命週期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions.md.txt)。

## 角色與權限

以下角色授予管理 Gemini Enterprise Agent Platform Provisioned Throughput 的完整存取權：

- **`roles/aiplatform.provisionedThroughputAdmin`**：您可以存取 Gemini Enterprise Agent Platform Provisioned Throughput 資源。

此角色包含以下權限：

| **Permissions** | **Description** |
|---|---|
| `aiplatform.provisionedThroughputs.create` | 提交新的 Provisioned Throughput 訂單。 |
| `aiplatform.provisionedThroughputs.get` | 查看特定的 Provisioned Throughput 訂單。 |
| `aiplatform.provisionedThroughputs.list` | 查看所有 Provisioned Throughput 訂單。 |
| `aiplatform.provisionedThroughputs.update` | 修改 Provisioned Throughput 訂單。 |
| `aiplatform.provisionedThroughputs.cancel` | 取消待處理的訂單或待處理的更新。 |

## 規劃您的 Provisioned Throughput 訂單

規劃 Provisioned Throughput 訂單時，請考量以下事項。

### 配額

如果您預期 QPM 會超過 30,000，為了讓 Provisioned Throughput 訂單發揮最大效益，請使用以下資訊，為您的預設 Agent Platform 系統配額[申請配額調整](https://docs.cloud.google.com/docs/quotas/help/request_increase)：

- **Service**：The Agent Platform API。
- **Name**：`Online prediction requests per minute per region`
- **Service type**：A quota。
- **Dimensions**：您訂購 Provisioned Throughput 的區域。
- **Value**：這是您選定的線上預測流量上限。

### 訂單處理

Provisioned Throughput 訂單會依訂單規模與可用容量處理。視申請的 GSU 數量與可用容量而定，處理訂單可能需要幾分鐘到幾週的時間。下訂 Provisioned Throughput 時，您可以使用 Generative AI scale unit 估算工具，計算需要購買的 GSU 數量。查看估算結果後，您可以照估算進行，或修改要購買的 GSU 數量。

### 多筆待處理訂單

即使先前的訂單處於已核准或待處理狀態，您也可以為相同模型與區域提交多筆 Google 模型訂單。

## 下訂標準 Provisioned Throughput

請依照以下步驟購買標準 Provisioned Throughput。如需購買 Single Zone Provisioned Throughput 的協助，請[聯絡您的 Google Cloud 客戶代表](https://cloud.google.com/contact)。

1. 在 Google Cloud 主控台中，前往 **Provisioned Throughput** 頁面。

   [前往 Provisioned Throughput](https://console.cloud.google.com/agent-platform/provisioned-throughput)
2. 如要開始新訂單，請按一下 **New order**。

3. 輸入 **Order name**。

4. 選取 **Model**。

5. 選取 **Region**。

6. 按一下 **Estimation tool**。

7. 在 **Generative AI scale unit estimation tool** 窗格中，執行以下步驟，估算您需要的 GSU 數量。

   1. 選取您的 **Model**。
   2. 依所選模型輸入詳細資料，以估算所需的 GSU 數量。如要瞭解各模型的 GSU 最低要求與購買增量，請參閱[支援的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt#google-models)。如要瞭解模型的功能以及輸入或輸出限制，請參閱該模型的文件。

      - 對於 [Gemini 3 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro)、[Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)、[Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) 與 [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) 模型，請輸入以下項目：

        - **Estimated queries per second requiring assurance**
        - **Input tokens per query**
        - **Input image tokens per query**
        - **Input video tokens per query**
        - **Input audio tokens per query**
        - **Average cache hit %**
        - **Output response text tokens per query**
        - **Output reasoning text tokens per query**
      - 對於 [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt) 模型，請輸入以下項目：

        - **Estimated queries per second requiring assurance**
        - **Input tokens per query**
        - **Input image tokens per query**
        - **Output response text tokens per query**
        - **Output reasoning text tokens per query**
        - **Output image tokens per query**
      - 對於 [Gemini 2.5 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) 模型，請輸入以下項目：

        - **Estimated queries per second requiring assurance**
        - **Input tokens per query**
        - **Input image tokens per query**
        - **Output response text tokens per query**
        - **Output image tokens per query**
      - 對於 [Gemini 3.8 Live](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt) 模型，請輸入以下項目：

        - **Expected number of concurrent sessions**
        - **Expected session duration (seconds)**
        - **Average number of turns per session**
        - **Maximum context length (tokens)**
        - **Average input text tokens per turn**
        - **Average input audio tokens per turn**
        - **Average input image/video tokens per turn**
        - **Average output text tokens per turn**
        - **Average output audio tokens per turn**
        - **Output video avatar enabled**
      - 對於[具備 Gemini Live API 原生音訊的 Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-live-api) 模型，請輸入以下項目：

        - **Estimated queries per second requiring assurance**
        - **Input tokens per query**
        - **Input image tokens per query**
        - **Input video tokens per query**
        - **Input audio tokens per query**
        - **Session memory (cached) tokens per query**
        - **Output response text tokens per query**
        - **Output audio tokens per query**
      - 對於具備 Gemini Live API 的 Gemini 2.5 Flash，請輸入以下項目：

        - **Estimated queries per second requiring assurance**
        - **Input tokens per query**
        - **Input image tokens per query**
        - **Input video tokens per query**
        - **Input audio tokens per query**
        - **Session memory (cached) tokens per query**
        - **Output response text tokens per query**
        - **Output audio tokens per query**

        > [!NOTE]
        > **注意：** 如要瞭解此版本的存取方式，請參閱[存取申請頁面](https://docs.google.com/forms/d/e/1FAIpQLScxBeD4UJ8GbUfX4SXjj5a1XJ1K7Urwvb0iSGdGccNcFRBrpQ/viewform)。如要進一步瞭解如何將 Provisioned Throughput 用於具備 Gemini Live API 的 Gemini 2.5 Flash，請參閱 [Provisioned Throughput for Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/live-api.md.txt)。

      - 對於 [Veo 3.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001) 與 [Veo 3.1 Fast](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001) 模型，請輸入以下項目：

        - **Frequency**——指定產生輸出的頻率（以秒為單位）。這不是延遲。
        - **Output video seconds per query**——輸入申請的影片總秒數。例如，12 秒代表 `3x4` 或 `2x6` 影片秒數的總和。
        - **Output video+audio seconds per query**——輸入申請的影片與音訊總秒數。例如，12 秒代表 `3x4` 或 `2x6` 影片與音訊秒數的總和。
      - 對於開放模型，請輸入以下項目：

        - **Estimated queries per second requiring assurance**
        - **Input tokens per query**
        - **Input image tokens per query**（適用於支援圖片輸入的開放模型）
        - **Output response text tokens per query**
   3. 在 **Estimated GSUs and monthly prices** 區段中，查看您需要的估算 GSU 數量與價格。

8. 按一下 **Use calculated**。

9. 選用：修改 **Number of generative AI scale units (GSUs) per month**。

10. 選取您的 **Term**。請注意，期限費用在期限內不可取消，無論實際用量如何，或模型是否停用，都會適用。Google 建議您在模型的[停用日期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions.md.txt#stable-versions-available)之前，[變更指派的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput.md.txt#change-order)。Google 不會主動為已停用的模型取消自動續訂。

    可用的選項如下：
    - **1 week**（僅適用於 Google 模型）
    - **1 month**
    - **3 months**
    - **1 year**
11. 選用：選取期限的 **Start date and time**。

    您可以提供下訂後兩週內的開始日期與時間。如果您未指定開始日期與時間，訂單會在容量可用時立即處理。申請的開始日期與時間會以商業上合理的努力處理，在訂單狀態設為 **Approved** 之前，不保證訂單會在這些日期前完成。

    如果您申請的開始日期與目前日期太接近，您的訂單可能會在申請的開始日期之後才經核准並啟用。在這種情況下，結束日期會依所選期限的長度，從啟用日期起調整。如要瞭解如何取消待處理訂單，請參閱[變更標準 Provisioned Throughput 訂單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput#change-order)。

    > [!NOTE]
    > **注意：** 您只能為 Google 模型排定未來的開始日期與時間。開放模型無法排定開始日期與時間。

12. 在 **Renewal** 清單中，指定您是否要在期限結束時自動續訂訂單。只有在期限選取 **1 month**、**3 months** 或 **1 year** 時，才能指定續訂選項。

13. 按一下 **Continue**。

14. 在 **Confirm and submit** 區段中，查看訂單的價格與輸送量估算。請閱讀表單中列出與連結的條款。

15. 如要完成並提交訂單，請在 **Purchase confirmation** 欄位中輸入 `CONFIRM`，然後按一下 **Submit order**。

    視訂單規模與可用容量而定，處理訂單可能需要幾分鐘到幾週的時間。訂單處理完成後，其在 Google Cloud 主控台中的狀態會變更為 **Active**。訂單只有在啟用後才會向您收費。

## 變更標準 Provisioned Throughput 訂單

您可以依訂單狀態與任何既有條件，使用 Google Cloud 主控台修改您的 Provisioned Throughput 訂單。修改訂單僅適用於透過主控台下訂的 Google 模型線上訂單。如要變更離線訂單或開放模型的訂單，請[聯絡您的 Google Cloud 客戶代表](https://cloud.google.com/contact)尋求協助。您無法將 Google 模型的 Provisioned Throughput 訂單變更為開放模型。

當您使用 Google Cloud 主控台變更模型或模型版本時，既有訂單的模型或模型版本會更新，但訂閱結束日期維持不變。

您可以為變更請求提供未來兩週內的開始日期與時間。如果您未指定開始日期與時間，變更請求會在容量可用時立即處理。申請的開始日期與時間會以商業上合理的努力處理，在變更狀態設為 **Approved** 之前，不保證訂單變更會在這些日期前完成。

如果您申請的開始日期與目前日期太接近，您的變更訂單可能會在申請的開始日期之後才經核准並啟用。如要瞭解如何取消待處理的變更訂單，請參閱下表。

下表說明如何使用 [Google Cloud 主控台](https://console.cloud.google.com/agent-platform/provisioned-throughput) 修改您的 Provisioned Throughput 訂單

| **Order status** | **Action** | **Note** | **Steps in Google Cloud console** |
|---|---|---|---|
| **Pending review** | 您可以取消訂單。 | 如果您對訂單還有其他變更，請取消待處理訂單，並重新下訂。 | 如要在 Google Cloud 主控台中取消待處理訂單，請執行以下操作：1. 前往 [**Provisioned Throughput** 頁面](https://console.cloud.google.com/agent-platform/provisioned-throughput)。2. 選取待處理訂單所在的 **Region**。3. 如要前往 **Order details** 頁面，請按一下您要取消之訂單的 **Order ID**。4. 按一下 **Cancel**。5. 在 **Are you sure you want to cancel the order?** 對話框中，按一下 **Cancel Order**。 |
| **Approved** | 您無法修改訂單。 | 訂單正在等待啟用。此時您無法變更訂單。 | 不適用 |
| **Active** | 只有在訂單不會在未來五天內到期，或會自動續訂時，您才能進行以下變更：- 增加既有訂單的 GSU。GSU 的增加會在核准後立即生效，不受自動續訂排程影響。- 減少既有訂單的 GSU。GSU 的減少會在下一期自動續訂時生效。- 啟用或停用自動續訂。- 變更模型或模型版本。- 變更區域。 | 如果使用中訂單在不到五天內到期，且未設定自動續訂，您就無法變更該訂單。 | 如要在 Google Cloud 主控台中變更使用中的訂單，請使用以下任一方法：- 在 [**Provisioned Throughput**](https://console.cloud.google.com/agent-platform/provisioned-throughput) 頁面中，按一下 **Actions** 欄中的符號，然後按一下 **Edit**。- 在 **Order details** 頁面中，按一下 **Edit** 按鈕。 |

### 重組訂單

#### 拆分訂單

您可以將一筆使用中的 Google 模型 Provisioned Throughput 訂單拆分為兩筆訂單，同時維持相同的模型、區域、期限、到期時間與續訂政策，以便進行部分遷移。

如要拆分訂單，請執行以下操作：

1. 在 Google Cloud 主控台中，前往 **Provisioned Throughput Orders** 頁面。

   [前往 Provisioned Throughput Orders](https://console.cloud.google.com/agent-platform/provisioned-throughput/orders)
2. 按一下 Order ID。

3. 在 **Order details** 頁面上，按一下 **Restructure** 按鈕。

4. 選取 **Split Order**。

5. 為您要建立的拆分訂單輸入 **Order name**。

6. 輸入要從原始訂單移至這筆新訂單的 GSU 數量。

7. 查看 **Summary of changes** 表格，瞭解此操作對既有訂單的影響。

8. 按一下 **Submit changes**。

   Orders summary 頁面隨即開啟。在 Orders summary 頁面上，您的新拆分訂單會以 **Approved** 狀態顯示。

在 10 分鐘內，拆分訂單會移至 **Active** 狀態，原始訂單的 GSU 數量會減少新建立訂單上啟用的 GSU 數量。此變更不會造成服務中斷，也不會增加帳單費用。

#### 變更範圍

您可以透過以新訂單取代既有訂單的方式，將一筆使用中的 Google 模型 Provisioned Throughput 訂單從同一機構內的一個專案移至另一個專案，同時維持相同的模型、GSU、區域、續訂政策、期限與結束日期。

如要變更訂單的範圍，請執行以下操作：

1. 在 Google Cloud 主控台中，前往 **Provisioned Throughput Orders** 頁面。

   [前往 Provisioned Throughput Orders](https://console.cloud.google.com/agent-platform/provisioned-throughput/orders)
2. 按一下 Order ID。

3. 在 **Order details** 頁面上，按一下 **Restructure** 按鈕。

4. 選取 **Change scope**。

5. 為您要建立的新訂單輸入 **Order name**。

6. 在 **Scope** 區段中，選取您要將訂單移至的專案。

7. 查看 **Summary of changes** 表格，瞭解此操作對既有訂單的影響。

8. 按一下 **Submit changes**。

   Order details 頁面隨即開啟，並顯示 Change scope 請求已成功提交的通知。按一下頁面頂端的 **view new order**，即可前往所選專案中新建立訂單對應的 Order details 頁面。這筆新訂單會處於 **Approved** 狀態。

在 15 分鐘內，新建立的訂單會移至 **Active** 狀態，原始訂單則移至 **Cancelled** 狀態。此變更不會造成服務中斷，也不會增加帳單費用。

#### 延長期限

您可以透過以新訂單取代既有訂單的方式，延長一筆使用中的 Google 模型 Provisioned Throughput 訂單的期限，同時維持相同的模型、GSU、區域與續訂政策。

如要延長訂單的期限，請執行以下操作：

1. 在 Google Cloud 主控台中，前往 **Provisioned Throughput Orders** 頁面。

   [前往 Provisioned Throughput Orders](https://console.cloud.google.com/agent-platform/provisioned-throughput/orders)
2. 按一下 Order ID。

3. 在 **Order details** 頁面上，按一下 **Restructure** 按鈕。

4. 選取 **Increase term**。

5. 為您要建立的新訂單輸入 **Order name**。

6. 選取您要延長至的期限。

7. 查看 **Summary of changes** 表格，瞭解此操作對既有訂單的影響。

8. 按一下 **Submit changes**。

   Order details 頁面隨即開啟，並顯示 Increase term 請求已成功提交的通知。按一下頁面頂端的 **view new order**，即可前往新建立訂單對應的 Order details 頁面。新建立的訂單一開始會處於 **Pending review** 狀態。

在 Google 核准容量後，新訂單會從 **Approved** 移至 **Active** 狀態，原始訂單則移至 **Cancelled** 狀態。此變更不會造成服務中斷，也不會重複計費。

### 無法變更訂單的情況

如果符合以下任一條件，您就無法從 Google Cloud 主控台變更或取消 Provisioned Throughput 訂單：

- **Model limitations**：訂單的模型不支援修改。

- **Order status**：訂單狀態不是 `Active`。

- **Expiring in less than five days**：訂單狀態為 `Active`，但在不到五天內到期，且未設定自動續訂。

- **Existing order change request**：已有待處理或已核准的訂單變更請求。

## 查看訂單狀態

在 Google Cloud 主控台中追蹤 Provisioned Throughput 訂單的核准、配額就緒與計費狀態。提交訂單後，Google Cloud 主控台會顯示以下其中一種狀態：

- **Pending review**：您提交的訂單正在等待容量審查與核准，配額與計費尚未啟用。您可以在 Google Cloud 主控台中[取消待處理訂單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput.md.txt#change-order)，或就狀態問題[聯絡您的 Google Cloud 客戶代表](https://cloud.google.com/contact)。
- **Approved**：Google 已核准訂單，Google Cloud 主控台會顯示 `Approved (Awaiting Activation)`，直到立即啟用或排定啟用為止。配額與計費要到 **Active** 狀態才會開始，且您無法在 Google Cloud 主控台中修改或取消已核准的訂單。
- **Declined**：此訂單無法獲得核准，例如因為容量問題或可能的可疑活動。遭拒的訂單永遠不會啟用，也不會計費；如需協助，請[聯絡您的 Google Cloud 客戶代表](https://cloud.google.com/contact)。
- **Active**：訂單已啟用，期限內的配額與計費皆已生效。您可以[修改](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput.md.txt#change-order)或[重組](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput.md.txt#restructure-order)使用中的 Google 模型訂單，但須遵守[訂單變更規則](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput.md.txt#no-order-changes)。
- **Cancelled**：使用者主動的操作停止了您的 Google 模型訂單，例如[取消處於 **Pending review** 狀態的訂單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput.md.txt#change-order)。訂單在透過[變更範圍或延長期限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput.md.txt#restructure-order)被取代時，也會移至 **Cancelled**。在啟用前取消的訂單不會計費，重組後的訂單會移交配額，不會造成服務中斷或重複計費。
- **Terminated**：Google 在期限結束前停止了您使用中的 Google 模型訂單，例如因為可能的可疑活動或違反政策。配額與計費會停止，Google Cloud 主控台中的 **Order details** 頁面會顯示警示，請您[聯絡您的 Google Cloud 客戶代表](https://cloud.google.com/contact)瞭解後續步驟。
- **Expired**：您使用中的訂單已到達承諾期限的終點且未續訂，配額與計費隨之結束。合作夥伴模型訂單、開放模型訂單，以及在 2026 年 11 月之前結束的 Google 模型訂單，在結束時也會顯示 **Expired**。如要瞭解依模型類型劃分的狀態支援，請參閱 [Google 與開放模型可用的功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models#capabilities)。

## 查看標準 Provisioned Throughput 訂單

請依照以下步驟查看您的 Provisioned Throughput 訂單：

1. 在 Google Cloud 主控台中，前往 Provisioned Throughput 頁面。

   [前往 Provisioned Throughput](https://console.cloud.google.com/agent-platform/provisioned-throughput)
2. 選取 **Region**。您的訂單清單隨即顯示。

## 後續步驟

- [使用 Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput.md.txt)。
