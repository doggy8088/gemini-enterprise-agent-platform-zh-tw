---
title: "VPC 網路對等互連"
original_title: "VPC"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/vpc"
lastmod: "2026-11-20T00:25:09+00:00"
---

如要降低向量比對線上查詢的網路延遲，可以使用 [private services access](https://docs.cloud.google.com/vpc/docs/private-services-access.md.txt)，從您的 Virtual Private Cloud（VPC）呼叫 Agent Platform 服務端點。每個 Google Cloud 專案只能有一個 VPC 網路與 Vector Search 對等互連。如果您已經有一個設定好 private services access 的 VPC，就可以使用該 VPC 與 Vector Search 對等互連。

VPC Network Peering 連線設定是每個 Google Cloud 專案只需執行一次的初始工作。完成這項設定後，您就可以從 VPC 內執行的任何用戶端呼叫 Vector Search 索引。

VPC Network Peering 連線僅為向量比對線上查詢所需。建立、部署和刪除索引的 API 呼叫不需要 VPC Network Peering 連線。

指定的 Google Cloud 專案管理員或網路管理員可以完成下列步驟，建立 VPC Network Peering 連線。

1. 如要設定 Google Cloud 專案、啟用計費功能並啟用 API，請完成下列[事前準備](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering#before_you_begin)步驟。

2. 為避免您的 VPC 網路與我們的服務生產者網路之間發生 IP 位址衝突，您必須為部署 Vector Search 索引的 Vector Search 服務分配一段 IP 位址範圍。詳情請參閱[分配 IP 位址範圍](https://docs.cloud.google.com/vpc/docs/configure-private-services-access#allocating-range)。

   ```sh
   # Note: `prefix-length=16` means a CIDR block with mask /16 is reserved for
   # use by Google services. Make sure to enable the Service Networking API.
   gcloud compute addresses create $PEERING_RANGE_NAME \
       --global \
       --prefix-length=16 \
       --description="peering range for Vector Search" \
       --network=$NETWORK_NAME \
       --purpose=VPC_PEERING \
       --project=$PROJECT_ID
   ```

   ```sh
   # Create the VPC connection.
   gcloud services vpc-peerings connect \
       --service=servicenetworking.googleapis.com \
       --network=$NETWORK_NAME \
       --ranges=$PEERING_RANGE_NAME \
       --project=$PROJECT_ID
   ```

建立私人連線後，您就可以從對等互連 VPC 內執行的任何虛擬機器（VM）執行個體，對 Vector Search 索引發出線上呼叫。

## 使用 IAM 控管存取權

Agent Platform 使用 Identity and Access Management（IAM）管理資源的存取權。如要授予資源的存取權，請將一或多個角色指派給使用者、群組或服務帳戶。

如要使用 Vector Search，請使用[這些預先定義的角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#predefined-roles)，在專案層級授予不同程度的資源存取權。
