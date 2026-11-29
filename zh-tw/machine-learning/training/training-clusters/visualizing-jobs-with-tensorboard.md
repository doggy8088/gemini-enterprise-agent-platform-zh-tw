---
title: "使用 TensorBoard 視覺化工作"
original_title: "Visualizing jobs with TensorBoard"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/visualizing-jobs-with-tensorboard"
lastmod: "2026-11-20T00:25:38+00:00"
---

如果您對 Gemini Enterprise Agent Platform 上的受管訓練叢集感興趣，請聯絡您的銷售代表以取得存取權。

在 Gemini Enterprise Agent Platform 上使用受管訓練叢集時，您可以使用 Vertex AI TensorBoard 以接近即時的方式視覺化訓練記錄。只要將工作負載設定為把記錄儲存至 Cloud Storage 值區，記錄就會自動串流至 TensorBoard 介面進行分析。

### 必要條件

開始之前，請確認您具備下列項目：

- 一個執行中的受管訓練叢集叢集。
- 一個 Cloud Storage 值區，用來存放 TensorBoard 記錄。這個值區必須與您的 TensorBoard 執行個體位於同一區域。設定操作說明請參閱[建立 Cloud Storage 值區](https://docs.cloud.google.com/storage/docs/creating-buckets.md.txt)。
- 一個 Vertex AI TensorBoard 執行個體。建立操作說明請參閱建立 [Vertex AI TensorBoard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup.md.txt#create-tensorboard-instance) 執行個體。
- 正確的 IAM 權限。如要允許 Cloud Storage FUSE 從儲存空間值區讀取及寫入，叢集 VM 使用的服務帳戶需要 Storage Object User (`roles/storage.objectUser`) 角色。

### 啟用 Tensorboard 上傳

如要為工作設定 TensorBoard 整合，請在提交 Slurm 工作時使用 `--extra` 旗標傳遞下列引數：

- `tensorboard_base_output_dir`：指定要上傳記錄的 Cloud Storage 路徑。例如 `gs://my-bucket/my-logs`。

- `tensorboard_url`：指定 Vertex AI TensorBoard 執行個體、實驗或執行作業的網址。如果只提供執行個體，則會建立新的實驗和執行作業。如果省略，則使用專案的預設 TensorBoard 執行個體。例如
  `projects/123/locations/us-central1/tensorboards/456`。

#### 範例

    # Using specific tensorboard instance
    sbatch --extra="tensorboard_base_output_dir=<your-cloud-storage-dir>,tensorboard_url=projects/<project-id>/locations/<location>/tensorboards/<tensorboard-instance-id>" your_script.sbatch

### 從訓練工作寫入記錄

在訓練指令碼中，存取 `AIP_TENSORBOARD_LOG_DIR` 環境變數。這個變數提供專屬的 Cloud Storage 路徑，您的指令碼應將 TensorBoard 記錄寫入該路徑。

路徑的結構如下：

    gs://<your-cloud-storage-path>/<cluster-id>-<cluster-uuid>/tensorboard/job-<job-id>/

下列範例展示完整的工作流程，包含兩個關鍵元件：設定工作的 Slurm 提交指令碼，以及讀取環境變數以寫入記錄的 Python 訓練指令碼。

Slurm 工作指令碼 (simple_job.sbatch)：

    #!/bin/bash
    #SBATCH --job-name=tensorboard-simple-test
    #SBATCH --output=tensorboard-simple-test-%j.out

    # Activate your Python virtual environment if needed
    # source /path/to/your/venv/bin/activate
    python3 simple_logger.py

Python 指令碼 (simple_logger.py)：

    import tensorflow as tf
    import os

    # Get the log directory from the environment variable
    log_dir = os.environ.get("AIP_TENSORBOARD_LOG_DIR")

    print(f"Writing TensorBoard logs to: {log_dir}")
    writer = tf.summary.create_file_writer(log_dir)

    with writer.as_default():
        for step in range(10):
            # Simulate some metrics
            loss = 1.0 - (step * 0.1)
            accuracy = 0.6 + (step * 0.04)

            # Log the metrics
            tf.summary.scalar('loss', loss, step=step)
            tf.summary.scalar('accuracy', accuracy, step=step)
            writer.flush()
            print(f"Step {step}: loss={loss:.4f}, accuracy={accuracy:.4f}")

    writer.close()
    print(f"--- Finished writing metrics to {log_dir} ---")

#### 即時記錄同步

如要視覺化執行中工作的指標，您必須在訓練程式碼中定期關閉並重新建立摘要寫入器。這是必要的，因為 `gcsfuse` 只有在記錄檔關閉後才會將其同步至 Cloud Storage。這種「排清」技巧可確保中繼結果在工作完成前就能顯示在 TensorBoard 控制台中。

### 查看 Vertex AI TensorBoard

提交工作後，您可以前往 Google Cloud 控制台中的[Gemini Enterprise Agent Platform 上的實驗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-view.md.txt#console_name)頁面，監控工作進度。

## 後續步驟

在 Vertex AI TensorBoard 中分析訓練指標、視覺化模型圖表並分析效能，以偵錯問題、最佳化模型，並為模型做好準備，以便整合至完整的 MLOps 工作流程。

- 部署模型以進行推論：將訓練好的模型部署至 Gemini Enterprise Agent Platform 端點，以提供線上推論請求。
  - [將模型部署至端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)
- 管理模型的生命週期：使用 Gemini Enterprise Agent Platform Model Registry 為訓練好的模型建立版本、追蹤及比較，這有助於維持模型治理和再現性。
  - [Gemini Enterprise Agent Platform Model Registry 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/introduction.md.txt)
- 設定模型監控：部署完成後，監控模型的效能偏移和資料異常情形，有助於維持模型在正式環境中的效能。
  - [Gemini Enterprise Agent Platform Model Monitoring 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview.md.txt)
- 最佳化成本並管理叢集：定期檢閱叢集使用率並管理其生命週期（例如在不使用時刪除叢集），以最佳化預留硬體的成本。
  - [瞭解如何查看訓練叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/view-clusters.md.txt)
  - [瞭解如何管理訓練叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/manage-cluster.md.txt)
