---
title: "刪除叢集"
original_title: "Delete Cluster"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/delete-cluster"
lastmod: "2026-11-20T00:25:16+00:00"
---

當您完成為 Gemini Enterprise Agent Platform 上的 Ray 叢集[開發應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/develop-application.md.txt)後，請刪除叢集，以免產生不必要的費用。

> [!NOTE]
> **注意：**刪除叢集後，最多兩小時內無法重複使用叢集名稱。

### Console

1. 在 Google Cloud 控制台中，前往 Ray on Agent Platform 頁面。

   [前往 Ray 頁面](https://console.cloud.google.com/vertex-ai/ray)
2. 選取要刪除的 Gemini Enterprise Agent Platform Ray 叢集。

3. 按一下 **Delete**。

### Agent Platform SDK for Python

在連線至 Ray 叢集的同一個 Python 環境中，執行下列程式碼：

```python
# Shut down the Ray on Agent Platform if currently connected
ray.shutdown()

# Delete cluster
vertex_ray.delete_ray_cluster(CLUSTER_RESOURCE_NAME)
```

其中：

- <var translate="no">CLUSTER_RESOURCE_NAME</var>: CLUSTER_RESOURCE_NAME='projects/{}/locations/{}/persistentResources/{}'.format(<var translate="no">PROJECT_ID</var>, <var translate="no">LOCATION</var>, <var translate="no">CLUSTER_NAME</var>).
