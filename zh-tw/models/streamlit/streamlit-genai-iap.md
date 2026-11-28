---
title: "Streamlit 生成式 AI 應用程式與 IAP"
original_title: "Streamlit GenAI IAP"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/streamlit/streamlit-genai-iap"
lastmod: "2026-11-20T00:25:09+00:00"
---

本教學課程說明如何將生成式 AI 應用程式部署至 Cloud Run，並使用 Identity-Aware Proxy (IAP) 加以保護。IAP 為部署至 Cloud Run 的 HTTPS 應用程式提供集中式授權層。您可以透過 IAP 採用應用程式層級或機構層級的存取控制政策，而不必使用網路層級的防火牆。

請注意，雖然也可以使用手動或第三方驗證來保護部署至 Cloud Run 的應用程式，但我們建議在流量龐大或多區域流量的情況下使用 IAP，以避免應用程式服務中斷。

在本教學課程中，您將部署一個呼叫 [Gemini API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/generateContent) 的應用程式。該應用程式以 Streamlit 框架為基礎。

## 事前準備

本教學課程假設您能使用下列工具與框架：

- **Streamlit**：[Streamlit](https://streamlit.io/) 是一套開源應用程式框架，可讓您建立並部署資料應用程式。它使用 Python 將資料指令碼轉換為網頁應用程式。

- **Git**：在本教學課程中，您將使用 Git 存放庫管理應用程式的原始碼。如需進一步瞭解如何使用 Git，請參閱 [Git 文件](https://git-scm.com/doc)。

### Google Cloud 服務

您必須對下列 Google Cloud 服務有基本瞭解：

- **Generative AI on Agent Platform**：提供 Google LLM 的存取能力，讓您能在應用程式中測試、調整並部署這些模型。[進一步瞭解 Generative AI on Agent Platform。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models.md.txt)

- **Cloud Run**：受管理的運算平台，可讓您部署並執行容器映像檔。您將建立 Cloud Run 服務來部署應用程式。[進一步瞭解 Cloud Run。](https://docs.cloud.google.com/run/docs/overview/what-is-cloud-run.md.txt)

- **Cloud Build**：在 Google Cloud 上執行您的建置作業。在本教學課程中，您將設定自動的 [Cloud Build 觸發條件](https://docs.cloud.google.com/build/docs/triggers.md.txt)，每當您將提交推送至 Git 存放庫時，便建置應用程式並部署至 Cloud Run。[進一步瞭解 Cloud Build。](https://docs.cloud.google.com/build/docs/overview.md.txt)

- **Cloud Load Balancing**：協助將流量分散至應用程式的多個執行個體，以達成可擴充性。您將建立 Application Load Balancer，將流量分散至託管於 Cloud Run 的應用程式後端執行個體。Cloud Load Balancing 也是 IAP 的事前準備條件之一。[進一步瞭解 Cloud Load Balancing。](https://docs.cloud.google.com/load-balancing/docs/load-balancing-overview.md.txt)

- **Identity-Aware Proxy (IAP)**：您將使用 IAP 建立集中式授權層來保護應用程式。IAP 會執行驗證與授權檢查，並延伸至連結的 Google Cloud 服務。IAP 也支援 Cloud Load Balancing 並與之無縫整合，是本教學課程中最有效率的安全管理選項。

  如需進一步瞭解 IAP，請參閱 [Identity-Aware Proxy 總覽](https://docs.cloud.google.com/iap/docs/concepts-overview.md.txt)。

  如需瞭解 IAP 如何與 Cloud Run 搭配運作，請參閱 [IAP 的運作方式中的 Cloud Run 章節](https://docs.cloud.google.com/iap/docs/concepts-overview.md.txt#how_iap_works)。

### 有效的網域名稱

此外，您必須擁有有效的網域名稱以佈建憑證，這是設定負載平衡器的必要條件。

## 教學課程頁面

本教學課程包含下列頁面：

1. [設定您的專案與原始碼存放庫。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/streamlit/setup-environment.md.txt)

2. [建立 Cloud Run 服務。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/streamlit/create-cloudrun-service.md.txt)

3. [建立負載平衡器。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/streamlit/create-loadbalancer.md.txt)

4. [設定 Identity-Aware Proxy (IAP)。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/streamlit/configure-iap.md.txt)

5. [測試受 IAP 保護的應用程式。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/streamlit/view-app.md.txt)

6. [清理您的專案。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/streamlit/clean-up.md.txt)

每一頁都假設您已完成教學課程前面頁面的指示。
