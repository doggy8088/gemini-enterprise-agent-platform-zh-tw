---
title: "設定專案"
original_title: "Configure project"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project"
lastmod: "2026-11-20T00:24:58+00:00"
---

在使用 Agent Platform Pipelines 協調您的機器學習
(ML) 管線之前，您必須先設定 Google Cloud 專案。部分資源，例如
Vertex ML Metadata 使用的中繼資料存放區，會在您
首次執行管線時，於 Google Cloud 專案中建立。

請使用下列指示，為
Agent Platform Pipelines 設定專案。

1. [建立 Google Cloud 專案，並將其設定為可搭配
   Agent Platform Pipelines 使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project#project)。

2. 如果您未指定服務帳戶，Agent Platform Pipelines
   會使用 Compute Engine 預設服務帳戶來執行管線。
   如要進一步瞭解 Compute Engine 預設服務帳戶，請參閱[使用 Compute Engine 預設服務帳戶](https://docs.cloud.google.com/compute/docs/access/create-enable-service-accounts-for-instances.md.txt#using_the_default_service_account)。

   建議您[建立服務帳戶來執行管線，
   然後授予此帳戶存取執行管線所需 Google Cloud 資源的精細權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project#service-account)。
3. Agent Platform Pipelines 會使用 Cloud Storage 儲存
   管線執行的構件。[建立 Cloud Storage 值區，
   並授予服務帳戶存取此值區的權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project#storage)。

4. Agent Platform Pipelines 會使用 Vertex ML Metadata 儲存
   管線執行所建立的中繼資料。首次執行管線時，如果專案的中繼資料存放區不存在，
   Gemini Enterprise Agent Platform 會為您的專案建立中繼資料存放區。

   如果您希望使用客戶管理的加密金鑰
   (CMEK) 加密資料，可以在執行管線之前，手動[使用
   CMEK 金鑰建立中繼資料存放區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project#create-metadata-store)。否則，
   如果專案中沒有現有的預設中繼資料存放區，
   Gemini Enterprise Agent Platform 會在您首次執行管線時，使用當時所用的
   CMEK 金鑰，為專案建立中繼資料存放區。中繼資料存放區建立後，會使用與管線執行中所用
   CMEK 金鑰不同的 CMEK 金鑰。

## 設定 Google Cloud 專案

請使用下列指示，建立 Google Cloud 專案並將其設定
為可搭配 Agent Platform Pipelines 使用。

## 設定具有精細權限的服務帳戶

執行管線時，您可以指定服務帳戶。管線執行
會以此服務帳戶的權限執行。

如果您未指定服務帳戶，管線執行會使用
Compute Engine [預設服務帳戶](https://docs.cloud.google.com/compute/docs/access/service-accounts.md.txt#default_service_account)。如要進一步瞭解 Compute Engine 預設服務帳戶，請參閱[使用 Compute Engine 預設服務帳戶](https://docs.cloud.google.com/compute/docs/access/create-enable-service-accounts-for-instances.md.txt#using_the_default_service_account)。

- 請使用下列指示，建立服務帳戶並授予其
  存取 Google Cloud 資源的精細權限。

  1. 執行下列指令，建立服務帳戶。

     ```
     gcloud iam service-accounts create SERVICE_ACCOUNT_ID \
         --description="DESCRIPTION" \
         --display-name="DISPLAY_NAME" \
         --project=PROJECT_ID
     ```

     請替換下列值：
     - <var translate="no">SERVICE_ACCOUNT_ID</var>：服務帳戶的 ID。
     - <var translate="no">DESCRIPTION</var>：（選用。）服務帳戶的說明。
     - <var translate="no">DISPLAY_NAME</var>：此服務帳戶的顯示名稱。
     - <var translate="no">PROJECT_ID</var>：要在其中建立服務帳戶的專案。

     進一步瞭解[建立服務帳戶](https://docs.cloud.google.com/iam/docs/creating-managing-service-accounts)。
  2. 授予服務帳戶存取 Gemini Enterprise Agent Platform 的權限。
     請注意，存取權變更可能需要一些時間才會生效。
     如要進一步瞭解，請參閱[存取權變更傳播](https://docs.cloud.google.com/iam/docs/access-change-propagation.md.txt)。

     ```
     gcloud projects add-iam-policy-binding PROJECT_ID \
         --member="serviceAccount:SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com" \
         --role="roles/aiplatform.user"
     ```

     請替換下列值：
     - <var translate="no">PROJECT_ID</var>：建立服務帳戶所在的專案。
     - <var translate="no">SERVICE_ACCOUNT_ID</var>：服務帳戶的 ID。

     > [!NOTE]
     > **注意：**使用 Agent Platform Pipelines 執行管線所需的最低權限組合為 **aiplatform.metadataStores.get**、**storage.buckets.get**、**storage.objects.create** 和 **storage.objects.get**。首次在新專案中執行管線時，您還必須加入 **aiplatform.metadataStores.create** 權限。如要以最低權限執行管線，請使用 Identity and Access Management [建立自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)，納入這些權限，並授予服務帳戶存取該角色的權限，而非 **roles/aiplatform.user**。

  3. 您可以使用 Artifact Registry 代管容器映像檔和 Kubeflow Pipelines
     範本。

     如要進一步瞭解 Artifact Registry，請參閱 [Artifact Registry 文件](https://docs.cloud.google.com/artifact-registry/docs/overview.md.txt)。
  4. 授予服務帳戶存取您在管線中使用的任何 Google Cloud 資源的權限。

     ```
     gcloud projects add-iam-policy-binding PROJECT_ID \
         --member="serviceAccount:SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com" \
         --role="ROLE_NAME"
     ```

     請替換下列值：
     - <var translate="no">PROJECT_ID</var>：建立服務帳戶所在的專案。
     - <var translate="no">SERVICE_ACCOUNT_ID</var>：服務帳戶的 ID。
     - <var translate="no">ROLE_NAME</var>：要授予此服務帳戶的 Identity and Access Management 角色。
  5. 如要使用 Agent Platform Pipelines 以此
     服務帳戶執行管線，請執行下列指令，授予您的使用者帳戶
     此服務帳戶的 **roles/iam.serviceAccountUser** 角色。

     ```
     gcloud iam service-accounts add-iam-policy-binding \
         SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com \
         --member="user:USER_EMAIL" \
         --role="roles/iam.serviceAccountUser"
     ```

     請替換下列值：
     - <var translate="no">SERVICE_ACCOUNT_ID</var>：服務帳戶的 ID。
     - <var translate="no">PROJECT_ID</var>：建立服務帳戶所在的專案。
     - <var translate="no">USER_EMAIL</var>：以此服務帳戶執行管線的使用者電子郵件地址。
- 如果您偏好使用 Compute Engine 預設服務帳戶
  來執行管線，請啟用 Compute Engine API，並授予
  預設服務帳戶存取 Gemini Enterprise Agent Platform 的權限。
  請注意，存取權變更可能需要一些時間才會生效。
  如要進一步瞭解，請參閱[存取權變更傳播](https://docs.cloud.google.com/iam/docs/access-change-propagation.md.txt)。

  ```
  gcloud projects add-iam-policy-binding PROJECT_ID \
      --member="serviceAccount:PROJECT_NUMBER-compute@developer.gserviceaccount.com" \
      --role="roles/aiplatform.user"
  ```

  請替換下列值：
  - <var translate="no">PROJECT_ID</var>：建立預設服務帳戶所在的專案。
  - <var translate="no">PROJECT_NUMBER</var>：建立預設服務帳戶所在的專案編號。


  <br />

  **啟用 API 所需的角色**


  如要啟用 API，您需要 `serviceusage.services.enable` 權限。如果您
  建立了專案，則很可能已透過擁有者角色 (`roles/owner`) 取得此權限。否則，您可以透過
  Service Usage Admin 角色 (`roles/serviceusage.serviceUsageAdmin`) 取得此權限。
  [瞭解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

  [啟用 API](https://console.cloud.google.com/apis/enableflow?apiid=compute.googleapis.com)

  <br />

## 為管線構件設定 Cloud Storage 值區

Agent Platform Pipelines 會使用 Cloud Storage 儲存管線執行的構件。
請使用下列指示，建立 Cloud Storage 值區，並授予服務帳戶（或 Compute Engine 預設服務帳戶）讀取及
寫入該值區中物件的權限。

1. 執行下列指令，在您要執行管線的區域中建立 Cloud Storage 值區。

   ```
   gcloud storage buckets create gs://BUCKET_NAME --location=BUCKET_LOCATION --project=PROJECT_ID
   ```

   請替換下列值：
   - <var translate="no">PROJECT_ID</var>：指定與值區建立關聯的專案。
   - <var translate="no">BUCKET_LOCATION</var>：指定值區的[位置](https://docs.cloud.google.com/storage/docs/locations.md.txt)，例如 `US-CENTRAL1`。
   - <var translate="no">BUCKET_NAME</var>：您要為值區取的名稱，須符合[命名規定](https://docs.cloud.google.com/storage/docs/buckets.md.txt#naming)。例如 `my-bucket`。

   進一步瞭解[建立 Cloud Storage
   值區](https://docs.cloud.google.com/storage/docs/creating-buckets)。
2. 執行下列指令，授予服務帳戶讀取
   及寫入您在上一步建立的值區中管線構件的權限。

       gcloud storage buckets add-iam-policy-binding gs://BUCKET_NAME \
       --member=serviceAccount:SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com \
       --role=roles/storage.objectUser

   請替換下列值：
   - <var translate="no">SERVICE_ACCOUNT_ID</var>：服務帳戶的 ID。
   - <var translate="no">PROJECT_ID</var>：建立服務帳戶所在的專案。
   - <var translate="no">BUCKET_NAME</var>：您要授予服務帳戶存取權限的值區名稱。

   或者，如果您偏好使用 Compute Engine 預設服務帳戶
   來執行管線，請執行 [`gcloud iam service-accounts list`](https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/list) 指令，找出該帳戶的專案編號。

       gcloud iam service-accounts list

   Compute Engine 預設服務帳戶的名稱格式如下：`PROJECT_NUMBER-compute@developer.gserviceaccount.com`。

   執行下列指令，授予 Compute Engine 預設服務帳戶讀取
   及寫入您在上一步建立的值區中管線構件的權限。

       gcloud storage buckets add-iam-policy-binding gs://BUCKET_NAME \
       --member=serviceAccount:PROJECT_NUMBER-compute@developer.gserviceaccount.com \
       --role=roles/storage.objectUser

   請替換下列值：
   - <var translate="no">PROJECT_NUMBER</var>：Compute Engine 預設服務帳戶的專案編號。
   - <var translate="no">BUCKET_NAME</var>：您要授予服務帳戶存取權限的值區名稱。

   進一步瞭解[控管 Cloud Storage 值區的存取權](https://docs.cloud.google.com/storage/docs/access-control)。

## 建立使用 CMEK 的中繼資料存放區（選用）

請使用下列指示，建立 CMEK 並設定
使用此 CMEK 的 Vertex ML Metadata 中繼資料存放區。

1. [使用 Cloud Key Management Service 設定客戶管理的加密金鑰。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt#configure-cmek)

2. 使用下列 REST 呼叫，透過您的 CMEK 建立專案的預設中繼資料存放區。


   使用任何請求資料之前，
   請先進行下列替換：
   - <var translate="no">LOCATION_ID</var>：您的區域。
   - <var translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
   - <var translate="no">KEY_RING</var>：加密金鑰所在的 Cloud KMS 金鑰環名稱。
   - <var translate="no">KEY_NAME</var>：您要為此中繼資料存放區使用的加密金鑰名稱。


   HTTP 方法和網址：

   ```
   POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores?metadata_store_id=default
   ```


   要求 JSON 內文：

   ```
   {
     "encryption_spec": {
       "kms_key_name": "projects/PROJECT_ID/locations/LOCATION_ID/keyRings/KEY_RING/cryptoKeys/KEY_NAME"
     },
   }
   ```

   如要傳送要求，請展開下列其中一個選項：

   #### curl (Linux、macOS 或 Cloud Shell)

   > [!NOTE]
   > **注意：**下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方式是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或是使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動為您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前有效的帳戶。


   請將要求內文儲存在名為 `request.json` 的檔案中。
   請在終端機中執行下列指令，在目前目錄中建立或覆寫
   這個檔案：

   ```
   cat > request.json << 'EOF'
   {
     "encryption_spec": {
       "kms_key_name": "projects/PROJECT_ID/locations/LOCATION_ID/keyRings/KEY_RING/cryptoKeys/KEY_NAME"
     },
   }
   EOF
   ```


   然後執行下列指令，傳送 REST 要求：

   ```
   curl -X POST \
        -H "Authorization: Bearer $(gcloud auth print-access-token)" \
        -H "Content-Type: application/json; charset=utf-8" \
        -d @request.json \
        "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores?metadata_store_id=default"
   ```

   #### PowerShell (Windows)

   > [!NOTE]
   > **注意：**下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方式是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前有效的帳戶。


   請將要求內文儲存在名為 `request.json` 的檔案中。
   請在終端機中執行下列指令，在目前目錄中建立或覆寫
   這個檔案：

   ```
   @'
   {
     "encryption_spec": {
       "kms_key_name": "projects/PROJECT_ID/locations/LOCATION_ID/keyRings/KEY_RING/cryptoKeys/KEY_NAME"
     },
   }
   '@  | Out-File -FilePath request.json -Encoding utf8
   ```


   然後執行下列指令，傳送 REST 要求：

   ```
   $cred = gcloud auth print-access-token
   $headers = @{ "Authorization" = "Bearer $cred" }

   Invoke-WebRequest `
       -Method POST `
       -Headers $headers `
       -ContentType: "application/json; charset=utf-8" `
       -InFile request.json `
       -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/metadataStores?metadata_store_id=default" | Select-Object -Expand Content
   ```

   您應該會收到類似下列的 JSON 回應：

   ```
   {
     "name": "projects/PROJECT_ID/locations/LOCATION_ID/operations/OPERATIONS_ID",
     "metadata": {
       "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateMetadataStoreOperationMetadata",
       "genericMetadata": {
         "createTime": "2021-05-18T18:47:14.494997Z",
         "updateTime": "2021-05-18T18:47:14.494997Z"
       }
     }
   }
   ```

   <br />
