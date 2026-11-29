---
title: "VPC PSC-I 跨雲存取"
original_title: "VPC PSC-I Multicloud Access"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-multicloud-access"
lastmod: "2026-11-20T00:25:24+00:00"
---

## 參考架構

在下列參考架構中，Shared VPC 會與服務專案中的 Gemini 模型一併部署，
`ph-fm-svc-project`（基礎模型服務專案），其服務政策屬性允許從 AWS 私下存取 Agent Platform API：

- 單一 VPC Service Controls 邊界
- 專案定義的使用者身分

![使用 VPC Service Controls 建立服務邊界的架構圖。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/images/vertex-vpcsc-cuj2.png)

## 選用：建立存取層級

如果您的終端使用者需要透過 Google Cloud 控制台存取 Gemini Enterprise Agent Platform，
請依照本節的說明建立 VPC Service Controls 存取層級。不過，如果對 API 的程式化存取來自私人來源
（例如透過 Private Google Access 的地端環境或 Cloud Workstations），
則不需要存取層級。

在此參考架構中，我們使用企業 CIDR 範圍 `corp-public-block`，
允許企業員工流量存取 Google Cloud 控制台。

Access Context Manager 可讓 Google Cloud 機構管理員為 Google Cloud 中的
專案與資源定義精細的屬性式存取控制。

存取層級說明了請求獲得核准所需符合的條件。範例包括：

- 裝置類型與作業系統（需要 [Chrome Enterprise Premium](https://docs.cloud.google.com/chrome-enterprise-premium/docs/overview.md.txt) 授權）
- IP 位址
- 使用者身分

如果這是貴機構第一次使用 Access Context Manager，
管理員必須定義[存取政策](https://docs.cloud.google.com/access-context-manager/docs/overview.md.txt#access-policies)，
也就是存取層級
[存取層級](https://docs.cloud.google.com/access-context-manager/docs/overview.md.txt#access-levels)
與服務邊界的容器。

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
[建立服務邊界](https://docs.cloud.google.com/vpc-service-controls/docs/create-service-perimeters.md.txt#create-perimeter)時，
您可以透過指定受保護的專案，允許從邊界外部存取受保護的服務。
將 VPC Service Controls 與 Shared VPC 搭配使用時，您會建立一個包含主機專案與服務專案的大型邊界。（如果您在邊界中只選取服務專案，屬於服務專案的網路端點
會看似位於邊界之外，
因為子網路只與主機專案相關聯。）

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
2. 在 **VPC Service Controls** 頁面上，按一下**試行模式**。

3. 按一下**新增邊界**。

4. 在**新增 VPC Service Perimeter** 分頁中，於**邊界名稱**方塊內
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
         專案的核取方塊。在此參考架構中，我們會選取
         下列專案：

         - `infra-host-project`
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
> **注意：**此範例展示基本 Agent Platform 實作的模式。如果您使用其他 Agent Platform 或 Gemini 服務，請將這些服務新增至受限制服務清單。

如要選取要在邊界內保護的服務，請執行下列操作：

1. 按一下**受限制的服務**。

2. 在**受限制的服務**窗格中，按一下**新增服務**。

3. 在**指定要限制的服務**對話框中，選取
   **Agent Platform API**。

4. 按一下**新增 Agent Platform API**。

### 選用：選取 VPC 可存取的服務

**VPC 可存取的服務**設定會限制可從服務邊界內的網路端點存取的
服務集合。在此參考架構中，我們保留
**所有服務**的預設設定。

### 選用：選取存取層級

如果您在前面的章節中建立了企業 CIDR 存取層級，請執行下列操作，以允許
從邊界外部存取受保護的資源：

1. 按一下**存取層級**。

2. 按一下**選擇存取層級**方塊。

   您也可以在邊界建立後
   [新增存取層級](https://docs.cloud.google.com/vpc-service-controls/docs/manage-service-perimeters.md.txt#add-access-level)。
3. 選取與該存取層級對應的核取方塊。（在此參考架構中，
   這個存取層級是 `corp-public-block`。）

### 輸入與輸出政策

在此參考架構中，您不需要在
**輸入政策**或**輸出政策**窗格中指定任何設定。

### 建立邊界

完成上述設定步驟後，請按一下**建立邊界**以建立
邊界。

## 設定 AWS 與 Google API 之間的網路連線

### 設定適用於 Google API 的 Private Service Connect

用於存取 Google API 的 Private Service Connect 是
使用 Private Google Access 或 Google API 公開網域名稱以外的替代方案。
在這個案例中，生產者是 Google。

使用 Private Service Connect 可讓您執行下列操作：

- 建立一或多個內部 IP 位址，以便針對不同使用案例存取 Google API。
- 在存取 Google API 時，將地端流量導向特定的 IP 位址與區域。
- 建立用於解析 Google API 的自訂端點 DNS 名稱。

在參考架構中，會部署一個名為 `restricted`、IP 位址為 `10.10.10.3` 的 Private Service Connect Google API
端點，並以目標 VPC-SC 作為虛擬 IP（VIP），用來存取 VPC-SC 邊界中設定的受限制服務。
不支援以 VIP 指定非受限制服務。如需更多資訊，請參閱
[關於存取 Agent Platform API | Google Cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/googleapi-access-methods.md.txt#psc)。

### 設定 AWS VPC 網路

Amazon Web Services（AWS）與 Google Cloud 之間的網路連線
是使用高可用性虛擬私人網路
（HA VPN）通道建立的。這條安全連線可促進
兩個雲端環境之間的私人通訊。不過，為了讓 AWS 與 Google Cloud 中的資源之間
能順暢地路由與通訊，系統會使用邊界閘道協定
（BGP）。

在 Google Cloud 環境中，需要自訂路由廣告。
這則自訂路由專門向 AWS 網路廣告 Private Service Connect
Google API IP 位址。透過廣告此 IP 位址，AWS
可以直接建立通往 Google API 的路由，繞過公開網際網路
並提升效能。

在參考架構中，SageMaker 執行個體會與已建立 AWS VPC 的關聯一併部署
其中 VPN 已與 Google Cloud 建立。
邊界閘道協定（BGP）用於在 AWS 與 Google Cloud 網路之間的
HA VPN 上廣告路由。因此，
Google Cloud 與 AWS 可以透過 VPN 雙向路由流量。如需
有關設定 HA VPN 連線的更多資訊，請參閱
[在 Google Cloud 與
AWS 之間建立 HA VPN 連線](https://docs.cloud.google.com/network-connectivity/docs/vpn/tutorials/create-ha-vpn-connections-google-cloud-aws)。

### 設定 Route 53 更新

在 AWS Route 53 中建立名為 `p.googleapis.com` 的私人代管區域，並新增
完整網域名稱
`REGION-aiplatform-restricted.p.googleapis.com`，其
IP 位址為 `10.10.10.3`（Private Service Connect Google APIs IP）
作為 DNS A 記錄。
當 Jupyter Notebook SDK 執行 DNS 查詢以存取 Agent Platform
API 來連接 Gemini 時，Route 53 會傳回
Private Service Connect Google APIs IP 位址。Jupyter Notebook
會使用從 Route 53 取得的 IP 位址，透過
HA VPN 建立與 Google Cloud 中 Private Service Connect Google APIs 端點的連線。

### 設定 SageMaker 更新

此參考架構使用
[Amazon SageMaker Notebook 執行個體](https://docs.aws.amazon.com/sagemaker/latest/dg/nbi.html)
來存取 Agent Platform API。不過，您也可以使用其他
支援 VPC 的運算服務達成相同設定，例如
[Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts.html)
或 [AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html)。

如要驗證您的請求，您可以使用 Google Cloud 服務
帳戶金鑰，或使用
[Workload Identity Federation](https://docs.cloud.google.com/iam/docs/workload-identity-federation.md.txt)。
如需有關設定 Workload Identity Federation 的資訊，請參閱
[地端環境或其他雲端供應商](https://cloud.google.com/docs/authentication/provide-credentials-adc#on-prem)。

Jupyter Notebook 執行個體會呼叫 Google Cloud 中代管的 Gemini 模型
API，方法是執行 DNS 解析至自訂 Private Service Connect Google APIs
完整網域名稱
`REGION-aiplatform-restricted.p.googleapis.com`，覆寫
預設完整網域名稱
（`REGION-aiplatform.googleapis.com`）。

您可以透過 Rest、gRPC 或 SDK 呼叫 Agent Platform API。
如要使用 Private Service Connect 客戶完整網域
名稱，請在 Jupyter Notebook 中更新 <var translate="no">API_ENDPOINT</var>，如下所示：

### 使用 Agent Platform Python SDK 的操作說明

1. 安裝 SDK：

   ```bash
   pip install --upgrade google-genai
   ```
2. 匯入相依性：

   ```python
   from google.cloud import genai
   from google.genai.types import (
      GenerateContentConfig,
      HarmBlockThreshold,
      HarmCategory,
      Part,
      SafetySetting
   )
   ```
3. 初始化下列環境變數：

   ```bash
   PROJECT_ID="ph-fm-svc-projects" # Google Cloud Project ID
   LOCATION_ID="us-central1" # Enter Agent Platform Gemini region such as us-central1
   API_ENDPOINT="https://us-central1-aiplatform-restricted.p.googleapis.com" # PSC Endpoint
   MODEL_ID="gemini-2.0-flash-001" # Gemini Model ID
   ```
4. 初始化 Agent Platform Python SDK：

   ```python
   from google import genai
   client= genai.Client(vertexai=True, project=PROJECT_ID, location=LOCATION_ID, http_options={'base_url': API_ENDPOINT})
   ```
5. 向 Gemini Enterprise Agent Platform Gemini API 提出下列請求：

   ```python
   prompt = "which weighs more, 1kg feathers or 1kg stones"

   safety_settings = [
       SafetySetting(
           category=HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT,
           threshold=HarmBlockThreshold.BLOCK_LOW_AND_ABOVE,
       ),
       SafetySetting(
           category=HarmCategory.HARM_CATEGORY_HARASSMENT,
           threshold=HarmBlockThreshold.BLOCK_LOW_AND_ABOVE,
       ),
       SafetySetting(
           category=HarmCategory.HARM_CATEGORY_HATE_SPEECH,
           threshold=HarmBlockThreshold.BLOCK_LOW_AND_ABOVE,
       ),
       SafetySetting(
           category=HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT,
           threshold=HarmBlockThreshold.BLOCK_LOW_AND_ABOVE,
       ),
   ]

   response = client.models.generate_content(
       model=MODEL_ID,
       contents=prompt,
       config=GenerateContentConfig(
           safety_settings=safety_settings,
       ),
   )

   # Response will be `None` if it is blocked.
   print(response.text)
   ```

   此時，您可以從
   [Jupyter notebook](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/create-notebook.md.txt)
   執行 API 呼叫至 Gemini，以存取 Google Cloud 中代管的 Gemini。
   如果呼叫成功，輸出內容會如下所示：

   ```python
   They weigh the same. Both weigh 1 kilogram.
   ```

### 使用 Gemini Enterprise Agent Platform REST API 的操作說明

在本節中，您會設定一些在本流程中會使用的重要變數。這些變數會儲存您的專案資訊、資源位置資訊、您要使用的特定 Gemini 模型，以及 PSC 端點。請在 JupyterLab 筆記本內開啟終端機視窗，執行
下列指令：

1. 在
   [Jupyter notebook](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/create-notebook.md.txt) 內開啟終端機視窗。

2. 初始化下列環境變數：

   ```bash
   export PROJECT_ID="ph-fm-svc-projects"
   export LOCATION_ID="us-central1"
   export API_ENDPOINT="us-central1-aiplatform-restricted.p.googleapis.com" export MODEL_ID="gemini-1.5-flash-002"
   ```
3. 使用 `vim` 或 `nano` 等文字編輯器建立
   名為 `request.json` 的新檔案，其中包含下列格式化的請求，
   供 Gemini Enterprise Agent Platform Gemini API 使用：

   ```json
   {
       "contents": [
           {
               "role": "user",
               "parts": [
                   {
                       "text": "which weighs more, 1kg feathers or 1kg stones"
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
4. 向 Gemini Enterprise Agent Platform Gemini API 提出下列 curl 請求：

   ```bash
   curl -v \
   -X POST \
   -H "Content-Type: application/json" \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   "https://$API_ENDPOINT/v1/projects/$PROJECT_ID/locations/$LOCATION_ID/publishers/google/models/$MODEL_ID:streamGenerateContent" -d '@request.json'
   ```

## 在試行模式下驗證您的邊界

在此參考架構中，服務邊界是在試行模式下設定的，讓您可以在不強制執行的情況下測試存取政策的影響。這表示您可以看到政策在啟用後對環境造成的影響，但不會有中斷合法流量的風險。

在試行模式下驗證邊界後，[將其切換至強制執行模式](https://docs.cloud.google.com/vpc-service-controls/docs/manage-dry-run-configurations.md.txt#enforce-configuration)。

## 後續步驟

- 瞭解如何[使用 `p.googleapis.com` DNS 名稱](https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-apis.md.txt#configure-p-dns)。
- 如要瞭解如何在試行模式下驗證邊界，請觀看 [VPC Service Controls 試行模式記錄影片](https://www.youtube.com/watch?v=_l-ei3ZlgWc)。
- 瞭解如何使用 [Gemini Enterprise Agent Platform REST API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest.md.txt)。
- 深入瞭解如何使用 [Agent Platform Python SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk.md.txt)。
