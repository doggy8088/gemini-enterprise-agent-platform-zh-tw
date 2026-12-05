---
title: "CodeMender"
original_title: "CodeMender"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender"
lastmod: "2026-12-04T00:47:36+00:00"
---

> [!WARNING]
> **Preview**
>
>
> This product or feature is subject to the "Pre-GA Offerings Terms" in the
> General Service Terms section of the
> [Service Specific Terms](https://cloud.google.com/terms/service-terms#1),
> and the
> [Additional Terms for Generative AI Preview Products](https://cloud.google.com/trustedtester/aitos).
> Pre-GA products and features are available "as is" and might have limited
> support. For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).
>
>
> Pre-GA products are in various stages of internal testing and review. As such,
> customers should closely supervise the use of CodeMender, and not use CodeMender
> in situations where serious errors cannot be corrected. This product is made
> available to Customers solely for limited testing and evaluation, and may not be
> used for commercial or production purposes.
>
>
> You may only use CodeMender to analyze (i) source code that you own or are authorized to use or (ii) open source code distributed under an OSI-approved license. You must use this offering solely for legitimate security defense purposes (and not for unauthorized testing, exploitation, or cyberattacks) in compliance with the
> [Google Cloud Acceptable Use Policy](https://cloud.google.com/terms/aup?e=48754805)
> and the [Generative AI Prohibited Use Policy](https://policies.google.com/terms/generative-ai/use-policy). When using CodeMender built with a
> Google Cyber Model or Google Frontier Cyber Model, or a Google Frontier Model,
> your access to and use of those models is also governed by Sections 31 and 34 of
> the
> [Service Specific Terms](https://cloud.google.com/terms/service-terms#1),
> respectively.
>
>
> When disabling human confirmation of write and tool execution actions (as
> described in the
> [configuration file parameters](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment.md.txt#configuration-file)), Customer is responsible for such
> modification under Section 20(j) ("Modifying, Disregarding, or Disabling Safety
> Filters") of the Service Specific Terms. The customer agrees not to
> automatically bypass or circumvent other responses requiring human
> confirmation.

<br />

先進 AI 模型的推出，引發了各界對程式碼弱點的廣泛擔憂。隨著攻擊者取得產生攻擊程式的新能力，安全性團隊承受巨大的時間壓力，必須主動尋找並修復弱點，以免攻擊者加以利用。

CodeMender 是一個 AI 程式碼安全性代理程式，可以在您的程式碼集中尋找、驗證深層弱點並產生修補程式。CodeMender 在 LLM 外圍包覆了一套經過微調的框架，使用 Google DeepMind 設計的提示詞、技能與編排邏輯，將模型轉變為專精於程式碼安全性的代理程式系統。

## 運作方式

> [!NOTE]
> **注意：** CodeMender 目前以 Public Preview 形式提供給有限的客戶群。請聯絡您的業務團隊取得存取權。

CodeMender 能處理現代企業環境的規模與多樣性，這類環境中的程式碼橫跨多種語言與系統類型：

- **尋找弱點**：使用由代理程式引導的 LLM 掃描您的程式碼集，運用專門工具與提示詞工程，讓模型聚焦於安全性缺陷。或者，您也可以從外部安全性掃描工具匯入弱點清單。
- **驗證弱點**：建置程式碼並嘗試利用找到的弱點，以驗證它們是否可被利用。這有助於優先處理已確認的弱點，並降低誤判率。
- **修復弱點**：產生並測試與您的程式碼集語言相容的修補程式。

在這三個階段中，您都可以向 CodeMender 提供情境，確保它考量到您的應用程式與威脅模型的細微差異。LLM 結合 CodeMender 經微調的框架，能提供比單獨使用 LLM 尋找與修復弱點更高品質的結果。

## 系統架構

從使用者的角度來看，CodeMender 系統由兩個元件組成：

- **Agent**：一個託管的多代理程式系統，執行核心業務邏輯與推理。
- **Client**：在您的電腦上執行的用戶端，同時作為 CLI（用於發出指令並查看輸出）與常駐程式（代表代理程式執行指令，並可選擇在本機程序層級沙箱內隔離，以安全地編譯程式碼、執行測試並驗證弱點）。

## 支援的語言與框架

CodeMender 預設支援下列語言：C/C++、C# / .NET、Go、
Java、JavaScript 與 TypeScript、Kotlin、Python、Ruby、Rust 與 PHP。
此外，它也廣泛支援這些
語言中的標準程式庫，以及常見的企業框架（例如 HTML/CSS、Django、
Flask、React、Spring Boot、ASP.NET 與 Express）。

列出的程式語言並非硬性限制。由於 CodeMender 是
AI 程式碼安全性代理程式，它可以分析並修復任何
由底層模型支援的語言程式碼。一般而言，任何
非專有語言都受到支援。

### 掃描其他程式語言

您可以透過下列任一方式，設定 CodeMender 掃描其
預設集合以外的程式語言：

- **全域設定**：將該程式語言的副檔名加入全域 CodeMender `~/.codemender/config.yaml` 設定檔案的 `scan.extensions.include` 區段。
- **個別存放庫設定**：將該程式語言的副檔名加入存放庫中 CodeMender `config.yaml` 設定檔案的 `scan.extensions.include` 區段。

例如，如要掃描其他語言或指令碼格式：

```yaml
scan:
  extensions:
    include:
      # Default languages
      - .py
      - .java
      - .go
      - .js
      - .jsx
      - .mjs
      - .cjs
      - .ts
      - .tsx
      - .c
      - .cc
      - .cpp
      - .cxx
      - .h
      - .hpp
      - .cs
      - .rs
      - .kt
      - .kts
      - .rb
      - .php
      # Additional / custom languages
      - .swift
      - .scala
      - .sh

  # Exclude build, dependency, cache, and artifact directories
  exclude_dirs:
    - node_modules
    - vendor
    - dist
    - bin
    - target
    - obj
    - build
    - .gradle
```

如需設定掃描選項的詳細資訊，請參閱[設定
參數（`config.yaml`）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment#configuration-file)。

### 品質說明

CodeMender 不會發布正式的個別語言評估。預設
語言反映了我們基準涵蓋範圍最廣的領域；其他
語言的結果會有所不同。如果您的機構需要優先針對特定語言
進行更深入的評估或納入預設支援，請聯絡您的 Google 客戶團隊。

## 支援的模型

CodeMender 支援下列模型：

#### 點按展開支援的模型

- [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)
- [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt)
- [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt)
- [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt)
- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt)
- [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview

CodeMender 也支援
[Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt)、Gemini 4 Argon Cyber Permissive 與 Gemini 4 Carbon for cyber，適用於透過
[Fairwind Program](https://deepmind.google/fairwind-program/) 取得存取權的客戶。

Gemini 4 Argon（`gemini-4-argon`）、Gemini 4 Carbon
（`gemini-4-carbon`）與 Gemini 4 Hydrogen
（`gemini-4-hydrogen`）包含內建的網路安全防護功能，
可能會封鎖涉及攻擊程式產生或弱點驗證的請求。
`gemini-4-argon`、`gemini-4-carbon` 或 `gemini-4-hydrogen`
上的任何安全性封鎖都會自動觸發對 Gemini 3.8 Flash Cyber
（`gemini-3.8-flash-cyber`）的重試，如果您的專案
無法存取 Gemini 3.8 Flash Cyber，則會改為退回
Gemini 3.8 Flash（`gemini-3.8-flash`）。

`cm verify` 使用網路安全模型時效果最佳。如果您的專案透過
Fairwind Program 取得存取權，請使用 `--model` 旗標傳入其中一個模型，例如
`--model gemini-3.8-flash-cyber`。

如要在執行 CodeMender CLI 指令時指定模型，請參閱[指定模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt#specifying-the-model)。

## 支援的區域

CodeMender 在全球皆可使用。

## 追蹤 token 使用量

CodeMender 在兩個地方顯示 token 消耗量：指令執行時的即時狀態列，以及指令成功完成時的一行摘要。計數涵蓋目前工作階段的輸入、輸出與總 token 數。

### 即時狀態列

當 `cm find`、`cm fix`、`cm verify` 或 `cm session resume` 執行時，傳入 `--compact` 旗標即可顯示隨著代理程式工作持續更新的狀態列：

```bash
cm find ./src/auth/ --compact
```

狀態列會報告累計的工作階段總計：

```bash
Tokens: 40k in / 12k out / 60k total
```

恢復的工作階段會從先前執行中斷處繼續計數。`total` 計數可能包含模型的內部推理 token，因此可能超過 `in + out`。

### 結束摘要

當指令成功完成且至少執行了一個工具步驟時，CodeMender 會列印一行摘要，包含經過時間與 token 總計：

```bash
✅ Completed 14 tool steps in 3m 42s | Tokens: 40k in / 12k out / 60k total
```

### 計費的 token 使用量

如要查看整個 Google Cloud 專案的累計計費 token 使用量與費用趨勢，請參閱 Cloud Billing 中的[查看您的帳單報告與費用趨勢](https://docs.cloud.google.com/billing/docs/how-to/reports.md.txt)。

## 開始使用 CLI

設定 CLI 工具並初始化您的工作區，即可開始掃描。

> [!WARNING]
> **警告：** CodeMender 會執行指令，且可能直接在您的主機系統上修改檔案。根據預設，這些指令會在本機程序層級沙箱內執行，並受限於您的工作區目錄與指令政策。如果您停用沙箱（在 `config.yaml` 中或使用 `--sandbox=false` 旗標），或略過路徑或指令邊界（使用 `--allow-all-paths` 或 `--allow-all-commands` 旗標），請在隔離的 VM 或容器中執行 CLI，以保護您的主機系統。

### 必要條件

在初始化 CodeMender CLI 之前，請確保您的環境已正確準備：

- **[設定 Google Cloud 專案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment.md.txt#gcp-project-setup-iam-permissions)：** 設定您的 Google Cloud 專案，並啟用必要的 API 與 IAM 角色。
- **[下載 CodeMender CLI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment.md.txt#download-cli)：** 下載並安裝適用於您作業系統的 CodeMender CLI 執行檔。
- **[設定 Google Cloud 憑證與專案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment.md.txt#configure-credentials)：** 設定 Google Cloud Application Default Credentials (ADC)，並設定您的目標專案以驗證 CLI。
- **佈建您的原始碼：** 將您要掃描的專案原始碼複製（clone）或複製一份到您的工作區。
- **[設定沙箱](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment.md.txt#sandbox-configuration)：** 為沙箱環境定義目錄掛載、網路存取設定檔與安全性例外。

### 指定模型

根據預設，CodeMender 使用 Gemini 3.8 Flash。如要覆寫預設模型，請傳入 `--model` 旗標並附上對應的模型識別碼：

- Gemini 3.8 Flash（預設）：`--model gemini-3.8-flash`
- Gemini 3.8 Flash Cyber：`--model gemini-3.8-flash-cyber`
- Gemini 4 Argon：`--model gemini-4-argon`
- Gemini 4 Argon Cyber Permissive：`--model gemini-4-argon-cyber-permissive`
- Gemini 4 Carbon：`--model gemini-4-carbon`
- Gemini 4 Carbon for cyber：`--model gemini-4-carbon-cyber-permissive`
- Gemini 4 Hydrogen：`--model gemini-4-hydrogen`
- Gemini 4 Neon：`--model gemini-4-neon`
- Gemini 3.7 Flash：`--model gemini-3.7-flash`（於 2027 年 1 月 28 日淘汰）
- Gemini 3.6 Flash：`--model gemini-3.6-flash`（已淘汰；自 2026 年 11 月 19 日起封鎖新專案與未啟用的專案；於 2027 年 1 月 28 日淘汰）
- Gemini 3.5 Flash：`--model gemini-3.5-flash`
- Gemini 3.1 Pro Preview：`--model gemini-3.1-pro-preview`

對於啟用中的專案，已淘汰的模型在淘汰日期前仍可使用，CLI 在您使用時會列印
警告。模型淘汰後，使用該模型的請求將會失敗。
請在淘汰日期前切換到 Gemini 3.8 Flash。

下列指令支援 `--model` 旗標：

- `cm find`
- `cm verify`
- `cm fix`

如要在執行上述任何指令時指定模型，請使用下列語法：

```bash
cm COMMAND TARGET --model MODEL_NAME
```

## 安全性與資料隱私

下列各節概述 CodeMender 的安全性模型、資料保留政策與存取控制：

### CodeMender 會將哪些資料傳送到雲端？

使用 CodeMender 時，本機 CLI 工具會居中管理您程式碼的存取，因此您的完整原始碼存放庫不會上傳到 Google 的伺服器，託管代理程式也不會自行複製這些存放庫。

相反地，CLI 會嚴格將傳送給 Google 託管代理程式的資料限縮在本機範圍內，其中包括：

- 目標檔案內容或程式碼片段、弱點資訊、提議的修補程式，以及指令執行結果。
- 中繼資料、診斷資訊、錯誤，以及使用遙測資料（例如消耗的 token 與指令持續時間）。

**我們絕不會使用您的客戶原始碼來訓練底層模型權重。**

### 保留政策為何？

CodeMender 採用嚴格的短期資料保留政策：

- **最長保留 7 天：** 我們會在 Gemini Enterprise Agent Platform 儲存空間中保留工作階段資料（包括程式碼片段與追蹤狀態）最多 7 天，讓使用者能順暢地恢復中斷的掃描。7 天後，系統會自動刪除這些資料（請參閱 [Zero Data Retention](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention.md.txt)）。
- **明確刪除：** 客戶無須等待 7 天；他們可以呼叫 `DeleteInteraction`，立即清除所有工作階段資料。
- **暫時性發現結果：** 我們不會將弱點發現結果與修補程式儲存在長期資料庫中；它們會在管線執行期間累積在記憶體中。

### 誰可以存取這些資料？

CodeMender 在人員可見度方面採用「零資料存取」方式：

- **無人員存取：** 任何人員群組或 Google 工程師都無法在正式環境中讀取客戶資料。
- **無操作人員可見度：** 即使是正式環境的偵錯與錯誤追蹤，Google 操作人員也受到限制，無法查看客戶原始碼情境或暫時性工作階段狀態。
- **嚴格隔離：** 我們依機構與客戶計費專案，對所有資料進行邏輯隔離與存取控制，以在共用基礎架構中保護租戶隱私。
- **VPC Service Controls (VPC-SC)：** 為了進一步保護您的環境，CodeMender 的架構完整支援 VPC-SC。這讓您可以在 Google Cloud 資源周圍定義安全的防護範圍，在您的本機資料傳送到雲端推理引擎時，協助降低任何資料外洩風險。

## 後續步驟

如需詳細操作說明，請參閱下列指南：

- [安裝並設定 CLI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment.md.txt)
- [掃描並驗證程式碼弱點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/scan-and-verify.md.txt)
- [CodeMender 尋找模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/find-modes.md.txt)
- [與 CI/CD 整合](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/integrate-with-cicd.md.txt)
- [匯入第三方安全性發現結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/import-findings.md.txt)
- [修復程式碼弱點並管理差異](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/fix-and-patch.md.txt)
- [管理工作階段並匯出報告](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/manage-sessions.md.txt)
