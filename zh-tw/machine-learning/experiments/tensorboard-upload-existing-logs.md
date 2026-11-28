---
title: "將現有記錄檔上傳至 TensorBoard"
original_title: "Tensorboard Upload Existing Logs"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-upload-existing-logs"
lastmod: "2026-11-20T00:25:24+00:00"
---

您可以將現有記錄檔上傳至您的 Vertex AI TensorBoard 執行個體，
這些記錄檔可能來自本機訓練、在 Gemini Enterprise Agent Platform 之外進行的訓練、
同事建立的記錄檔、範例記錄檔，或是使用其他
Vertex AI TensorBoard 執行個體建立的記錄檔。記錄檔可以在
多個 Vertex AI TensorBoard 執行個體之間共用。

Vertex AI TensorBoard 提供 Google Cloud CLI 與 Agent Platform SDK for Python
來上傳 TensorBoard 記錄檔。您可以從任何能連線至 Google Cloud 的
環境上傳記錄檔。

### Agent Platform SDK for Python

### 持續監控


如需持續監控，請在訓練開始時呼叫 `aiplatform.start_upload_tb_log`。
SDK 會開啟一個新的執行緒來進行上傳。這個執行緒會監控目錄中是否有
新資料，並將其上傳至您的 Vertex AI TensorBoard 實驗。
訓練完成後，呼叫 `end_upload_tb_log` 來結束上傳執行緒。


請注意，呼叫 `start_upload_tb_log()` 之後，即使擲出例外，您的執行緒仍會保持運作。
為了確保執行緒能關閉，請將 `start_upload_tb_log()` 之後、
`end_upload_tb_log()` 之前的程式碼放在
`try` 陳述式中，並在 `finally` 中呼叫 `end_upload_tb_log()`。

### Python

    from typing import Optional

    from google.cloud import aiplatform


    def upload_tensorboard_log_continuously_sample(
        tensorboard_experiment_name: str,
        logdir: str,
        tensorboard_id: str,
        project: str,
        location: str,
        experiment_display_name: Optional[str] = None,
        run_name_prefix: Optional[str] = None,
        description: Optional[str] = None,
    ) -> None:

        aiplatform.init(project=project, location=location)

        # Continuous monitoring
        aiplatform.start_upload_tb_log(
            tensorboard_id=tensorboard_id,
            tensorboard_experiment_name=tensorboard_experiment_name,
            logdir=logdir,
            experiment_display_name=experiment_display_name,
            run_name_prefix=run_name_prefix,
            description=description,
        )

        try:
            print("Insert your code here")
        finally:
            aiplatform.end_upload_tb_log()

- `tensorboard_experiment_name`：要上傳至其中的 TensorBoard 實驗名稱。
- `logdir`：要檢查 TensorBoard 記錄檔的目錄位置。
- `tensorboard_id`：[TensorBoard 執行個體 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup.md.txt#tensorboard_id)。若未設定，則使用 `aiplatform.init` 中的 `tensorboard_id`。
- `project`：. 您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面找到您的 Project ID。
- `location`：您的 TensorBoard 執行個體所在的位置。
- `experiment_display_name`：實驗的顯示名稱。
- `run_name_prefix`：若有提供，此次呼叫建立的所有執行，其名稱都會加上此前置字串。
- `description`：要指派給實驗的字串說明。

### 一次性記錄

### 上傳 TensorBoard 記錄檔


呼叫 `aiplatform.upload_tb_log` 即可一次性上傳 TensorBoard 記錄檔。
這會上傳 logdir 中的現有資料，然後立即傳回。

### Python

    from typing import Optional

    from google.cloud import aiplatform


    def upload_tensorboard_log_one_time_sample(
        tensorboard_experiment_name: str,
        logdir: str,
        tensorboard_id: str,
        project: str,
        location: str,
        experiment_display_name: Optional[str] = None,
        run_name_prefix: Optional[str] = None,
        description: Optional[str] = None,
        verbosity: Optional[int] = 1,
    ) -> None:

        aiplatform.init(project=project, location=location)

        # one time upload
        aiplatform.upload_tb_log(
            tensorboard_id=tensorboard_id,
            tensorboard_experiment_name=tensorboard_experiment_name,
            logdir=logdir,
            experiment_display_name=experiment_display_name,
            run_name_prefix=run_name_prefix,
            description=description,
        )

- `tensorboard_experiment_name`：TensorBoard 實驗的名稱。
- `logdir`：要檢查 TensorBoard 記錄檔的目錄位置。
- `tensorboard_id`：[TensorBoard 執行個體 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup.md.txt#tensorboard_id)。若未設定，則使用 `aiplatform.init` 中的 `tensorboard_id`。
- `project`：. 您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面找到這些 Project ID。
- `location`：您的 TensorBoard 執行個體所在的位置。
- `experiment_display_name`：實驗的顯示名稱。
- `run_name_prefix`：若有提供，此次呼叫建立的所有執行，其名稱都會加上此前置字串。
- `description`：要指派給實驗的字串說明。
- `verbosity`：統計資訊的詳細程度，為整數。支援的值：0 - 不列印上傳統計資訊。1 - 上傳資料時列印上傳統計資訊（預設）。

### 上傳分析記錄檔


呼叫 `aiplatform.upload_tb_log`，將 TensorBoard 分析記錄檔上傳至實驗。

### Python

    from typing import FrozenSet

    from google.cloud import aiplatform


    def upload_tensorboard_profile_logs_to_experiment_sample(
        experiment_name: str,
        logdir: str,
        project: str,
        location: str,
        run_name_prefix: str,
        allowed_plugins: FrozenSet[str] = ["profile"],
    ) -> None:

        aiplatform.init(project=project, location=location, experiment=experiment_name)

        # one time upload
        aiplatform.upload_tb_log(
            tensorboard_experiment_name=experiment_name,
            logdir=logdir,
            run_name_prefix=run_name_prefix,
            allowed_plugins=allowed_plugins,
        )

- `experiment_name`：TensorBoard 實驗的名稱。
- `logdir`：要檢查 TensorBoard 記錄檔的目錄位置。
- `project`：. 您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面找到這些 Project ID。
- `location`：您的 TensorBoard 執行個體所在的位置。
- `run_name_prefix`：對於分析資料，這是執行的前置字串。LOG_DIR 內的目錄格式應符合下列格式：
  - `/RUN_NAME_PREFIX/plugins/profile/YYYY_MM_DD_HH_SS/`
- `allowed_plugins`：允許的其他外掛程式清單。若要上傳分析資料，應包含 `"profile"`

### CLI

1. （選用）建立專用的虛擬環境，來安裝 Vertex AI TensorBoard 上傳工具 Python CLI。

   ```python
   python3 -m venv PATH/TO/VIRTUAL/ENVIRONMENT
   source PATH/TO/VIRTUAL/ENVIRONMENT/bin/activate
   ```
   - `PATH/TO/VIRTUAL/ENVIRONMENT`：您的專用虛擬環境。
2. 透過 Agent Platform SDK 安裝 Agent Platform TensorBoard 套件。

   ```python
   pip install -U pip
   pip install google-cloud-aiplatform[tensorboard]
   ```
3. 上傳 TensorBoard 記錄檔
   1. 時間序列與 Blob 資料

      ```python
      tb-gcp-uploader --tensorboard_resource_name \
      TENSORBOARD_RESOURCE_NAME \
      --logdir=LOG_DIR \
      --experiment_name=TB_EXPERIMENT_NAME --one_shot=True
      ```
   2. 分析資料

      ```python
      tb-gcp-uploader \
      --tensorboard_resource_name TENSORBOARD_RESOURCE_NAME \
      --logdir=LOG_DIR --experiment_name=TB_EXPERIMENT_NAME \
      --allowed_plugins="profile" --run_name_prefix=RUN_NAME_PREFIX \
      --one_shot=True
      ```
   - `TENSORBOARD_RESOURCE_NAME`：用於完整識別 Vertex AI TensorBoard 執行個體的 [TensorBoard 資源名稱](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup.md.txt#tensorboard_resource_name)。
   - `LOG_DIR`：事件記錄檔所在的位置，可位於本機檔案系統或 Cloud Storage
   - `TB_EXPERIMENT_NAME`：TensorBoard 實驗的名稱，例如 `test-experiment`。
   - `RUN_NAME_PREFIX`：對於分析資料，這是執行的前置字串。`LOG_DIR` 內的目錄格式應符合下列格式：
     - `/RUN_NAME_PREFIX/plugins/profile/YYYY_MM_DD_HH_SS/`

上傳工具 CLI 預設會無限期執行，監控 `LOG_DIR` 的變更，
並上傳新增的記錄檔。`--one_shot=True` 可停用此
行為。執行 `tb-gcp-uploader --help` 取得更多資訊。