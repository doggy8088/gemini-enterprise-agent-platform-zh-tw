---
title: "Secret Manager"
original_title: "Secret Manager"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/secret-manager"
lastmod: "2026-11-20T00:24:58+00:00"
---

您可以將 Secret Manager 的 Python 用戶端與 Agent Platform Pipelines 搭配使用，存取儲存在 Secret Manager 中的密鑰。

## 使用 Google Cloud 控制台建立密鑰

1. 在 Google Cloud 控制台中[啟用 Secret Manager API](https://console.cloud.google.com/apis/library/secretmanager.googleapis.com)。

2. 前往 Cloud 控制台中的「**Secret Manager**」頁面。

   [前往 Secret Manager 頁面](https://console.cloud.google.com/security/secret-manager)
3. 在 Secret Manager 頁面中，按一下「**建立密鑰**」。

4. 在「**建立密鑰**」頁面的「名稱」下方，輸入密鑰名稱（例如 \`universe-secret)。

5. 如要在建立初始密鑰時新增密鑰版本，請在「**密鑰值**」欄位中輸入密鑰的值（例如 `42`）。

6. 選擇您的區域。

7. 按一下「**建立密鑰**」按鈕。

## 使用以 Python 函式為基礎的元件建構及執行管線

以下範例元件會印出先前建立的密鑰。

1. 將 Secret Manager 權限授予執行管線的服務帳戶。詳情請參閱[為 Agent Platform Pipelines 設定 Google Cloud 專案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project.md.txt#service-account)中的「設定具有精細權限的服務帳戶」一節。

2. 使用 Kubeflow Pipelines SDK，建構只有一個工作的簡單管線。

   ```python
    from kfp import compiler
    from kfp import dsl

    # A simple component that prints a secret stored in Secret Manager
    # Be sure to specify "google-cloud-secret-manager" as one of packages_to_install
    @dsl.component(
        packages_to_install=['google-cloud-secret-manager']
    )
    def print_secret_op(project_id: str, secret_id: str, version_id: str) -> str:
        from google.cloud import secretmanager

        secret_client = secretmanager.SecretManagerServiceClient()
        secret_name = f'projects/{project_id}/secrets/{secret_id}/versions/{version_id}'
        response = secret_client.access_secret_version(request={"name": secret_name})
        payload = response.payload.data.decode("UTF-8")
        answer = "The secret is: {}".format(payload)
        print(answer)
        return answer

    # A simple pipeline that contains a single print_secret task
    @dsl.pipeline(
        name='secret-manager-demo-pipeline')
    def secret_manager_demo_pipeline(project_id: str, secret_id: str, version_id: str):
        print_secret_task = print_secret_op(project_id, secret_id, version_id)

    # Compile the pipeline
    compiler.Compiler().compile(pipeline_func=secret_manager_demo_pipeline,
                                package_path='secret_manager_demo_pipeline.yaml')
   ```
3. 使用 Vertex AI SDK 執行管線。

   ```python
    from google.cloud import aiplatform

    parameter_values = {
        "project_id": PROJECT_ID,
        "secret_id": SECRET_ID,
        "version_id": VERSION_ID
    }

    aiplatform.init(
        project=PROJECT_ID,
        location=REGION,
    )

    job = aiplatform.PipelineJob(
        display_name=f'test-secret-manager-pipeline',
        template_path='secret_manager_demo_pipeline.yaml',
        pipeline_root=PIPELINE_ROOT,
        enable_caching=False,
        parameter_values=parameter_values
    )

    job.submit(
        service_account=SERVICE_ACCOUNT
    )
   ```

   請替換下列項目：
   - <var translate="no">PROJECT_ID</var>：執行這個管線的 Google Cloud 專案。
   - <var translate="no">SECRET_ID</var>：先前步驟中建立的密鑰 ID（例如 `universe-secret`）。
   - <var translate="no">VERSION_ID</var>：密鑰的版本名稱。
   - <var translate="no">REGION</var>：執行這個管線的區域。
   - <var translate="no">PIPELINE_ROOT</var>：指定您的管線服務帳戶可以存取的 Cloud Storage URI。管線執行的成品會儲存在管線根目錄中。
   - <var translate="no">SERVICE_ACCOUNT</var>：您建立的服務帳戶的電子郵件地址，該服務帳戶具有 Secret Manager Accessor 權限。

在 `job.submit()` 函式的輸出中，您應該可以按一下連結，前往 Google Cloud 控制台查看管線執行情形。
