---
title: "客戶自行管理的加密金鑰 (CMEK)"
original_title: "Customer-managed encryption keys (CMEK)"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/cmek"
lastmod: "2026-11-20T00:25:16+00:00"
---

# 客戶自行管理的加密金鑰 (CMEK)

根據預設，Gemini Enterprise Agent Platform Workbench 會加密靜態客戶內容。Agent Platform Workbench 會為您處理加密，無須您採取任何額外動作。這個選項稱為「Google 預設加密」。

如果您想自行控管加密金鑰，可以在 [Cloud KMS](https://docs.cloud.google.com/kms/docs.md.txt) 中使用客戶自行管理的加密金鑰 (CMEK)，搭配包括 Agent Platform Workbench 在內的 CMEK 整合服務。使用 Cloud KMS 金鑰可讓您控管其保護層級、位置、輪替排程、使用方式與存取權限，以及密碼編譯邊界。

使用 Cloud KMS 還能讓您[追蹤金鑰使用情形](https://docs.cloud.google.com/kms/docs/view-key-usage.md.txt)、查看稽核記錄，以及控管金鑰生命週期。


您無須由 Google 擁有及管理用來保護資料的對稱式[金鑰加密金鑰 (KEK)](https://docs.cloud.google.com/kms/docs/envelope-encryption.md.txt#key_encryption_keys)，而是改由您在 Cloud KMS 中控管這些金鑰。

使用 CMEK 設定資源後，存取 Agent Platform Workbench 資源的體驗與使用 Google 預設加密時類似。如需瞭解加密選項的相關資訊，請參閱[客戶自行管理的加密金鑰 (CMEK)](https://docs.cloud.google.com/kms/docs/cmek.md.txt)。

本頁說明使用 CMEK 搭配 Gemini Enterprise Agent Platform Workbench 的一些特定優點與限制，並示範如何設定新的 Agent Platform Workbench 執行個體以使用 CMEK。

如需瞭解如何將 CMEK 用於 Gemini Enterprise Agent Platform，請參閱 [Agent Platform CMEK 頁面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt)。

## CMEK 的優點

一般而言，如果您需要完全掌控用來加密資料的金鑰，CMEK 最為實用。使用 CMEK 時，您可以在 Cloud Key Management Service 中管理金鑰。例如，您可以輪替或停用金鑰，也可以透過 Cloud KMS API 設定輪替排程。

執行 Agent Platform Workbench 執行個體時，您的執行個體會在由 Gemini Enterprise Agent Platform Workbench 管理的虛擬機器 (VM) 上執行。當您為 Agent Platform Workbench 執行個體啟用 CMEK 時，Agent Platform Workbench 會使用您指定的金鑰，而非 Google 管理的金鑰，來加密 VM 開機磁碟上的資料。

CMEK 金鑰*不會*加密中繼資料，例如與 Agent Platform Workbench 執行個體相關聯的執行個體名稱和區域。與 Agent Platform Workbench 執行個體相關聯的中繼資料一律使用 Google 預設加密機制加密。

## CMEK 的限制

為降低延遲並避免資源相依於分布在多個故障網域的服務，Google 建議您使用位於相同位置的金鑰來保護區域性 Agent Platform Workbench 執行個體。

- 您可以使用相同位置或全域位置的金鑰，加密區域性 Agent Platform Workbench 執行個體。例如，您可以使用 `us-west1` 或 `global` 的金鑰，加密 `us-west1-a` 區域中磁碟的資料。
- 您可以使用任何位置的金鑰，加密全域執行個體。
- 為 Agent Platform Workbench 設定 CMEK *不會*自動為您使用的其他 Google Cloud 產品設定 CMEK。若要使用 CMEK 加密其他 Google Cloud 產品中的資料，您必須完成額外設定。

## 為 Agent Platform Workbench 執行個體設定 CMEK

以下各節說明如何建立 Cloud KMS 金鑰環和金鑰、授予服務帳戶金鑰的加密和解密權限，以及建立使用 CMEK 的 Agent Platform Workbench 執行個體。

### 事前準備

建議您使用支援[*職責分離*](https://docs.cloud.google.com/kms/docs/separation-of-duties)的設定。若要為 Agent Platform Workbench 設定 CMEK，您可以使用兩個不同的 Google Cloud 專案：

- Cloud KMS 專案：用來管理加密金鑰的專案
- Agent Platform Workbench 專案：用來存取 Agent Platform Workbench 執行個體，以及與您使用案例所需的任何其他 Google Cloud 產品互動的專案

或者，您也可以使用單一 Google Cloud 專案。若要這麼做，請對以下所有工作使用同一個專案。

#### 設定 Cloud KMS 專案

<br />

#### 設定 Agent Platform Workbench 專案

<br />

#### 設定 Google Cloud CLI

本頁的部分步驟需要使用 gcloud CLI，其他步驟則可選擇使用。


請[安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

安裝完成後，請執行下列指令來[初始化](https://docs.cloud.google.com/sdk/docs/initializing) Google Cloud CLI：

```bash
gcloud init
```


如果您使用外部身分識別提供者 (IdP)，必須先[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

> [!NOTE]
> **注意：** 您可以在 Google Cloud 主控台中使用 gcloud CLI，無須安裝 Google Cloud CLI。若要在 Google Cloud 主控台中使用 gcloud CLI，請[使用 Cloud Shell](https://console.cloud.google.com/?cloudshell=true)。

<br />

### 建立金鑰環和金鑰

建立金鑰環和金鑰時，請注意下列規定：

- 選擇金鑰環位置時，請使用 `global` 或 Agent Platform Workbench 執行個體所在的位置。

- 請務必在 Cloud KMS 專案中建立金鑰環和金鑰。

若要建立金鑰環和金鑰，請參閱[建立對稱式加密金鑰](https://docs.cloud.google.com/kms/docs/creating-keys)。

### 授予 Agent Platform Workbench 權限

若要在 Agent Platform Workbench 執行個體中使用 CMEK，您必須授予 Agent Platform Workbench 執行個體使用金鑰加密及解密資料的權限。您要將這項權限授予專案的[服務代理](https://docs.cloud.google.com/iam/docs/service-agents.md.txt)和 Compute Engine 服務帳戶。

若要找出 Agent Platform Workbench 專案的特定帳戶，請使用 Google Cloud 主控台。

1. 在 Google Cloud 主控台中，前往 **IAM** 頁面

   [前往 IAM](https://console.cloud.google.com/iam-admin/iam)
2. 選取**包含 Google 提供的角色授予項目**。

3. 找出符合下列電子郵件地址格式的成員。請記下這些電子郵件地址，並在後續步驟中使用。

   - 專案服務代理的電子郵件地址格式如下：

     ```
     service-NOTEBOOKS_PROJECT_NUMBER@gcp-sa-notebooks.iam.gserviceaccount.com
     ```
   - Compute Engine 服務帳戶的電子郵件地址格式如下：

     ```
     service-NOTEBOOKS_PROJECT_NUMBER@compute-system.iam.gserviceaccount.com
     ```

   請將 `NOTEBOOKS_PROJECT_NUMBER` 替換為 Agent Platform Workbench 專案的[專案編號](https://docs.cloud.google.com/resource-manager/docs/cloud-platform-resource-hierarchy#projects)。

   若要授予這些帳戶使用金鑰加密及解密資料的權限，您可以使用 Google Cloud 主控台或 gcloud CLI。

   ### 主控台

   1. 在 Google Cloud 主控台中，前往**金鑰管理**頁面。

      [前往金鑰管理](https://console.cloud.google.com/security/kms?project=_)
   2. 選取您的 Cloud KMS 專案。

   3. 按一下您在[建立金鑰環和金鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/cmek.md.txt#creating-key-ring-and-key)中建立的金鑰環名稱。**金鑰環詳細資料**頁面隨即開啟。

   4. 勾選您在[建立金鑰環和金鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/cmek.md.txt#creating-key-ring-and-key)中建立的金鑰核取方塊。如果尚未開啟標示為金鑰名稱的資訊面板，請按一下**顯示資訊面板**。

   5. 在資訊面板中，按一下**新增成員**。
      **將成員新增至「<var translate="no">KEY_NAME</var>」**對話方塊隨即開啟。在這個對話方塊中，執行下列操作：

      1. 在**新成員**欄位中，輸入專案服務代理的電子郵件地址：

         ```console
         service-NOTEBOOKS_PROJECT_NUMBER@gcp-sa-notebooks.iam.gserviceaccount.com
         ```
      2. 在**選取角色**清單中，按一下 **Cloud KMS**，然後選取**Cloud KMS CryptoKey Encrypter/Decrypter** 角色。

      3. 按一下**儲存**。

   6. 對 Compute Engine 服務代理重複上述步驟：

      ```console
      service-NOTEBOOKS_PROJECT_NUMBER@compute-system.iam.gserviceaccount.com
      ```

   ### gcloud

   1. 若要授予專案服務代理使用金鑰加密及解密資料的權限，請執行下列指令：

      ```bash
      gcloud kms keys add-iam-policy-binding KEY_NAME \
        --keyring=KEY_RING_NAME \
        --location=REGION \
        --project=KMS_PROJECT_ID \
        --member=serviceAccount:service-NOTEBOOKS_PROJECT_NUMBER@gcp-sa-notebooks.iam.gserviceaccount.com \
        --role=roles/cloudkms.cryptoKeyEncrypterDecrypter
      ```

      請替換下列項目：
      - `KEY_NAME`：您在[建立金鑰環和金鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/cmek.md.txt#creating-key-ring-and-key)中建立的金鑰名稱
      - `KEY_RING_NAME`：您在[建立金鑰環和金鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/cmek.md.txt#creating-key-ring-and-key)中建立的金鑰環
      - `REGION`：您建立金鑰環的區域
      - `KMS_PROJECT_ID`：您的 Cloud KMS 專案 ID
      - `NOTEBOOKS_PROJECT_NUMBER`：您的 Agent Platform Workbench 專案的專案編號，是您在前一節中記下的服務帳戶電子郵件地址的一部分。
   2. 若要授予 Compute Engine 服務帳戶使用金鑰加密及解密資料的權限，請執行下列指令：

      ```bash
      gcloud kms keys add-iam-policy-binding KEY_NAME \
        --keyring=KEY_RING_NAME \
        --location=REGION \
        --project=KMS_PROJECT_ID \
        --member=serviceAccount:service-NOTEBOOKS_PROJECT_NUMBER@compute-system.iam.gserviceaccount.com \
        --role=roles/cloudkms.cryptoKeyEncrypterDecrypter
      ```

### 使用 CMEK 建立 Agent Platform Workbench 執行個體

授予 Agent Platform Workbench 執行個體使用金鑰加密及解密資料的權限後，您就可以建立使用此金鑰加密資料的 Agent Platform Workbench 執行個體。

以下範例說明如何使用 Google Cloud 主控台，透過金鑰加密及解密資料。

若要建立使用客戶自行管理的加密金鑰的 Agent Platform Workbench 執行個體，您可以使用 Google Cloud 主控台或 gcloud CLI：

### 主控台

1. 在 Google Cloud 主控台中，前往**執行個體**頁面。

   [前往執行個體](https://console.cloud.google.com/agent-platform/workbench/instances?project)
2. 按一下**建立新執行個體**。

3. 在**新增執行個體**對話方塊中，按一下**進階選項**。

4. 在**建立執行個體**對話方塊的**詳細資料**部分，為新執行個體提供下列資訊：

   - **名稱**：新執行個體的名稱
   - **區域**：金鑰和金鑰環所在的區域
   - **可用區**：您所選區域內的一個可用區
5. 在**磁碟**部分，於**加密**中選取**客戶自行管理的加密金鑰 (CMEK)**。

6. 按一下**選取客戶自行管理的金鑰**。

   - 如果您想使用的客戶自行管理的金鑰在清單中，請選取它。
   - 如果您想使用的客戶自行管理的金鑰不在清單中，請輸入客戶自行管理的金鑰的資源 ID。客戶自行管理的金鑰的資源 ID 格式如下：

     ```console
     projects/NOTEBOOKS_PROJECT_NUMBER/locations/REGION/keyRings/KEY_RING_NAME/cryptoKeys/KEY_NAME
     ```

     請替換下列項目：
     - `NOTEBOOKS_PROJECT_NUMBER`：您的 Agent Platform Workbench 專案 ID
     - `REGION`：您建立金鑰環的區域，也是您計畫建立 Agent Platform Workbench 執行個體的區域
     - `KEY_RING_NAME`：您在[建立金鑰環和金鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/cmek.md.txt#creating-key-ring-and-key)中建立的金鑰環
     - `KEY_NAME`：您在[建立金鑰環和金鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/cmek.md.txt#creating-key-ring-and-key)中建立的金鑰名稱
7. 完成執行個體建立對話方塊的其餘部分，然後按一下**建立**。

### gcloud

若要使用 gcloud CLI 建立使用客戶自行管理的加密金鑰的 Agent Platform Workbench 執行個體，請執行下列指令。此範例假設您想建立 `n1-standard-1` 機器類型、100 GB 標準持續性開機磁碟的 Agent Platform Workbench 執行個體。

```bash
gcloud notebooks instances create notebook-vm-cmek \
    --location=REGION \
    --vm-image-family=IMAGE_FAMILY \
    --vm-image-project=cloud-notebooks-managed \
    --machine-type="n1-standard-1" \
    --boot-disk-type="PD_STANDARD" \
    --boot-disk-size=100 \
    --kms-key=KEY_NAME \
    --kms-project=KMS_PROJECT_ID \
    --kms-location=REGION \
    --kms-keyring=KEY_RING_NAME \
    --disk-encryption=CMEK \
    --metadata='proxy-mode=project_editors'
```

請替換下列項目：

- `REGION`：您建立金鑰環的區域，也是您計畫建立 Agent Platform Workbench 執行個體的區域
- `IMAGE_FAMILY`：您想用來建立 Agent Platform Workbench 執行個體的映像檔系列
- `KEY_NAME`：您在[建立金鑰環和金鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/cmek.md.txt#creating-key-ring-and-key)中建立的金鑰名稱
- `KMS_PROJECT_ID`：您的 Cloud KMS 專案 ID
- `KEY_RING_NAME`：您在[建立金鑰環和金鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/cmek.md.txt#creating-key-ring-and-key)中建立的金鑰環

## 後續步驟

- 進一步瞭解 [Google Cloud 上的 CMEK](https://docs.cloud.google.com/kms/docs/cmek.md.txt)。
- 瞭解[如何將 CMEK 用於其他 Google Cloud 產品](https://docs.cloud.google.com/kms/docs/using-other-products)。
