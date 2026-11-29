---
title: "VPCSC 公開端點"
original_title: "VPCSC Public Endpoint"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpcsc-public-endpoint"
lastmod: "2026-11-20T00:24:58+00:00"
---

本頁說明如何使用輸入與輸出規則，允許 VPC 網路中的內部 IP 位址流量進入服務邊界。

## 參考架構

在下列參考架構中，Shared VPC 會與服務專案中的 Gemini 模型一併部署，
`ph-fm-svc-project`（基礎模型服務專案），其服務政策屬性允許已知的公開存取 Gemini Enterprise API，
以便在 Gemini Enterprise Agent Platform 上使用生成式 AI：

- 單一 VPC Service Controls 邊界
- 存取層級：已知的外部公開端點 CIDR 範圍
- 專案定義的使用者身分

![使用 VPC Service Controls 建立服務邊界的架構圖。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/images/vertex-vpcsc-cuj1.png)

## 建立存取層級

Access Context Manager 可讓 Google Cloud 機構管理員為 Google Cloud 中的
專案與資源定義精細的屬性式存取控制。管理員首先定義
[存取政策](https://docs.cloud.google.com/access-context-manager/docs/overview.md.txt#access-policies)，
也就是存取層級
[存取層級](https://docs.cloud.google.com/access-context-manager/docs/overview.md.txt#access-levels)
與服務邊界的機構層級容器。

存取層級說明了請求獲得核准所需符合的條件。範例包括：

- 裝置類型與作業系統（需要 [Chrome Enterprise Premium](https://docs.cloud.google.com/chrome-enterprise-premium/docs/overview.md.txt) 授權）
- IP 位址
- 使用者身分

在此參考架構中，會使用公開 IP 子網路存取層級來
建立 VPC Service Controls 存取政策。

1. 在 Google Cloud 控制台頂端的專案選取器中，按一下**全部**
   分頁，然後選取您的機構。

2. 依照
   [建立基本存取層級](https://docs.cloud.google.com/access-context-manager/docs/create-basic-access-level.md.txt)
   頁面的指示建立基本存取層級。請指定下列選項：

   1. 在**建立條件於**下方，選擇**基本模式**。
   2. 在**存取層級標題**欄位中，輸入 `corp-public-block`。
   3. 在**條件**區段中，針對**符合條件時，傳回**選項，選擇 **TRUE**。
   4. 在 **IP 子網路**下方，選擇**公開 IP**。
   5. 在 IP 位址範圍處，指定需要存取 VPC Service Controls 邊界的外部 CIDR 範圍。

## 建立 VPC Service Controls 服務邊界

當您
[建立服務邊界](https://docs.cloud.google.com/vpc-service-controls/docs/create-service-perimeters.md.txt#create-perimeter)時，除了受保護的專案外，還可以在建立
VPC Service Controls 邊界時指定存取層級（IP 位址），以允許從邊界外部存取受保護的服務。
將 VPC Service Controls 與 Shared VPC 搭配使用時，最佳做法是建立一個大型
邊界，包含主機專案與服務專案；如果只選取
邊界中的服務專案，屬於服務專案的網路端點會看似位於邊界之外，
因為子網路與主機專案相關聯。

### 選取新邊界的設定類型

在本節中，您會在
[試行模式](https://docs.cloud.google.com/vpc-service-controls/docs/service-perimeters.md.txt#dry-run-mode)下建立 VPC Service Controls 服務邊界。
在試行模式下，邊界會像已強制執行一樣記錄違規情形，但不會阻止對受限制服務的存取。
建議您在
[切換至強制執行模式](https://docs.cloud.google.com/vpc-service-controls/docs/manage-dry-run-configurations.md.txt#enforce-configuration)之前，
先使用試行模式，這是最佳做法。

1. 在 Google Cloud 控制台導覽選單中，依序按一下**安全性**與
   **VPC Service Controls**。

   [前往 VPC Service Controls 頁面](https://console.cloud.google.com/security/service-perimeter)
2. 如果系統提示，請選取您的機構、資料夾或專案。

3. 在 **VPC Service Controls** 頁面上，按一下**試行模式**。

4. 按一下**新增邊界**。

5. 在**新增 VPC Service Perimeter** 分頁中，於**邊界名稱**方塊內
   為邊界輸入名稱。否則，接受預設值。

   邊界名稱長度上限為 50 個字元，必須以字母開頭，且只能包含 ASCII 拉丁字母（a-z、A-Z）、
   數字（0-9）或底線（_）。邊界名稱區分大小寫，
   且在存取政策中必須是唯一的。

### 選取要保護的資源

1. 按一下**要保護的資源**。

2. 如要新增要保護的專案或 VPC 網路，
   請執行下列操作：

   1. 按一下**新增資源**。

   2. 如要將專案新增至邊界，請在**新增資源**窗格中，
      按一下**新增專案**。

      1. 如要選取專案，請在**新增專案**對話框中，選取該
         專案的核取方塊。請選取下列專案的核取方塊：

         - `aiml-host-project`
         - `ph-fm-svc-project`
      2. 按一下**新增選取的資源**。新增的專案會顯示在
         **專案**區段中。

### 選取受限制的服務

在此參考架構中，受限制 API 的範圍有限，
僅啟用 Gemini 所需的 API。
不過，最佳做法是建議您在建立邊界時限制所有服務，
以降低 Google Cloud 服務資料外洩的風險。

> [!NOTE]
> **注意：**此範例展示基本 Agent Platform 實作的模式。如果您使用其他服務，請將這些服務新增至受限制服務清單。

如要選取要在邊界內保護的服務，請執行下列操作：

1. 按一下**受限制的服務**。

2. 在**受限制的服務**窗格中，按一下**新增服務**。

3. 在**指定要限制的服務**對話框中，選取
   **Agent Platform API**。

4. 按一下**新增 Agent Platform API**。

### 選用：選取 VPC 可存取的服務

[VPC 可存取的服務](https://docs.cloud.google.com/vpc-service-controls/docs/vpc-accessible-services.md.txt)
設定會限制可從服務邊界內的網路端點存取的
服務集合。在此參考架構中，我們保留
**所有服務**的預設設定。

1. 按一下 **VPC 可存取的服務**。

2. 在 **VPC 可存取的服務**窗格中，選取**所有服務**。

### 選取存取層級

請執行下列操作，允許從邊界外部存取受保護的資源：

1. 按一下**存取層級**。

2. 按一下**選擇存取層級**方塊。

   您也可以在邊界建立後
   [新增存取層級](https://docs.cloud.google.com/vpc-service-controls/docs/manage-service-perimeters.md.txt#add-access-level)。
3. 選取與 `corp-public-block` 存取層級對應的核取方塊。

### 輸入與輸出政策

在此參考架構中，您不需要在
**輸入政策**或**輸出政策**窗格中指定任何設定。

### 建立邊界

完成上述設定步驟後，請按一下**建立邊界**以建立
邊界。

## 在試行模式下驗證您的邊界

在此參考架構中，服務邊界是在試行模式下設定的，讓您可以在不強制執行的情況下測試存取政策的影響。這表示您可以看到政策在啟用後對環境造成的影響，但不會有中斷合法流量的風險。

在試行模式下驗證邊界後，
[將其切換至強制執行模式](https://docs.cloud.google.com/vpc-service-controls/docs/manage-dry-run-configurations.md.txt#enforce-configuration)。

如要瞭解如何在試行模式下驗證邊界，請參閱
[VPC Service Controls 試行模式記錄](https://www.youtube.com/watch?v=_l-ei3ZlgWc)。
