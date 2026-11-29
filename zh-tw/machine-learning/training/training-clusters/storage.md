---
title: "儲存空間"
original_title: "Storage"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/storage"
lastmod: "2026-11-20T00:25:38+00:00"
---

如果您有興趣使用 Gemini Enterprise Agent Platform 訓練叢集，請聯絡您的業務代表以取得存取權。

為訓練叢集選擇合適的儲存設定，對於效能與穩定性至關重要。此服務會與兩種不同且高效能的儲存解決方案整合：

- Filestore：必要的代管檔案服務，可為叢集中的所有節點提供共用的 `/home` 目錄。
- Google Cloud Managed Lustre：選用的平行檔案系統，專為極致 I/O 效能而設計，非常適合用於處理龐大資料集的訓練。請將其視為高效能工作儲存空間，而非記錄系統，並將 Cloud Storage 做為可靠的資料來源。詳情請參閱[將 Managed Lustre 資料備份至 Cloud Storage](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/storage.md.txt#lustre-backup)。

本頁概述這些儲存解決方案的主要用途，並說明成功與叢集整合所需的特定網路與部署需求。

## 訓練叢集的儲存整合

Gemini Enterprise Agent Platform 訓練叢集的運作仰賴特定的網路儲存解決方案。Filestore 是必要服務，可為叢集提供共用的 `/home` 目錄；而 Managed Lustre 則是選用的高效能檔案系統，適用於要求嚴苛的工作負載。

在部署叢集之前，正確設定這些儲存服務的網路至關重要。

### 用於主目錄的 Filestore

此服務使用 Filestore 執行個體，為叢集提供共用的 `/home` 目錄。為確保連線正常，您必須依下列特定順序建立雲端資源：

1. 建立 VPC 網路：首先，部署已設定建議 MTU（例如 8896）的 VPC 網路。
2. 建立 Filestore 執行個體：接著，將 Filestore 執行個體部署*至您剛才建立的 VPC 中*。
3. 建立訓練叢集：最後，部署叢集，叢集接著就能連線至同一網路內的 Filestore 執行個體。

### 用於高效能工作負載的 Google Cloud Managed Lustre

對於需要最高 I/O 效能的工作負載，您可以掛接 Managed Lustre 檔案系統。此服務會使用私人服務存取連線至您的 VPC。

Managed Lustre 針對輸送量而非耐久性進行了最佳化。執行個體屬於區域層級，且不具備快照、備份或取消刪除功能。請將無法重新產生的任何內容備份至 Cloud Storage。詳情請參閱[將 Managed Lustre 資料備份至 Cloud Storage](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/storage.md.txt#lustre-backup)。

### 將 Managed Lustre 資料備份至 Cloud Storage

將 Cloud Storage 做為 Managed Lustre 背後的可靠資料來源。這麼做可保護您的檢查點，並讓您在執行個體發生故障或遭到刪除時快速復原。

> [!CAUTION]
> **警告：**刪除 Managed Lustre 執行個體會永久銷毀其內容。由於此服務不提供快照與取消刪除功能，僅存於執行個體上的資料將無法復原。

Managed Lustre 內建高輸送量傳輸功能，可直接匯出至 Cloud Storage。傳輸是增量式的：每次執行只會複製目的地中尚不存在，或自上次傳輸後有所變更的檔案。

需要授權兩個身分。啟動匯出的使用者或服務帳戶需要 `lustre.instances.exportData`，該權限包含在 `roles/lustre.admin` 角色中，或可透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)授予。Managed Lustre 服務代理程式則另外需要目的地值區的寫入存取權。

1. 授予 Managed Lustre 服務代理程式目的地值區的寫入存取權。每個值區只需執行一次：

   ```bash
   gcloud storage buckets add-iam-policy-binding gs://BUCKET_NAME \
     --member=serviceAccount:service-PROJECT_NUMBER@gcp-sa-lustre.iam.gserviceaccount.com \
     --role=roles/storage.objectUser
   ```

   其中：
   - <var translate="no">BUCKET_NAME</var> 是目的地值區。
   - <var translate="no">PROJECT_NUMBER</var> 是包含 Managed Lustre 執行個體的專案編號。詳情請參閱 [Managed Lustre 服務代理程式的權限](https://docs.cloud.google.com/managed-lustre/docs/transfer-data.md.txt#sa-permissions)。
2. 將檔案系統匯出至值區：

   ```bash
   gcloud lustre instances export-data INSTANCE_ID \
     --location=ZONE \
     --lustre-path="/" \
     --gcs-path-uri="gs://BUCKET_NAME/INSTANCE_ID/"
   ```

   其中：
   - <var translate="no">INSTANCE_ID</var> 是要備份的 Managed Lustre 執行個體名稱。
   - <var translate="no">ZONE</var> 是執行個體所在的區域，例如 `us-central1-a`。

   `--gcs-path-uri` 值可以是單獨的值區，或是值區內的路徑。如果您加入路徑，路徑結尾必須是正斜線。將每個執行個體匯出至以其命名的路徑，可讓執行個體保持區隔：如果您將多個 Managed Lustre 執行個體掛接至叢集，請為每個執行個體指定各自的路徑，因為匯出至相同路徑的兩個執行個體會互相覆寫對方的檔案。

為保持備份為最新狀態，請定期執行匯出。例如，您可以在登入節點上執行每日 cron 工作，而非只在訓練執行結束時才執行。由於傳輸是增量式的，首次執行之後的每次執行都只會複製有所變更的內容。

規劃備份時，請考量下列事項：

- 每個執行個體一次只能有一個傳輸作業處於作用中狀態。在另一個傳輸仍在執行時啟動的傳輸會失敗，並顯示 `ABORTED: unable to queue the operation`。
- 匯出絕不會刪除目的地中的物件，因此您在 Managed Lustre 上刪除的檔案仍會保留在值區中。請在目的地值區上啟用[物件版本管理](https://docs.cloud.google.com/storage/docs/object-versioning.md.txt)，以便您也能復原遭到不當內容覆寫的檔案。
- 符號連結、空白目錄，以及使用 `lfs setstripe` 設定的分條配置都不會保留，而硬連結會匯出為個別物件，因此硬連結檔案在值區中會依連結數量占用空間。POSIX UID、GID、模式與 mtime 會保留為自訂物件中繼資料。
- 以原子方式寫入檢查點——先寫入暫存路徑，再將檔案重新命名至正確位置——如此一來，在寫入期間執行的匯出只會擷取先前的檔案或完整的新檔案，而絕不會擷取部分檔案。

若要還原，請建立新的 Managed Lustre 執行個體，並使用 `gcloud lustre instances import-data` 將資料載回。詳情請參閱[在 Cloud Storage 之間傳輸資料](https://docs.cloud.google.com/managed-lustre/docs/transfer-data.md.txt)。

### 關鍵網路限制：不支援遞移對等互連

Filestore 與 Google Cloud Managed Lustre 的一項關鍵限制是兩者都不支援遞移對等互連。這表示只有直接連線的 VPC 內的資源才能存取儲存服務。例如，如果叢集的 VPC (N1) 與儲存服務對等互連，與 N1 對等互連的另一個 VPC (N2) 將無法存取該服務。

### 訓練叢集的儲存整合

Gemini Enterprise Agent Platform 訓練叢集的運作仰賴特定的網路儲存解決方案。Filestore 是必要服務，可為叢集提供共用的 `/home` 目錄；而 Google Cloud Managed Lustre 則是選用的高效能檔案系統，適用於要求嚴苛的工作負載。 在部署叢集之前，正確設定這些儲存服務的網路至關重要。

### Filestore

### Filestore 搭配訓練叢集的主要用途

除了做為強制性的主目錄之外，Filestore 還提供彈性的方式，可與叢集共用資料。


**額外的共用儲存空間** ：您可以將一或多個額外的 Filestore 執行個體掛接至任何節點集區。這適用於為訓練工作提供共用資料集、應用程式二進位檔或其他通用檔案。在節點集區設定中指定時，訓練叢集會自動將這些執行個體掛接至每個節點上的 `/mnt/filestore` 目錄。

### Filestore 需求


要讓 Filestore 與訓練叢集成功整合，需要下列設定：

- **啟用 API**：您必須先在 Google Cloud 專案中啟用 Filestore API，才能建立叢集。
- **強制性的 `/home` 目錄** ：每個訓練叢集都需要專用的 Filestore 執行個體，做為共用的 `/home` 目錄。此執行個體有特定的設定需求：
  - **網路**：它必須位於與叢集的運算節點及登入節點相同的 VPC 網路中。
  - **位置**：它必須位於與叢集相同的區域或地區。
  - **設定** ：透過 API 建立叢集時，您必須在 `` `orchestrator_spec.slurm_spec.home_directory_storage` `` 欄位中指定此執行個體的完整資源名稱。

<br />

### 設定 Filestore 儲存空間


請在您要建立叢集的區域中，建立區域層級或地區層級的 Filestore 執行個體。Agent Platform API 要求叢集必須掛接 Filestore，做為 `/home` 目錄。此 Filestore 必須與所有運算節點及登入節點位於同一區域或地區，且位於同一網路中。在下列範例中，Filestore 部署使用 172.16.10.0/24。


```python
    SERVICE_TIER=ZONAL # Can use BASIC_SSD

    # Create reserved IP address range
    gcloud compute addresses create CLUSTER_IDfs-ip-range \
        --project=PROJECT_ID \
        --global \
        --purpose=VPC_PEERING \
        --addresses=172.16.10.0 \
        --prefix-length=24 \
        --description="Filestore instance reserved IP range" \
        --network=NETWORK

    # Get the CIDR range
    FS_IP_RANGE=$(
      gcloud compute addresses describe CLUSTER_IDfs-ip-range \
        --global  \
        --format="value[separator=/](address, prefixLength)"
    )

    # Create the Filestore instance
    gcloud filestore instances create FS_INSTANCE_ID \
        --project=PROJECT_ID \
        --location=ZONE \
        --tier=ZONAL \
        --file-share=name="nfsshare",capacity=1024 \
    --network=name=NETWORK,connect-mode=DIRECT_PEERING,reserved-ip-range="${FS_IP_RANGE}"
  
```

<br />

### Lustre


Google Cloud Managed Lustre 提供高效能的全代管平行檔案系統，針對 AI 與 HPC 應用程式進行了最佳化。Managed Lustre 具備多 PB 級容量與高達 1 TBps 的輸送量，可協助將要求嚴苛的工作負載遷移至雲端。


Managed Lustre 執行個體位於[區域內的地區](https://docs.cloud.google.com/managed-lustre/docs/locations.md.txt)中。區域是您可以執行資源的特定地理位置。每個區域會再細分為數個地區。例如，位於美國中部的 `us-central1` 區域有 `us-central1-a`、`us-central1-b`、`us-central1-c` 與 `us-central1-f` 等地區。詳情請參閱[地理位置與區域](https://docs.cloud.google.com/docs/geography-and-regions.md.txt)。


為降低網路延遲，建議您在接近預定使用位置的區域與地區中建立 Managed Lustre 執行個體。

建立 Managed Lustre 執行個體時，您必須定義下列屬性：

- Google Cloud 使用的執行個體名稱。
- 用戶端工具使用的檔案系統名稱，例如 `lfs`。
- 以 GiB 為單位的儲存容量。容量範圍為 9,000 GiB 至 \~8 PiB (7,632,000 GiB)。執行個體的大小上限取決於其效能層級。
- Managed Lustre 提供**效能層級**，範圍從每 TiB 125 MBps 至每 TiB 1000 MBps。
- 為獲得最佳效能，請在與訓練叢集相同的地區中建立執行個體。
- 此執行個體的 VPC 網路必須與訓練叢集使用的網路相同。

<br />


Managed Lustre 提供 [4 種效能層級](https://docs.cloud.google.com/managed-lustre/docs/performance.md.txt)，每種層級的每 TiB 最高輸送量速度各不相同。效能層級也會影響執行個體大小的最小值、最大值，以及可接受容量值之間的步長。建立執行個體後，您無法變更其效能層級。


部署 Managed Lustre 需要私人服務存取，此存取會使用專用的 /20 子網路，在訓練叢集的 VPC 與代管 Managed Lustre 的 VPC 之間建立 VPC 對等互連。

> [!CAUTION]
> **警告：** Managed Lustre 針對輸送量而非耐久性進行了最佳化。執行個體屬於區域層級，且不具備快照、備份或取消刪除功能，因此刪除執行個體會永久銷毀其內容。請將 Cloud Storage 做為 Managed Lustre 背後的可靠資料來源，並備份任何無法重新產生的內容。Managed Lustre 提供內建的增量傳輸功能，可直接匯出至 Cloud Storage。詳情請參閱[在 Cloud Storage 之間傳輸資料](https://docs.cloud.google.com/managed-lustre/docs/transfer-data.md.txt)。

### 設定 Managed Lustre 執行個體（選用）


只有在您想在 Model Development Service 中使用 Managed Lustre 時，才使用 Google Cloud Managed Lustre。


Google Cloud Managed Lustre 是 Google Cloud 上全代管的高效能平行檔案系統服務，專為加速 AI／機器學習與高效能運算 (HPC) 中要求嚴苛的工作負載而設計。


為在使用訓練叢集時獲得最佳效能，Google Cloud Managed Lustre 應使用 VPC 對等互連，從與訓練叢集相同的 VPC 與地區進行部署，以連線至[服務網路](https://docs.cloud.google.com/managed-lustre/docs/vpc.md.txt#create_and_configure_the_vpc)。

### 建立 Lustre 執行個體


```
    gcloud lustre instances create LUSTRE_INSTANCE_ID \
    --project=PROJECT_ID \
    --location=ZONE \
    --filesystem=lustrefs \
    --per-unit-storage-throughput=500 \
    --capacity-gib=36000 \
    --network=NETWORK_NAME

  
```

<br />

## Cloud Storage 掛接

做為必要條件，請確認 VM 服務帳戶具備 Storage Object User 角色。

### 預設掛接

Gemini Enterprise Agent Platform 訓練叢集使用 Cloud Storage FUSE，將您的 Cloud Storage 值區動態掛接至所有登入節點與運算節點，讓您可以透過 `/gcs` 目錄存取這些值區。動態掛接的值區無法從根掛接點 `/gcs` 列出。您可以將動態掛接的值區做為子目錄存取：

> [!NOTE]
> **注意：**動態掛接的值區無法從根掛接點 `/gcs` 列出。值區名稱必須做為作業的一部分指定。

    user@testcluster:$ ls /gcs/your-bucket-name
    user@testcluster:$ cd /gcs/your-bucket-name

### 自訂掛接

若要使用自訂選項將特定 Cloud Storage 值區掛接至本機目錄，請使用下列指令結構，方法是在建立叢集時將其做為啟動指令碼的一部分傳入，或是在建立叢集後直接在節點上執行。

    sudo mkdir -p $MOUNT_DIR
    echo "$GCS_BUCKET $MOUNT_DIR gcsfuse $OPTION_1,$OPTION_2,..." | sudo tee -a /etc/fstab
    sudo mount -a

例如，若要將值區 `mtdata` 掛接至 `/data` 目錄，請使用下列指令：

    sudo mkdir -p /data
    echo "mtdata /data gcsfuse defaults,_netdev,implicit_dirs,allow_other,dir_mode=777,file-mode=777,metadata_cache_negative_ttl_secs=0,metadata_cache_ttl_secs=-1,stat_cache_max_size_mb=-1,type_cache_max_size_mb=-1,enable_streaming_writes=true" | sudo tee -a /etc/fstab
    sudo mount -a

為實現全自動且一致的設定，請將自訂掛接指令碼納入叢集的啟動指令碼中。這種做法可確保 Cloud Storage 值區在啟動時自動掛接至所有節點，無需手動設定。

如需專為 AI/ML 工作負載量身打造的其他設定建議，請參閱[效能調校最佳做法指南](https://docs.cloud.google.com/storage/docs/cloud-storage-fuse/performance.md.txt)。指南針對訓練、推論與檢查點，提供最佳化 Cloud Storage FUSE 的具體指引。

## 後續步驟

後續步驟著重於有效運用叢集進行大規模訓練。

- 調整程式碼以進行分散式訓練：為充分利用多節點叢集與高效能儲存空間，請調整訓練程式碼以適應分散式環境。
  - [瞭解 Agent Platform 上的分散式訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training.md.txt)
- 使用 Gemini Enterprise Agent Platform Pipelines 協調工作：對於正式版工作流程，請使用 Agent Platform Pipelines 自動執行資料準備、工作提交與模型註冊流程。
  - [在管線中執行自訂訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/run-pipeline.md.txt#run_a_custom_training_job_in_a_pipeline)
- 監控及偵錯訓練工作：追蹤分散式訓練工作的進度與資源使用率，以找出並解決問題。
  - [在 Agent Platform 上監控訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/monitoring-metrics.md.txt)
