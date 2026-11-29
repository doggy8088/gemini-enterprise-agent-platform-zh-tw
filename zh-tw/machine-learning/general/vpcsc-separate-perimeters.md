---
title: "VPC Service Controls 個別服務邊界"
original_title: "VPCSC Separate Perimeters"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpcsc-separate-perimeters"
lastmod: "2026-11-20T00:25:16+00:00"
---

在 Shared VPC 架構中，主專案的網路會與服務專案共用。直到最近，這種架構還無法將這些專案分隔到不同的邊界。隨著以私人 IP 位址為基礎的輸入與輸出規則推出，主專案與服務專案現在可以位於不同的邊界，同時透過這些規則維持受控的存取。

## 參考架構

服務政策中使用了下列屬性：

- VPC Service Controls 邊界
- Access Context Manager 私人 IP 位址
- 輸入與輸出規則

在網路元件中，這個架構使用
[Private Service Connect 端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/googleapi-access-methods.md.txt#psc)
來存取 Google API。

![使用 VPC Service Controls 建立服務邊界的架構圖。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/images/vertex-vpcsc-cuj3.png)

在此參考架構中，輸入與輸出規則及私人 IP 位址用於控制 Compute Engine 執行個體與 Agent Platform API 之間的存取，適用的服務邊界與專案如下：

| 邊界 | 邊界內的專案 |
|---|---|
| `aiml-host-perimeter` | `aiml-host-project` |
| `high-trust-svc-perimeter` | `ph-fm-svc-project-1` |
| `low-trust-svc-perimeter` | `ph-fm-svc-project-2`、`ph-fm-svc-project-3` |

各服務專案自身的 Compute Engine 執行個體對 Agent Platform API 的存取，由 VPC Service Controls 輸入與輸出規則控制。這些規則使用以私人 IP 位址設定的 Access Context Manager 存取層級，允許與各服務專案共用的子網路存取各自所屬的邊界。

## 選用：為機構公開流量建立存取層級

如果您的終端使用者需要透過 Google Cloud 控制台存取 Gemini Enterprise Agent Platform，請依照本節的指示建立一個供 VPC Service Controls 使用的存取層級。不過，如果對 API 的存取完全是透過程式化方式從私人來源進行（例如透過地端環境的
[Private Google Access for on-premises](https://docs.cloud.google.com/vpc/docs/configure-private-google-access-hybrid.md.txt)
或 Cloud Workstations），則不需要存取層級。

在此參考架構中，我們使用 CIDR 範圍 `corp-public-block`，允許機構員工流量存取 Google Cloud 控制台。

Access Context Manager 可讓 Google Cloud 機構管理員為 Google Cloud 中的資源定義精細的屬性式存取控制。

存取層級說明了請求獲得核准所需符合的條件。範例包括：

- 裝置類型與作業系統（需要 Chrome Enterprise Premium 授權）
- IP 位址
- 地理位置
- 使用者身分

如果這是貴機構第一次使用 Access Context Manager，管理員必須定義[存取政策](https://docs.cloud.google.com/access-context-manager/docs/overview.md.txt#access-policies)，也就是[存取層級](https://docs.cloud.google.com/access-context-manager/docs/overview.md.txt#access-levels)與服務邊界的容器。步驟如下：

1. 在 Google Cloud 控制台頂端的專案選取器中，按一下**全部**分頁，然後選取您的機構。
2. 依照[建立基本存取層級](https://docs.cloud.google.com/access-context-manager/docs/create-basic-access-level.md.txt)頁面的指示建立基本存取層級。請指定下列選項：
   1. 在**建立條件於**下方，選擇**基本模式**。
   2. 在**存取層級標題**欄位中，輸入 `corp-public-block`。
   3. 在**條件**區段中，針對**符合條件時，傳回**選項，選擇 **TRUE**。
   4. 在 **IP 子網路**下方，選擇**公開 IP**。
   5. 在 IP 位址範圍處，指定需要存取 VPC Service Controls 邊界的外部 CIDR 範圍。

## 建立 VPC Service Controls 服務邊界

當您[建立服務邊界](https://docs.cloud.google.com/vpc-service-controls/docs/create-service-perimeters.md.txt)時，其中一種允許從邊界外部存取受保護服務的方式，就是建立存取層級（在我們的範例中使用 IP 位址）。在此參考架構中，會建立多個服務邊界，使用輸入與輸出規則來控制對 Agent Platform API 與 Compute Engine API 通訊的存取，方式如下：

- 屬於服務專案 `ph-fm-svc-project-1` 的運算資源所在子網路，可從 `aiml-host-project` 存取 `ph-fm-svc-project-1` 中的 Agent Platform API 與 Compute Engine API。
- 屬於服務專案 `ph-fm-svc-project-2` 與 `ph-fm-svc-project-3` 的運算資源所在子網路，可從 `aiml-host-project` 存取專案 `ph-fm-svc-project-2` 與專案 `ph-fm-svc-project-3` 中的 Agent Platform API 與 Compute Engine API。

每個服務專案都可存取主專案中的 Compute Engine API（因為在特定服務專案中建立運算資源時，主專案與服務專案之間會發生雙向流量）。

在此參考架構中，會為每個子網路建立一個存取層級，以使用輸入與輸出規則，允許主專案邊界與各服務專案邊界之間所需的流量。

### 建立存取層級 `gce-subnet-1`

1. 在 Google Cloud 控制台頂端的專案選取器中，按一下**全部**分頁，然後選取您的機構。
2. 依照[建立基本存取層級](https://docs.cloud.google.com/access-context-manager/docs/create-basic-access-level.md.txt)頁面的指示建立基本存取層級。請指定下列選項：
   1. 在**建立條件於**下方，選擇**基本模式**。
   2. 在**存取層級標題**欄位中，輸入 `gce-subnet-1`。
   3. 在**條件**區段中，針對**符合條件時，傳回**選項，選擇 **TRUE**。
   4. 在 **IP 子網路**下方，選擇**私人 IP**。
   5. 選取 **VPC 網路**，找出您的**專案**，然後選取您的 **VPC 名稱**。
   6. 在** IP 子網路**處，選取代表主專案與 `ph-fm-svc-project-1` 共用之子網路的 CIDR 範圍。

### 建立存取層級 `gce-subnet-2`

1. 在 Google Cloud 控制台頂端的專案選取器中，按一下**全部**分頁，然後選取您的機構。
2. 依照[建立基本存取層級](https://docs.cloud.google.com/access-context-manager/docs/create-basic-access-level.md.txt)頁面的指示建立基本存取層級。請指定下列選項：
   1. 在**建立條件於**下方，選擇**基本模式**。
   2. 在**存取層級標題**欄位中，輸入 `gce-subnet-2`。
   3. 在**條件**區段中，針對**符合條件時，傳回**選項，選擇 **TRUE**。
   4. 在 **IP 子網路**下方，選擇**私人 IP**。
   5. 選取 **VPC 網路**，找出您的**專案**，然後選取您的 **VPC 名稱**。
   6. 在** IP 子網路**處，選取代表主專案與 `ph-fm-svc-project-2` 共用之子網路的 CIDR 範圍。

### 建立存取層級 `gce-subnet-3`

1. 在 Google Cloud 控制台頂端的專案選取器中，按一下**全部**分頁，然後選取您的機構。
2. 依照[建立基本存取層級](https://docs.cloud.google.com/access-context-manager/docs/create-basic-access-level.md.txt)頁面的指示建立基本存取層級。請指定下列選項：
   1. 在**建立條件於**下方，選擇**基本模式**。
   2. 在**存取層級標題**欄位中，輸入 `gce-subnet-3`。
   3. 在**條件**區段中，針對**符合條件時，傳回**選項，選擇 **TRUE**。
   4. 在 **IP 子網路**下方，選擇**私人 IP**。
   5. 選取 **VPC 網路**，找出您的**專案**，然後選取您的 **VPC 名稱**。
   6. 在** IP 子網路**處，選取代表主專案與 `ph-fm-svc-project-3` 共用之子網路的 CIDR 範圍。

## `aiml-host-perimeter` 的設定步驟

### 選取新邊界的設定類型

在本節中，您會在[試行模式](https://docs.cloud.google.com/vpc-service-controls/docs/service-perimeters.md.txt#dry-run-mode)下建立 VPC Service Controls（`aiml-host-perimeter`）服務邊界。在試行模式下，邊界會像已強制執行一樣記錄違規情形，但不會阻止對受限制服務的存取。建議您在切換至強制執行模式之前先使用試行模式，這是最佳做法。

1. 在 Google Cloud 控制台導覽選單中，依序按一下**安全性**與
   **VPC Service Controls**。

   [前往安全性頁面](https://console.cloud.google.com/security)
2. 如果系統提示，請選取您的機構、資料夾或專案。

3. 在 **VPC Service Controls** 頁面上，按一下**試行模式**。

4. 按一下**新增邊界**。

5. 在**新增 VPC Service Perimeter** 分頁中，於**邊界名稱**方塊內
   為邊界輸入名稱，例如 `aiml-host-perimeter`。

   邊界名稱長度上限為 50 個字元，必須以字母開頭，且只能包含 ASCII 拉丁字母（`a-z`、`A-Z`）、數字
   （`0-9`）或底線（`_`）。邊界名稱區分大小寫，且在存取政策中必須是唯一的。
6. 接受邊界的預設設定。

### 選取要保護的資源

1. 按一下**要保護的資源**。
2. 如要新增要保護的專案或 VPC 網路，請執行下列操作：
   1. 按一下**新增資源**。
   2. 如要將專案新增至邊界，請在**新增資源**窗格中，按一下**新增專案**。
      1. 選取您要新增的專案，在此案例中為 `aiml-host-project`。
      2. 按一下**新增選取的資源**。新增的專案會顯示在**專案**區段中。

### 選取受限制的服務

在此參考架構中，受限制 API 的範圍有限，僅啟用 Gemini Enterprise Agent Platform 所需的 API。不過，最佳做法是建議您在建立邊界時限制所有服務，以降低 Google Cloud 服務資料外洩的風險。

> [!NOTE]
> **注意：**此範例展示基本 Gemini Enterprise Agent Platform 實作的模式。如果您使用其他 Gemini Enterprise Agent Platform 或 Gemini 服務，請將這些服務新增至受限制服務清單。

如要選取要在邊界內保護的服務，請執行下列操作：

1. 按一下**受限制的服務**。
2. 在**受限制的服務**窗格中，按一下**新增服務**。
3. 在**指定要限制的服務**對話框中，選取 Compute Engine API。
4. 按一下**新增 Compute Engine API**。

### 選用：選取 VPC 可存取的服務

**VPC 可存取的服務**設定會限制可從服務邊界內的網路端點存取的服務集合。在此參考架構中，我們保留**所有服務**的預設設定。

### 選用：選取存取層級

如果您在前面的章節中建立了企業 CIDR 存取層級，請執行下列操作，以允許從邊界外部存取受保護的資源：

1. 按一下**存取層級**。
2. 按一下**選擇存取層級**方塊。

   您也可以在邊界建立後
   [新增存取層級](https://docs.cloud.google.com/vpc-service-controls/docs/manage-service-perimeters.md.txt#add-access-level)。
3. 選取與該存取層級對應的核取方塊。
   （在此參考架構中，這個存取層級是 `corp-public-block`。）

### 設定輸入政策

在特定服務專案中建立運算資源時，主專案與服務專案之間會發生雙向通訊，因為主專案擁有包含與服務專案共用之子網路的 VPC 網路。在本節中，您要設定一條輸入規則，允許所有三個服務專案存取主專案中的運算資源，以處理這些流量。

1. 在左側選單中，按一下**輸入政策**。
2. 按一下**新增規則**。
3. 在**輸入規則**窗格中，執行下列操作：
   1. 在 **FROM 屬性**中，選取 API 用戶端的下列 FROM 屬性：
      1. **身分**：任何身分
      2. **來源**：專案（`ph-fm-svc-project-1`、`ph-fm-svc-project-2`、`ph-fm-svc-project-3`）
   2. 在 **TO 屬性**中，選取 Google Cloud 服務與資源的下列 TO 屬性：
      1. **專案**：所有專案
      2. **服務**：選取的服務
      3. **選取的服務**：Compute Engine API
      4. **方法**：所有方法

### 設定輸出政策

在本節中，您要設定兩條輸出規則。

#### 第一條輸出規則

由於主專案擁有與 `ph-fm-svc-project-1` 共用的子網路，因此需要一條輸出規則，允許該子網路從主專案的邊界存取 `ph-fm-svc-project-1` 的邊界。當終端使用者使用設定的存取層級，在服務專案中建立運算資源時，企業存取層級可啟用建立運算執行個體所需的雙向通訊。

1. 在左側選單中，按一下**輸出政策**。
2. 按一下**新增規則**。
3. 在**輸出規則**窗格中，執行下列操作：
   1. 在 **FROM 屬性**中，選取 API 用戶端的下列 FROM 屬性：
      1. **身分**：任何身分
      2. 選取**啟用存取層級輸出來源**。
      3. **存取層級** `corp-public-block` 與 `gce-subnet-1`。
   2. 在 **TO 屬性**中，選取 Google Cloud 服務與資源的下列 TO 屬性：
      1. **專案**：選取的專案
      2. **新增專案**：`ph-fm-svc-project-1`
      3. **服務**：所有服務

#### 第二條輸出規則

由於主專案擁有與 `ph-fm-svc-project-2` 與 `ph-fm-svc-project-3` 共用的子網路，因此需要一條輸出規則，允許這些子網路從主專案的邊界存取服務專案的邊界。當終端使用者使用設定的存取層級，在服務專案中建立運算資源時，企業存取層級可啟用建立運算執行個體所需的雙向通訊。

1. 在左側選單中，按一下**輸出政策**。
2. 按一下**新增規則**。
3. 在**輸出規則**窗格中，執行下列操作：
   1. 在 **FROM 屬性**中，選取 API 用戶端的下列 FROM 屬性：
      1. **身分**：任何身分
      2. 選取**啟用存取層級輸出來源**。
      3. **存取層級** `corp-public-block`、`gce-subnet-2` 與 `gce-subnet-3`。
   2. 在 **TO 屬性**中，選取 Google Cloud 服務與資源的下列 TO 屬性：
      1. **專案**：選取的專案
      2. **新增專案**：`ph-fm-svc-project-2`、`ph-fm-svc-project-3`
      3. **服務**：所有服務

### 建立邊界

完成上述設定步驟後，請按一下**建立邊界**以建立邊界。

## `high-trust-svc-perimeter` 的設定步驟

### 選取新邊界的設定類型

1. 在 Google Cloud 控制台導覽選單中，依序按一下**安全性**與
   **VPC Service Controls**。

   [前往安全性頁面](https://console.cloud.google.com/security)
2. 如果系統提示，請選取您的機構、資料夾或專案。

3. 在 **VPC Service Controls** 頁面上，按一下**試行模式**。

4. 按一下**新增邊界**。

5. 在**新增 VPC Service Perimeter** 分頁中，於**邊界名稱**方塊內
   為邊界輸入名稱，例如 `high-trust-svc-perimeter`。

   邊界名稱長度上限為 50 個字元，必須以字母開頭，且只能包含 ASCII 拉丁字母（`a-z`、`A-Z`）、數字
   （`0-9`）或底線（`_`）。邊界名稱區分大小寫，且在存取政策中必須是唯一的。
6. 接受邊界的預設設定。

### 選取要保護的資源

1. 按一下**要保護的資源**。
2. 如要新增要保護的專案或 VPC 網路，請執行下列操作：
   1. 按一下**新增資源**。
   2. 如要將專案新增至邊界，請在**新增資源**窗格中，按一下**新增專案**。
      1. 選取您要新增的專案，在此案例中為 `ph-fm-svc-project-1`。
      2. 按一下**新增選取的資源**。新增的專案會顯示在**專案**區段中。

### 選取受限制的服務

在此參考架構中，受限制 API 的範圍有限，僅啟用 Gemini 所需的 API。不過，最佳做法是建議您在建立邊界時限制所有服務，以降低 Google Cloud 服務資料外洩的風險。

> [!NOTE]
> **注意：**此範例展示基本 Gemini Enterprise Agent Platform 實作的模式。如果您使用其他 Gemini Enterprise Agent Platform 或 Gemini 服務，請將這些服務新增至受限制服務清單。

如要選取要在邊界內保護的服務，請執行下列操作：

1. 按一下**受限制的服務**。
2. 在**受限制的服務**窗格中，按一下**新增服務**。
3. 在**指定要限制的服務**對話框中，選取 Compute Engine API。
4. 按一下**新增 Compute Engine API**。
5. 在**受限制的服務**窗格中，按一下**新增服務**。
6. 在**指定要限制的服務**對話框中，選取 Agent Platform API。
7. 按一下**新增 Agent Platform API**。

### 選用：選取 VPC 可存取的服務

**VPC 可存取的服務**設定會限制可從服務邊界內的網路端點存取的服務集合。在此參考架構中，我們保留**所有服務**的預設設定。

### 選用：選取存取層級

如果您在前面的章節中建立了企業 CIDR 存取層級，請執行下列操作，以允許從邊界外部存取受保護的資源：

1. 按一下**存取層級**。
2. 按一下**選擇存取層級**方塊。

   您也可以在邊界建立後
   [新增存取層級](https://docs.cloud.google.com/vpc-service-controls/docs/manage-service-perimeters.md.txt#add-access-level)。
3. 選取與該存取層級對應的核取方塊。
   （在此參考架構中，這個存取層級是 `corp-public-block`。）

### 設定輸入政策

由於主專案擁有與 `ph-fm-svc-project-1` 共用的子網路，因此需要一條輸入規則，允許該子網路從主專案存取 `ph-fm-svc-project-1` 的邊界。這可讓 `ph-fm-svc-project-1` 的運算執行個體存取 `ph-fm-svc-project-1` 內的代管服務。

1. 在左側選單中，按一下**輸入政策**。
2. 按一下**新增規則**。
3. 在**輸入規則**窗格中，執行下列操作：
   1. 在 **FROM 屬性**中，選取 API 用戶端的下列 FROM 屬性：
      1. **身分**：任何身分
      2. **來源**：存取層級
      3. **存取層級**：`gce-subnet-1`
   2. 在 **TO 屬性**中，選取 Google Cloud 服務與資源的下列 TO 屬性：
      1. **專案**：所有專案
      2. **服務**：所有服務

### 設定輸出政策

由於主專案擁有與 `ph-fm-svc-project-1` 共用的子網路，因此需要一條輸出規則，允許在服務專案中建立運算資源時，服務專案與其主專案之間發生的雙向通訊。

1. 在左側選單中，按一下**輸出政策**。
2. 按一下**新增規則**。
3. 在**輸出規則**窗格中，執行下列操作：
   1. 在 **FROM 屬性**中，選取 API 用戶端的下列 FROM 屬性：
      1. **身分**：任何身分
   2. 在 **TO 屬性**中，選取 Google Cloud 服務與資源的下列 TO 屬性：
      1. **專案**：選取的專案
      2. **新增專案**：`aiml-host-project`
      3. **服務**：選取的服務
      4. **選取的服務**：Compute Engine API
      5. **方法**：所有方法

### 建立邊界

完成上述設定步驟後，請按一下**建立邊界**以建立邊界。

## `low-trust-svc-perimeter` 的設定步驟

### 選取新邊界的設定類型

1. 在 Google Cloud 控制台導覽選單中，依序按一下**安全性**與
   **VPC Service Controls**。

   [前往安全性頁面](https://console.cloud.google.com/security)
2. 如果系統提示，請選取您的機構、資料夾或專案。

3. 在 **VPC Service Controls** 頁面上，按一下**試行模式**。

4. 按一下**新增邊界**。

5. 在**新增 VPC Service Perimeter** 分頁中，於**邊界名稱**方塊內
   為邊界輸入名稱，例如 `low-trust-svc-perimeter`。

   邊界名稱長度上限為 50 個字元，必須以字母開頭，且只能包含 ASCII 拉丁字母（`a-z`、`A-Z`）、數字
   （`0-9`）或底線（`_`）。邊界名稱區分大小寫，且在存取政策中必須是唯一的。
6. 接受邊界的預設設定。

### 選取要保護的資源

1. 按一下**要保護的資源**。
2. 如要新增要保護的專案或 VPC 網路，請執行下列操作：
   1. 按一下**新增資源**。
   2. 如要將專案新增至邊界，請在**新增資源**窗格中，按一下**新增專案**。
      1. 選取您要新增的專案。在此參考架構中，請選擇下列專案：
         - `ph-fm-svc-project-2`
         - `ph-fm-svc-project-3`
      2. 按一下**新增選取的資源**。新增的專案會顯示在**專案**區段中。

### 選取受限制的服務

在此參考架構中，受限制 API 的範圍有限，僅啟用 Gemini 所需的 API。不過，最佳做法是建議您在建立邊界時限制所有服務，以降低 Google Cloud 服務資料外洩的風險。

> [!NOTE]
> **注意：**此範例展示基本 Gemini Enterprise Agent Platform 實作的模式。如果您使用其他 Gemini Enterprise Agent Platform 或 Gemini 服務，請將這些服務新增至受限制服務清單。

如要選取要在邊界內保護的服務，請執行下列操作：

1. 按一下**受限制的服務**。
2. 在**受限制的服務**窗格中，按一下**新增服務**。
3. 在**指定要限制的服務**對話框中，選取 Compute Engine API。
4. 按一下**新增 Compute Engine API**。
5. 在**受限制的服務**窗格中，按一下**新增服務**。
6. 在**指定要限制的服務**對話框中，選取 Agent Platform API。
7. 按一下**新增 Agent Platform API**。

### 選用：選取 VPC 可存取的服務

**VPC 可存取的服務**設定會限制可從服務邊界內的網路端點存取的服務集合。在此參考架構中，我們保留**所有服務**的預設設定。

### 選用：選取存取層級

如果您在前面的章節中建立了企業 CIDR 存取層級，請執行下列操作，以允許從邊界外部存取受保護的資源：

1. 按一下**存取層級**。
2. 按一下**選擇存取層級**方塊。

   您也可以在邊界建立後
   [新增存取層級](https://docs.cloud.google.com/vpc-service-controls/docs/manage-service-perimeters.md.txt#add-access-level)。
3. 選取與該存取層級對應的核取方塊。
   （在此參考架構中，這個存取層級是 `corp-public-block`。）

### 設定輸入政策

由於主專案擁有與 `ph-fm-svc-project-2` 與 `ph-fm-svc-project-3` 共用的子網路，因此需要一條輸入規則，授予這些子網路從主專案存取服務專案邊界的權限。這可讓這些服務專案的運算執行個體存取 `ph-fm-svc-project-2` 與 `ph-fm-svc-project-3` 內的代管服務。

1. 在左側選單中，按一下**輸入政策**。
2. 按一下**新增規則**。
3. 在**輸入規則**窗格中，執行下列操作：
   1. 在 **FROM 屬性**中，選取 API 用戶端的下列 FROM 屬性：
      1. **身分**：任何身分
      2. **來源**：存取層級
      3. **存取層級**：`gce-subnet-2`、`gce-subnet-3`
   2. 在 **TO 屬性**中，選取 Google Cloud 服務與資源的下列 TO 屬性：
      1. **專案**：所有專案
      2. **服務**：所有服務

### 設定輸出政策

由於主專案擁有與 `ph-fm-svc-project-２` 與 `ph-fm-svc-project-3` 共用的子網路，因此需要一條輸出規則，允許在服務專案中建立運算資源時，服務專案與其主專案之間發生的雙向通訊。

1. 在左側選單中，按一下**輸出政策**。
2. 按一下**新增規則**。
3. 在**輸出規則**窗格中，執行下列操作：
   1. 在 **FROM 屬性**中，選取 API 用戶端的下列 FROM 屬性：
      1. **身分**：任何身分
   2. 在 **TO 屬性**中，選取 Google Cloud 服務與資源的下列 TO 屬性：
      1. **專案**：選取的專案
      2. **新增專案**：`aiml-host-project`
      3. **服務**：選取的服務
      4. **選取的服務**：Compute Engine API
      5. **方法**：所有方法

### 建立邊界

完成上述設定步驟後，請按一下**建立邊界**以建立邊界。

## 設定網路

### 使用 Private Service Connect 端點存取 Google API

用於存取 Google API 的 Private Service Connect 是使用 Private Google Access 或 Google API 公開網域名稱以外的替代方案。在這個案例中，生產者是 Google。

使用 Private Service Connect 可讓您執行下列操作：

- 建立一或多個內部 IP 位址，以便針對不同使用案例存取 Google API。
- 在存取 Google API 時，將地端流量導向特定的 IP 位址與區域。
- 建立用於解析 Google API 的自訂端點 DNS 名稱。

在參考架構中，會部署一個名為 `restricted`、IP 位址為 `192.168.10.2` 的 Private Service Connect Google API 端點，並以目標 VPC Service Controls 作為虛擬 IP（VIP），用來存取 VPC Service Controls 邊界中設定的受限制服務。Private Service Connect 端點會部署在主專案 `aiml-host-project` 中。

### 從 Compute Engine 執行個體存取 Gemini Pro

建立 Private Service Connect 端點時，Service Directory 會在
[`p.googleapis.com` 私人區域](https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-apis.md.txt#configure-p-dns)中建立 DNS 記錄。這些記錄會指向端點 IP 位址，並使用 `SERVICE-ENDPOINT.p.googleapis.com` 格式，也就是用來存取 Agent Platform API 的完整網域名稱：`LOCATION-aiplatform-restricted.p.googleapis.com`。

### 驗證網路設定

從部署在服務專案中的 Compute Engine 執行個體，依照下列程序更新 Agent Platform API 以使用自訂完整網域名稱，並執行驗證。

1. 初始化您的 Python 環境變數，如下所示：

   ```python
   PROJECT_ID="ph-fm-svc-project-1"
   LOCATION_ID="us-central1"
   API_ENDPOINT="us-central1-aiplatform-restricted.p.googleapis.com"
   MODEL_ID="gemini-2.0-flash-exp"
   GENERATE_CONTENT_API="streamGenerateContent"
   ```
2. 使用文字編輯器建立一個 `request.json` 檔案，其中包含下列 JSON：

   ```json
   {
     "contents": [
       {
         "role": "user",
         "parts": [
           {
             "text": "what weight more 1kg feathers vs 1kg stones"
           }
         ]
       }
     ],
     "generationConfig": {
       "temperature": 1,
       "maxOutputTokens": 8192,
       "topP": 0.95,
       "seed": 0
     },
     "safetySettings": [
       {
         "category": "HARM_CATEGORY_HATE_SPEECH",
         "threshold": "OFF"
       },
       {
         "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
         "threshold": "OFF"
       },
       {
         "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
         "threshold": "OFF"
       },
       {
         "category": "HARM_CATEGORY_HARASSMENT",
         "threshold": "OFF"
       }
     ]
   }
   ```
3. 向 Gemini Enterprise Agent Platform Gemini API 提出下列 cURL 請求：

   ```bash
   curl \
   -X POST \
   -H "Content-Type: application/json" \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   "https://${API_ENDPOINT}/v1/projects/${PROJECT_ID}/locations/${LOCATION_ID}/publishers/google/models/${MODEL_ID}:${GENERATE_CONTENT_API}" -d '@request.json'
   ```

### 在試行模式下驗證您的邊界

在此參考架構中，服務邊界是在試行模式下設定的，讓您可以在不強制執行的情況下測試存取政策的影響。這表示您可以看到政策在啟用後對環境造成的影響，但不會有中斷合法流量的風險。

如要瞭解如何在試行模式下驗證邊界，請觀看
[VPC Service Controls 試行模式記錄](https://www.google.com/url?sa=D&q=https://www.youtube.com/watch?v%3D_l-ei3ZlgWc)
YouTube 影片。

在試行模式下驗證邊界後，
[將其切換至強制執行模式](https://docs.cloud.google.com/vpc-service-controls/docs/manage-dry-run-configurations.md.txt#enforce-configuration)。
