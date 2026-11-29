---
title: "訓練並部署模型"
original_title: "Train and Deploy Model"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/train-and-deploy-model"
lastmod: "2026-11-20T00:25:16+00:00"
---

在本教學的前幾個步驟中，您已準備好訓練資料，並建立了 Gemini Enterprise Agent Platform 用來訓練模型的指令碼。現在，您可以使用 Agent Platform SDK for Python 來建立 [`CustomTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomTrainingJob.md.txt)。

<br />

建立 `CustomTrainingJob` 時，您會在背景定義訓練管道。Gemini Enterprise Agent Platform 會使用訓練管道和 Python 訓練指令碼中的程式碼來訓練並建立您的模型。如需更多資訊，請參閱[建立訓練管道](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline.md.txt)。

## 定義您的訓練管道

若要建立訓練管道，請建立 `CustomTrainingJob` 物件。在下一個步驟中，您會使用 `CustomTrainingJob` 的 `run` 命令來建立並訓練模型。若要建立 `CustomTrainingJob`，請將下列參數傳遞給其建構函式：

- `display_name` - 您在為 Python 訓練指令碼定義命令引數時所建立的 `JOB_NAME` 變數。

- `script_path` - 您在本教學前面建立的 Python 訓練指令碼的路徑。

- `container_url` - 用來訓練模型的 Docker 容器映像檔的 URI。

- `requirements` - 指令碼的 Python 套件相依性清單。

- `model_serving_container_image_uri` - 為您的模型提供預測服務的 Docker 容器映像檔的 URI。這個容器可以是預先建置的映像檔，也可以是您自己的自訂映像檔。本教學使用預先建置的容器。

執行下列程式碼來建立您的訓練管道。[`CustomTrainingJob`](https://cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomTrainingJob) 方法會使用 `task.py` 檔案中的 Python 訓練指令碼來建構 [`CustomTrainingJob`](https://cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomTrainingJob)。

    job = aiplatform.CustomTrainingJob(
        display_name=JOB_NAME,
        script_path="task.py",
        container_uri="us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-8:latest",
        requirements=["google-cloud-bigquery>=2.20.0", "db-dtypes", "protobuf<3.20.0"],
        model_serving_container_image_uri="us-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-8:latest",
    )

## 建立並訓練您的模型

在上一個步驟中，您建立了一個名為 `job` 的 [`CustomTrainingJob`](https://cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomTrainingJob)。若要建立並訓練模型，請在您的 `CustomTrainingJob` 物件上呼叫 `run` 方法，並傳遞下列參數：

- `dataset` - 您在本教學中[稍早建立的表格資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/create-dataset#create-tabular-dataset)。這個參數可以是表格、圖片、影片或文字資料集。

- `model_display_name` - 模型的名稱。

- `bigquery_destination` - 指定您的 BigQuery 資料集位置的字串。

- `args` - 傳遞給 Python 訓練指令碼的命令列引數。

若要開始訓練您的資料並建立模型，請在筆記本中執行下列程式碼：

    MODEL_DISPLAY_NAME = "penguins_model_unique"

    # Start the training and create your model
    model = job.run(
        dataset=dataset,
        model_display_name=MODEL_DISPLAY_NAME,
        bigquery_destination=f"bq://{project_id}",
        args=CMDARGS,
    )

繼續下一個步驟之前，請確認 `job.run` 命令的輸出中出現下列文字，以驗證訓練已完成：

`CustomTrainingJob run completed`。

訓練工作完成後，您就可以部署模型。

## 部署您的模型

部署模型時，您也會建立一個用來進行預測的 `Endpoint` 資源。若要部署模型並建立端點，請在筆記本中執行下列程式碼：

    DEPLOYED_NAME = "penguins_deployed_unique"

    endpoint = model.deploy(deployed_model_display_name=DEPLOYED_NAME)

請等到模型部署完成後再繼續下一個步驟。模型部署完成後，輸出中會包含下列文字：`Endpoint model deployed`。

若要在 Google Cloud 控制台中查看部署狀態，請執行下列操作：

1. 在 Google Cloud 控制台中，前往「**Endpoints**」頁面。

   [前往 Endpoints](https://console.cloud.google.com/agent-platform/online-prediction/endpoints)
2. 監控「**Models**」下方的值。端點建立後、模型部署前，該值為 `0`。模型部署後，該值會更新為 `1`。

   以下顯示端點建立後、尚未部署模型時的狀態。

   ![尚未部署模型的端點。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/images/endpoint-without-model.png)

   以下顯示端點建立後、已部署模型時的狀態。

   ![尚未部署模型的端點。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/images/endpoint-with-model.png)
