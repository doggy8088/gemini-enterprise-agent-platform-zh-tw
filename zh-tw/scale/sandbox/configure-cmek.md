---
title: "設定客戶自行管理加密金鑰 (CMEK)"
original_title: "Configure CMEK"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/configure-cmek"
lastmod: "2026-12-04T14:26:15+00:00"
---

使用您擁有並控制的 Cloud Key Management Service 金鑰，加密沙箱的靜止資料。

## 總覽

Google Cloud 預設會使用 Google 擁有並管理的加密金鑰，加密您的靜止資料。[客戶自行管理加密金鑰 (CMEK)](https://docs.cloud.google.com/kms/docs/cmek.md.txt) 可讓您建立並管理 [Cloud KMS](https://docs.cloud.google.com/kms/docs.md.txt) 加密金鑰，以便稽核其使用情形、輪替金鑰，並停用或銷毀金鑰，讓受保護的資料無法讀取。

Gemini Enterprise Agent Platform 沙箱會在隔離環境中執行您代理程式的程式碼、瀏覽器或自訂容器。該環境會將客戶內容寫入磁碟，並可建立檢查點存入快照；當您在沙箱的父項 Gemini Enterprise Agent Platform 執行個體上啟用 CMEK 時，CMEK 會保護這些內容。

您只能在建立 Gemini Enterprise Agent Platform 執行個體時，為 Gemini Enterprise Agent Platform 沙箱設定 CMEK。CMEK 金鑰會保護 Gemini Enterprise Agent Platform 執行個體及其子資源，包括沙箱環境、範本與快照。

## CMEK 為沙箱加密的內容

在父項 Gemini Enterprise Agent Platform 執行個體上啟用 CMEK 後，會以您的金鑰加密沙箱的靜止資料介面：

- **GKE 節點開機磁碟／根檔案系統：** 工作階段在執行階段寫入的檔案，以及分頁至磁碟的記憶體內狀態（節點開機磁碟 CMEK）。
- **快照 Cloud Storage 值區：** 沙箱的磁碟與記憶體檢查點（快照）（值區預設加密）。

資源中繼資料（名稱、標籤、狀態、連線資訊），以及環境變數與服務帳戶電子郵件地址，不會以 CMEK 金鑰加密。

如要加密[自訂容器映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/custom-containers.md.txt)，請在您自己的 Artifact Registry 存放區上設定 CMEK。

## 限制與注意事項

- Gemini Enterprise Agent Platform 的 CMEK 僅支援單一區域金鑰。不支援多區域、雙區域與全域金鑰。
- 金鑰在您建立 Gemini Enterprise Agent Platform 執行個體時即不可變更。如要使用不同的金鑰，您需要建立新的 Gemini Enterprise Agent Platform 執行個體。輪替至同一金鑰的新版本則受支援，且會自動套用。
- 如果您停用或銷毀金鑰版本，或撤銷 Encrypter/Decrypter 角色，沙箱將無法佈建或恢復，快照寫入也會失敗。恢復金鑰存取權即可復原沙箱資源。

## 事前準備

- 擁有或建立 Cloud KMS [金鑰環與金鑰](https://docs.cloud.google.com/kms/docs/resource-hierarchy.md.txt)。最佳做法是將金鑰放在與 Gemini Enterprise Agent Platform 工作負載不同的專案中，並由不同的管理員管理。
- 確認您具備建立與管理金鑰的角色 (`roles/cloudkms.admin`)，以及建立 Gemini Enterprise Agent Platform 執行個體的權限。
- 如果尚未建立 Agent Runtime 服務代理程式，請先建立：

  ```bash
  # Create the service agent if needed
  gcloud beta services identity create \
      --service=aiplatform.googleapis.com \
      --project=PROJECT_ID
  ```

## 建立 Cloud KMS 金鑰

在與 Gemini Enterprise Agent Platform 執行個體相同的區域中，建立單一區域金鑰：

```bash
# Key ring (once per region)
gcloud kms keyrings create sandbox-keyring \
    --location=REGION

# Key
gcloud kms keys create sandbox-key \
    --location=REGION \
    --keyring=sandbox-keyring \
    --purpose=encryption
```

請替換下列內容：

- `REGION`：Gemini Enterprise Agent Platform 執行個體所在的 Google Cloud 區域（例如 `us-central1`）。

## 授予 Agent Platform 服務代理程式金鑰存取權

將該金鑰上的 Cloud KMS CryptoKey Encrypter/Decrypter 角色 (`roles/cloudkms.cryptoKeyEncrypterDecrypter`) 授予 Agent Runtime 服務代理程式：

```bash
# Grant Encrypter/Decrypter on the key
gcloud kms keys add-iam-policy-binding sandbox-key \
    --location=REGION \
    --keyring=sandbox-keyring \
    --member="serviceAccount:service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com" \
    --role="roles/cloudkms.cryptoKeyEncrypterDecrypter"
```

請替換下列內容：

- `PROJECT_NUMBER`：您的 Google Cloud 專案編號。

> [!CAUTION]
> **注意：**由於 `service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com` 是專案中所有預設身分代理程式共用的服務帳戶，請在特定的 CMEK 金鑰上授予 `roles/cloudkms.cryptoKeyEncrypterDecrypter`，而非在專案層級授予。

## 在 Agent Platform 執行個體上啟用 CMEK

建立 Gemini Enterprise Agent Platform 執行個體時，設定 `encryption_spec.kms_key_name`。您在其下建立的每個沙箱範本與沙箱都會繼承這把金鑰。

### Python SDK

```python
import vertexai

client = vertexai.Client(project="PROJECT_ID", location="REGION",
                        http_options={"api_version": "v1beta1"})
agent_instance = client.agent_engines.create(
    config={
        "encryption_spec": {
            "kms_key_name":
                "projects/PROJECT_ID/locations/REGION/keyRings/sandbox-keyring/cryptoKeys/sandbox-key"
        }
    },
)
```

### REST

使用 REST API 時，在建立時於 `reasoningEngines.encryptionSpec.kmsKeyName` 設定相同的值：

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/reasoningEngines \
  -d '{
    "display_name": "cmek-protected-engine",
    "encryption_spec": {
      "kms_key_name": "projects/PROJECT_ID/locations/REGION/keyRings/sandbox-keyring/cryptoKeys/sandbox-key"
    }
  }'
```

## 建立沙箱並驗證 CMEK 設定

1. 在受 CMEK 保護的 Gemini Enterprise Agent Platform 執行個體下，[建立您的沙箱範本與沙箱](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/custom-containers.md.txt)。
2. 透過[取得執行個體詳細資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt#get)，確認 Gemini Enterprise Agent Platform 執行個體在 `encryption_spec.kms_key_name` 中回報您的金鑰。
3. 您可以選擇查看 [Cloud KMS 稽核記錄](https://docs.cloud.google.com/kms/docs/audit-logging.md.txt)，確認沙箱啟動與快照寫入時確實發生加密與解密作業。

## 後續步驟

- 閱讀 [Gemini Enterprise Agent Platform 的 CMEK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt)。
- 請參閱[部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)，瞭解如何為 Agent Runtime 啟用 CMEK。
- 在 Cloud KMS 中查看 [CMEK 整合](https://docs.cloud.google.com/kms/docs/cmek.md.txt)與[金鑰輪替](https://docs.cloud.google.com/kms/docs/key-rotation.md.txt)。
- 閱讀[沙箱總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox.md.txt)與[管理快照](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/manage-snapshots.md.txt)。
