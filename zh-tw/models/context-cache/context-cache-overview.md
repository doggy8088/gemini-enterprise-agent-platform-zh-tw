---
title: "脈絡快取總覽"
original_title: "Context caching overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview"
lastmod: "2026-12-04T22:13:32+00:00"
---

> [!NOTE]
> 如需查看脈絡快取的範例，
> 請在下列任一環境中執行「Intro to context caching」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/context-caching/intro_context_caching.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fcontext-caching%2Fintro_context_caching.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/context-caching/intro_context_caching.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/context-caching/intro_context_caching.ipynb)

脈絡快取有助於降低向 Gemini 發出、包含重複內容之請求的成本與延遲。Gemini Enterprise Agent Platform 提供兩種類型的快取：

- **隱式快取**：預設啟用的自動快取，在發生快取命中時可節省成本。隱式快取包含記憶體內快取與持久性快取。
- **顯式快取**：使用 Agent Platform API 啟用的手動快取，由您明確宣告要快取的內容，以及提示詞是否應引用快取內容。

無論是隱式快取還是顯式快取，回應中繼資料中的 [`cachedContentTokenCount`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GenerateContentResponse.md.txt)
欄位都會指出輸入中已快取部分的 token 數量。

## 快取儲存成本

除非適用快取寫入定價（請參閱下列注意事項），否則用於建立隱式或顯式快取的輸入 token 會以標準輸入 token 價格計費。顯式快取還會依快取儲存時間的長短產生儲存成本。隱式快取則沒有額外的儲存成本。詳情請參閱 [Agent Platform 定價](https://cloud.google.com/model-garden/pricing#context-caching)。

> [!NOTE]
> **注意：**自 2027 年 1 月 12 日起，[Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) 及後續模型支援具備 TTL 設定的快取控制功能。您可以透過 TTL 設定，自行選擇要快取的內容，以及快取內容的有效期限。對於這些模型，快取寫入預設以標準輸入 token 價格的 1.25 倍計費，保留時間越長，費用越高。詳情請參閱[定價](https://cloud.google.com/model-garden/pricing#gemini-4)。

## 隱式快取

所有 Google Cloud 專案預設都啟用隱式快取。與標準輸入 token 相比，隱式快取可為快取的 token 提供折扣。折扣幅度取決於使用的模型：

- **Gemini 4 及後續模型**：95% 折扣
- **Gemini 3 與 Gemini 2.5 模型**：90% 折扣
- **Gemini 2 及更早的模型**：75% 折扣

啟用後，隱式快取命中所節省的成本會自動回饋給您。

隱式快取將前綴儲存在兩個儲存層級中：

- **記憶體內快取**：快取的前綴保留在記憶體中。記憶體容量有限，因此前綴會在容量回收時遭到逐出。
- **持久性快取**：前綴從記憶體內儲存空間遭到逐出時，會移至持久性儲存空間，而不是被捨棄。日後重複使用該前綴的請求仍可獲得快取命中，進而提高長時間重複使用相同脈絡之工作負載的快取命中率。

這兩個層級預設皆為啟用。快取的前綴最遲會在建立 24 小時後到期，且大多數項目會更早遭到逐出。您可以停用持久性快取、僅保留記憶體內快取，也可以完全停用隱式快取。如果您對資料保留有疑慮，請參閱[零資料保留](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention.md.txt#controlling-data-caching)，
其中說明了快取資料的處理方式，以及如何停用各個層級。

如要提高隱式快取命中的可能性，請執行下列事項：

- 將龐大且常用的內容放在提示詞的開頭。
- 在短時間內傳送具有相似前綴的請求。

### 支援的模型

隱式快取可在受支援的 Gemini 模型上使用，持久性快取則可在其中一部分模型上使用。

#### 記憶體內快取

使用下列模型時支援記憶體內快取：

#### 點按以展開受支援的模型

- [Gemini Robotics ER 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2.md.txt) preview
- [Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt)
- [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber)
- [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)
- [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt)
- [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber)
- [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt)
- [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber)
- [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt)
- [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt)
- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt)
- [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt)
- [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview
- [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt)
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt)
- [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt)
- [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) preview
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

#### 持久性快取

使用下列模型時支援持久性快取：

#### 點按以展開受支援的模型

- [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber)
- [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)
- [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt)
- [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber)
- [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt)
- [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber)
- [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt)
- [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt)
- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)

隱式快取也支援開放模型。詳情請參閱
[Agent Platform 的 MaaS 開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/use-open-models#context-caching)。

## 顯式快取

顯式快取提供更完整的控制，並確保引用既有脈絡快取的輸入 token 能享有折扣。折扣幅度取決於使用的模型：

- **Gemini 3 與 Gemini 2.5 模型**：90% 折扣
- **Gemini 2 及更早的模型**：75% 折扣

使用 Agent Platform API，您可以執行下列工作：

- [建立脈絡快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-create.md.txt)，並更有效地加以控制。
- 在提示詞請求中以資源名稱引用脈絡快取的內容，藉此[使用脈絡快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-use.md.txt)。
- 將[脈絡快取的到期時間（存續時間，即 TTL）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-update.md.txt)更新至超過預設的 60 分鐘。
- 在不再需要時[刪除脈絡快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-delete.md.txt)。

您也可以使用 Agent Platform API[擷取脈絡快取的相關資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-getinfo)。

顯式快取會與隱式快取互動，在[建立快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-create.md.txt)時，可能導致指定內容之外還產生額外的快取。如要
防止快取資料遭到保留，請停用隱式快取，並避免建立
顯式快取。詳情請參閱[啟用與停用快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention.md.txt#enabling-disabling-caching)。

### 支援的模型

使用下列模型時支援顯式快取：

#### 點按以展開受支援的模型

- [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt)
- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt)
- [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt)
- [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) preview
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

## 何時使用脈絡快取

脈絡快取特別適合後續請求反覆引用大量初始脈絡的情境。

快取的脈絡項目（例如大量文字、音訊檔案或影片
檔案）可用於向 Gemini API 發出的提示詞請求，以產生輸出。
在提示詞中使用相同快取的請求，也會包含每個
提示詞各自獨有的文字。例如，構成聊天對話的每個提示詞請求，可能
都包含引用同一部影片的相同脈絡快取，再加上構成聊天中每一輪對話的獨有文字。

下列使用案例可考慮採用脈絡快取：

- 具有大量系統指令的聊天機器人
- 重複分析冗長的影片檔案
- 反覆查詢大型文件集
- 頻繁分析程式碼存放區或修正錯誤

隱式與顯式快取皆支援 Provisioned Throughput
的 [Preview](https://cloud.google.com/products#product-launch-stages) 版。詳情請參閱 [Provisioned Throughput 指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/measure-provisioned-throughput.md.txt#context_caching)
。快取可跨流量類型運作。例如，在使用 Provisioned Throughput 時建立的快取，也能搭配隨用隨付（PayGo）使用。

## 可用性

脈絡快取可在 Generative AI on
Agent Platform 提供的區域中使用。詳情請參閱
[Generative AI on Agent Platform 位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations)。

## 限制

脈絡快取須遵守下表所列的限制：

| 脈絡快取限制 ||
|---|---|
| 隱式與顯式快取的最小快取 token 數量 | - **Gemini 3（有例外）與 Gemini 4 模型（僅限隱式快取）：** 4,096 個 token - **Gemini 3.0 Flash Preview、3.1 Pro Preview、3.7 Flash 與 3.8 Flash（僅限隱式快取）：** 6,144 個 token - **Gemini 2 系列模型：** 2,048 個 token |
| 使用 blob 或文字可快取的內容大小上限 | 10 MB |
| 快取建立後到期的最短時間 | 1 分鐘 |
| 快取建立後到期的最長時間 | 快取存續時間沒有上限 |
| 隱式快取前綴的最長存續時間 | 最長 24 小時 |

> [!IMPORTANT]
> **重要：**快取儲存在 Cloud Storage 值區中的物件時，在快取內容到期或刪除之前，請勿變更物件。更新 Cloud Storage 物件可能導致相關聯的快取內容無法使用。

## 代理型工作負載的快取資料隔離與安全性

Google Cloud 使用您的專案編號來隔離快取資料，快取
內容絕不會跨專案共用。

為防止代理型工作負載發生跨使用者資料外洩，請將快取的提示詞
資料與輸出的範圍限定於每個使用者工作階段。執行背景代理程式或
多租戶 Proxy 時，請讓快取邊界與最終使用者權限保持一致，使
代理程式無法跨使用者重複使用快取的憑證或資料。

## VPC Service Controls 支援

脈絡快取支援 VPC Service Controls，意即您的快取無法被
外洩至服務範圍之外。如果您使用 Cloud Storage 來
建立快取，也請將您的值區納入服務範圍，以
保護快取內容。

詳情請參閱 Agent Platform 文件中的 [VPC Service Controls 與 Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt)
。

## 後續步驟

- 瞭解 [Gemini API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models.md.txt)。
- 瞭解如何[使用多模態提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/design-multimodal-prompts.md.txt)。