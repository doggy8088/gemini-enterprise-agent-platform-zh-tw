---
title: "Skill Registry"
original_title: "Skill Registry"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry"
lastmod: "2026-11-20T00:25:30+00:00"
---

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

> [!NOTE]
> **注意：** 你可以在 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview.md.txt) 中集中管理與治理獨立技能。詳情請參閱[註冊技能](https://docs.cloud.google.com/agent-registry/register-skills.md.txt)。

Skill Registry 是一個安全、私密且低延遲的儲存庫，用於管理代理程式技能。每個技能都是一個自成一體的套件，包含結構化指令、可執行程式碼與文件，旨在擴展代理程式的能力。

透過集中管理這些技能，Skill Registry 讓代理程式能依據使用者意圖，動態探索並載入最相關的能力，從而最佳化效能，並確保安全的執行環境。

## 核心概念

Skill Registry 引入兩個頂層的標準 API 實體，用於管理生命週期與版本管理：

| 概念 | 說明 |
|---|---|
| **Skill** | 一個可變動的頂層實體，包含中繼資料（例如顯示名稱、建立與更新時間戳記，以及標籤）、預設修訂版本，以及技能的內容。<br /> 如需預期技能結構的範例，請參閱 [Google Cloud Skills 儲存庫](https://github.com/google/skills/tree/main)中的 `SKILL.md` 檔案。 |
| **Skill revision** | 特定技能版本的不可變快照。它包含名稱、說明，以及指向父技能資源的不可變參照。 |

## 技能酬載驗證

為確保代理程式能使用有效的技能內容，系統會在建立或更新期間自動驗證所有技能酬載。這些驗證會以非同步方式執行。

如果系統偵測到下列任何情況，非同步作業會以驗證錯誤失敗：

- 檔案不是正確的 zip 檔案，或缺少關鍵資訊。
- zip 檔案是空的。
- zip 檔案內含超過 10,000 個項目。
- zip 中的檔案或資料夾名稱包含 `..`，或以 `/` 或 `\\` 開頭。
- zip 檔案包含符號連結。
- zip 檔案中有重複的檔案或資料夾名稱。
- zip 內所有檔案解壓縮後的總大小超過 500 MB。
- 檔案壓縮過度，壓縮比超過 100。
- zip 內的資料夾深度超過 8 層。
- zip 檔案不包含 `SKILL.md` 檔案。
- `SKILL.md` 檔案有下列問題：
  - `SKILL.md` 檔案缺少必要的 YAML front matter 或預期的 Markdown 內容。
  - YAML front matter 中的 name 欄位遺失、超過 64 個字元、以連字號開頭或結尾，或包含小寫字母、數字與連字號以外的字元。
  - YAML front matter 中的 description 欄位遺失，或超過 1024 個字元。
  - YAML front matter 中的 license 欄位超過 1024 個字元。
  - `SKILL.md` 檔案中的指令超過 500,000 個字元。
- 壓縮後的封存檔大小超過 10 MB。

## 內建技能

Skill Registry 包含一個內建的 `gcp-skill-registry` 技能。這個技能讓代理程式能與 Skill Registry 互動，以建立、搜尋及管理可用的技能，使其能註冊新功能或探索現有能力。Google 會管理這個內建技能的生命週期、發布與版本管理，確保開箱即用的功能。

> [!NOTE]
> **注意：** 當你第一次呼叫 Skill Registry 的 API 時，系統會啟動內建技能的擷取管線。由於系統會在第一次呼叫期間佈建這個技能，你的第一次 API 回應不會包含它；它會出現在之後的所有呼叫中。

## 後續步驟

指南

### [建立與管理技能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry/create-manage.md.txt)


瞭解如何在 Skill Registry 中建立、更新、搜尋及刪除技能。
