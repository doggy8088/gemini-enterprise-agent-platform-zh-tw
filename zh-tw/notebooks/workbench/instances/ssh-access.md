---
title: "SSH 存取"
original_title: "SSH access"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/ssh-access"
lastmod: "2026-11-20T00:25:09+00:00"
---

本指南說明如何使用 SSH 通訊埠轉送，存取 Gemini Enterprise Agent Platform Workbench 執行個體的
JupyterLab 使用者介面。

## 設定 SSH 通訊埠轉送並存取 JupyterLab 使用者介面

如要設定
[SSH 通訊埠轉送](https://cloud.google.com/solutions/connecting-securely#port-forwarding-over-ssh)，
請完成下列步驟，然後透過
本機瀏覽器存取您的 JupyterLab 工作階段：

1. 在您慣用的終端機或
   [Cloud Shell](https://console.cloud.google.com/?cloudshell=true) 中，使用 [Google Cloud CLI](https://docs.cloud.google.com/sdk/gcloud.md.txt)
   執行下列指令：

   ```bash
   gcloud compute ssh \
       --project PROJECT_ID \
       --zone ZONE \
       INSTANCE_NAME \
       -- -L 8080:localhost:8080
   ```

   請替換下列項目：
   - `PROJECT_ID`：您的 [Google Cloud 專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)
   - `ZONE`：您的執行個體所在的[可用區](https://docs.cloud.google.com/compute/docs/regions-zones.md.txt)
   - `INSTANCE_NAME`：您的執行個體名稱

   如果使用 Cloud Shell 執行指令，請在
   SSH 旗標中加入 `-4`，以使用 IPv4 進行連線。例如：

   ```bash
   -- -4 -L LOCAL_PORT:localhost:REMOTE_PORT
   ```
2. 透過本機瀏覽器存取您的 JupyterLab 工作階段：

   - 如果您是在本機上執行指令，請前往
     `https://localhost:8080` 以存取 JupyterLab。

   - 如果您是使用
     [Cloud Shell](https://console.cloud.google.com/?cloudshell=true)
     執行指令，請透過通訊埠 8080 的
     ![](https://docs.cloud.google.com/static/shell/docs/images/web_preview.svg)「網頁預覽」存取 JupyterLab。

## 為什麼需要使用 SSH 存取執行個體

如要透過 HTTPS 存取 JupyterLab，您的 Agent Platform Workbench
執行個體必須能存取 Google Cloud Proxy 服務。
執行個體啟動時，會嘗試向
Proxy 服務註冊。如果無法取得 Proxy 存取權，
執行個體便會提示您透過 SSH 存取 JupyterLab。

以下是可能無法透過 HTTPS 存取
JupyterLab 的常見原因：

- JupyterLab 執行個體的 Proxy 模式中繼資料設定
  不正確。

- 您的網路設定為封鎖執行 JupyterLab 筆記本的虛擬機器 (VM) 的網際網路存取。

- 您的執行個體沒有外部 IP 位址。

- 您的 [VPC Service Controls](https://docs.cloud.google.com/vpc-service-controls/docs/overview.md.txt) 設定
  封鎖了對 [Artifact Registry](https://docs.cloud.google.com/artifact-registry/docs/overview.md.txt) 的存取。

以下各節說明如何解決這些問題。

如要讓變更生效，在嘗試解決這些問題時，
您可能需要重新啟動筆記本的 VM。

## JupyterLab 執行個體的 Proxy 模式中繼資料設定不正確

根據預設，建立 Agent Platform Workbench 執行個體時，
Agent Platform Workbench 會加入 Proxy 模式中繼資料設定。
如果您變更或移除 Proxy 模式中繼資料設定，
執行個體就無法連線至 Proxy 服務。

如要新增或修改中繼資料，確保 Proxy 模式項目設為
正確的值（例如：`project_editors`），請使用
Notebooks API 中的
[`projects.locations.instances.patch`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/patch.md.txt)
方法，或 Agent Platform SDK 中的
[`gcloud workbench instances update`](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/update.md.txt)
指令。

## 網路封鎖了網際網路存取

您的 JupyterLab 執行個體會透過公開網址存取 Proxy 服務。
如果您的虛擬私有雲網路設定封鎖了對公開網際網路的存取，
或防火牆規則封鎖了輸出流量，您必須使用 SSH 存取
Agent Platform Workbench 執行個體。
如果可能，您可以與
網路和防火牆管理員合作，允許透過公開網際網路存取您的
執行個體。

## 執行個體沒有外部 IP 位址

您建立 Agent Platform Workbench 執行個體時
可能未設定外部 IP 位址。如果需要變更，
請完成下列步驟。

1. 在 Google Cloud 控制台中，前往「**Instances**」頁面。

   [前往 Instances](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 按一下需要修改的執行個體名稱。

3. 按一下「**查看 VM 詳細資料**」。

4. 按一下「**編輯**」。

5. 在「**網路介面**」部分中，展開您希望
   擁有外部 IP 位址的網路。

6. 按一下「**外部 IP 位址**」下拉式選單，
   然後選取您要的選項。
   如要解決這個問題，您不得選取「**無**」。

7. 在「**網路介面**」部分中，按一下「**完成**」。

8. 按一下「**儲存**」。

## VPC Service Controls 設定封鎖了對 Artifact Registry 的存取

如要連線至 Proxy 服務，
您的 Agent Platform Workbench 執行個體會執行一個
從 Artifact Registry 下載的代理程式。沒有這個代理程式，
您的執行個體就無法連線至 Proxy 服務。

如果您的 VPC Service Controls 設定封鎖了對
Artifact Registry 的存取，您必須將 Artifact Registry
服務加入 VPC Service Controls 的服務範圍。
[進一步瞭解服務範圍的運作方式，以及 VPC Service Controls 可用來保護哪些服務](https://docs.cloud.google.com/vpc-service-controls/docs/overview#capabilities)。

## 進一步疑難排解

如果仍然無法連線，請嘗試查看虛擬機器的主控台
記錄。這些記錄可能有助於您瞭解
Agent Platform Workbench 執行個體無法
向 Proxy 服務註冊的原因。

如要存取這些記錄，請完成下列步驟：

1. 在 Google Cloud 控制台中，前往「**Instances**」頁面。

   [前往 Instances](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 選取您要疑難排解的執行個體。

3. 在 **Logs** ，按一下「**序列埠 1（主控台）**」。

## 後續步驟

如需解決其他問題的提示，
請參閱[Agent Platform Workbench 執行個體疑難排解一節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench#instances)。
