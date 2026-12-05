---
title: "Claude 的 Enterprise Frontier Safeguards"
original_title: "Enterprise Frontier Safeguards for Claude"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/enterprise-frontier-safeguards"
lastmod: "2026-12-04T02:00:52+00:00"
---

> [!WARNING]
>
> **Preview
> --- Customer-managed storage and encryption**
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

> [!NOTE]
> **注意：** Claude 模型並非 Google 產品，其在 Google Cloud 上的供應受[服務專屬條款](https://cloud.google.com/terms/service-terms)中 AI/ML 服務章節的「Separate Offerings」條款約束。EFS 的資格、核准與計畫規則，依您與 Anthropic 適用的協議辦理。

[Enterprise Frontier Safeguards](https://www.anthropic.com/news/enterprise-frontier-safeguards)（EFS）由 Anthropic 建構，並與 Google Cloud 合作量身打造，專為符合資格的企業而設。它結合資料隱私與客戶基礎架構控制，並在前沿 Claude 模型上提供自動化濫用偵測。

Google Cloud 在 Model Garden 中為 Google 代管的 Claude 模型支援 EFS，讓推論以及您的輸入與輸出都留在您的 Google Cloud 環境內。Anthropic 代管的端點請參閱[在 Google Cloud 上使用 Claude 模型（Anthropic 代管）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/anthropic-managed.md.txt)。

本文件說明 EFS 的運作方式、支援哪些 Claude 模型，以及如何為您的 Google Cloud 專案註冊。

## EFS 在 Google 代管 Claude 模型上的運作方式

EFS 對已註冊的 Google Cloud 專案套用下列控制措施：

- **專案層級註冊。**您的機構獲核准後，您的 Google Cloud 專案即註冊加入 EFS。已註冊的專案無須接受 [Advanced AI Safety Addendum](https://cloud.google.com/terms/advanced-ai-safety-addendum)，也無須為[請求-回應記錄共用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/request-response-logging.md.txt#share-requests-responses-with-maas-partners)設定 `dataSharingEnabledProvider` 欄位。
- **零資料保留。**Anthropic 與 Google 皆不保留您的資料。採用 EFS ZDR 時，您自備儲存空間並儲存自己的資料。Anthropic 與 Google 在您的輸入與輸出寫入您的儲存空間後，都不會保留其副本。您自行設定存取政策與稽核記錄，並以自己的金鑰加密安全資料。
- **無操作人員人工審查。**Anthropic 與 Google 的人員皆不會存取您的輸入與輸出。只有自動化安全監控會存取這類資料。
- **您的資料絕不用於訓練。**無論是否使用 EFS，Google 與 Anthropic 都不會以您的輸入與輸出訓練模型或分類器。在 EFS 下，輸入與輸出僅用於自動化安全監控。
- **Safety Cases。**自動化安全監控發現風險時，會建立一個 Safety Case 供您審查。您可以從您的 Cloud Storage 值區讀取這些案例，並將其與安全資訊和事件管理 (SIEM) 系統整合。Safety Cases 不包含輸入與輸出。
- **儲存空間計費。**您可以在您的 Google Cloud 專案中使用 Cloud Storage 作為儲存空間。Google 會照常向您收取該儲存空間的費用，包括讀取、寫入與金鑰操作，以及任何適用的網路傳輸費用。

### 安全防護選項

已註冊的 Google Cloud 專案有兩個選項可用：**舊版零資料保留 (ZDR)** 與 **EFS ZDR**（Preview）。下表比較這兩個選項如何處理資料保留、加密與治理：

| 面向 | 舊版 ZDR | EFS ZDR (Preview) |
|---|---|---|
| **輸入與輸出保留** | Google 與 Anthropic 皆不為濫用監控保留輸入或輸出。請參閱[零資料保留](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention.md.txt)。 | Anthropic 與 Google 皆不保留您的資料。您自備儲存空間並儲存自己的資料。輸入與輸出在寫入您自己的儲存空間後會立即刪除。您自行設定存取政策與稽核記錄，並以自己的金鑰加密安全資料。 |
| **資料儲存與加密** | 無。 | 輸入與輸出儲存在您 Google Cloud 專案中的值區內，並以 Cloud Key Management Service (Cloud KMS) 中的客戶代管加密金鑰 (CMEK) 加密。 |
| **治理與可稽核性** | 在您的 Google Cloud 專案邊界內運作，不向合作夥伴外送記錄共用。 | 在您的 Google Cloud 專案邊界內運作，不向合作夥伴外送記錄共用。受您的 Identity and Access Management (IAM) 政策與 VPC Service Controls 周界治理。啟用 Data Access 稽核記錄時，操作會出現在 Cloud Audit Logs 中，且您可以隨時撤銷值區或金鑰的存取權。 |
| **設定** | 目前為所有符合 EFS 資格客戶的預設選項。 | 使用您的 Google Cloud 與 Anthropic 客戶團隊提供的入門指南與 Terraform 模組進行設定。 |
| **供應狀況與期限** | 適用於目前的 Claude 模型。僅就 Covered Models（例如 Claude Fable 5.2）與透過 [Cyber Verification Program (CVP)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/cyber-verification-program.md.txt) 存取的模型，符合資格的客戶可使用至 2027 年 6 月 30 日。此日期不適用於其他目前的 Claude 模型。 | 以 Preview 形式供應，適用於目前的 Claude Fable 與 Mythos 模型，作為舊版 ZDR 的選用替代方案。當這些模型的舊版 ZDR 涵蓋期限結束時，您將需要 EFS ZDR 才能維持零資料保留。 |

## 支援的模型

EFS 在 Google Cloud 上支援下列 Claude 模型系列。已註冊 EFS 的專案不需要 Advanced AI Safety Addendum，也不需要 `dataSharingEnabledProvider` 欄位。

- **Claude Mythos 模型：**所有目前版本。
- **Claude Fable 模型：**所有目前版本。

未來的 Claude 模型可能需要 EFS ZDR，而非舊版 ZDR。

平台資料保留條件請參閱[零資料保留](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention.md.txt)。

## 開始使用

已註冊的專案預設會為目前支援的 Claude 模型取得舊版 ZDR，期限至 2027 年 6 月 30 日。如要開始使用 EFS，請完成下列步驟：

1. 聯絡您的 Google Cloud 客戶團隊，提供會呼叫 Claude 的 Google Cloud 專案編號，或提交 Anthropic 的 [Enterprise Frontier Safeguards 表單](https://claude.com/form/enterprise-frontier-safeguards)。若您透過 Anthropic 的表單申請，您的 Anthropic 或 Google Cloud 客戶團隊會在確認您機構的資格後，向您收集 Google Cloud 專案編號。
2. 選用：如要使用客戶代管的 Cloud Storage 值區與 Cloud KMS 金鑰（而非舊版 ZDR），請向您的 Google Cloud 與 Anthropic 客戶團隊索取入門指南與 Terraform 模組。Anthropic 核准您的機構後，使用該模組建立值區與存取授權。在 Anthropic 的驗證入口網站中驗證您的專案，並使用 Anthropic 的 API 啟用客戶代管的儲存空間與金鑰。
3. 客戶團隊確認您的專案已註冊後，在 Google Cloud 控制台中前往 **Model Garden** 頁面。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
4. 啟用您要使用的 Claude 模型，然後[傳送線上預測請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt)。您無須接受 Advanced AI Safety Addendum，也無須設定 `dataSharingEnabledProvider` 欄位。

## 限制

- **僅限線上預測。**EFS 控制措施適用於線上預測方法，例如 `rawPredict` 與 `streamRawPredict`。[批次預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/batch.md.txt)在 Preview 期間不支援 EFS 控制措施。
- **端點與 VPC Service Controls。**客戶代管儲存空間僅適用於入門指南中列出的端點。若您使用 VPC Service Controls，其周界必須允許 EFS 服務帳戶。

## 後續步驟

- [使用 Claude 模型請求預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude)。
- 瞭解[Claude 的 Cyber Verification Program](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/cyber-verification-program.md.txt)。
- 閱讀[濫用監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt)。
- 閱讀[零資料保留](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention.md.txt)。
- 閱讀[Claude 的安全分類器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/safety)。
