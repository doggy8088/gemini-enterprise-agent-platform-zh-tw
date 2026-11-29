---
title: "取消部署模型"
original_title: "Undeploy Model"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/undeploy-model"
lastmod: "2026-11-20T00:25:30+00:00"
---

使用下列其中一種方法取消部署模型並刪除端點。

> [!NOTE]
> **注意：** 只有在已從端點取消部署所有模型後，才能刪除端點。

最佳做法是，在將流量轉移至新模型版本後更換端點上的模型時（例如在自動化 CI/CD 發布期間），請在將流量分配更新為 100% 後至少等待 10--15 分鐘，再開始執行 `undeploy-model`。這段等待時間可讓進行中的推論請求完成，並確保區域路由設定在先前模型資源解除配置前完全同步。

### Google Cloud console

1. 依下列步驟取消部署模型：

   1. 在 Google Cloud console 的 Agent Platform 區段中，前往**端點**頁面。

      [前往端點頁面](https://console.cloud.google.com/agent-platform/endpoints)
   2. 按一下要取消部署的模型名稱與版本 ID，開啟其詳細資料頁面。

   3. 在您的模型所在列中，按一下
      **動作**，然後按一下**從端點取消部署模型**。

   4. 在**從端點取消部署模型**對話方塊中，按一下**取消部署**。

   5. 如要刪除其他模型，請重複上述步驟。

2. 選用：依下列步驟刪除線上推論端點：

   1. 在 Google Cloud console 的 **Gemini Enterprise Agent Platform** 區段中，
      前往**線上預測**頁面。

      [前往線上預測](https://console.cloud.google.com/agent-platform/online-prediction/endpoints)
   2. 選取端點。

   3. 如要刪除端點，請按一下
      **動作**，然後按一下**刪除端點**。

### gcloud

1. 列出專案中所有端點的端點 ID：

   ```bash
   gcloud ai endpoints list \
       --project=PROJECT_ID \
       --region=LOCATION_ID
   ```

   將 <var translate="no">PROJECT_ID</var> 替換為您的專案名稱，並將
   <var translate="no">LOCATION_ID</var> 替換為您使用
   Gemini Enterprise Agent Platform 的區域。
2. 列出已部署至端點的模型的模型 ID：

   ```bash
   gcloud ai endpoints describe ENDPOINT_ID \
       --project=PROJECT_ID \
       --region=LOCATION_ID
   ```

   將 <var translate="no">ENDPOINT_ID</var> 替換為端點 ID。
3. 從端點取消部署模型：

   ```bash
   gcloud ai endpoints undeploy-model ENDPOINT_ID \
       --project=PROJECT_ID \
       --region=LOCATION_ID \
       --deployed-model-id=DEPLOYED_MODEL_ID
   ```

   將 <var translate="no">DEPLOYED_MODEL_ID</var> 替換為模型 ID。
4. 選用：刪除線上推論端點：

   ```bash
   gcloud ai endpoints delete ENDPOINT_ID \
       --project=PROJECT_ID \
       --region=LOCATION_ID
   ```
