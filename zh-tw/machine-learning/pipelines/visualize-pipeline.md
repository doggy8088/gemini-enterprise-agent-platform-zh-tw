---
title: "將管線視覺化"
original_title: "Visualize pipeline"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/visualize-pipeline"
lastmod: "2026-11-20T00:25:38+00:00"
---

> [!NOTE]
> 如要進一步瞭解，請在下列其中一個環境中執行「Build Pipelines that generate model metrics and visualizations, and compare pipeline runs」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/metrics_viz_run_compare_kfp.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fpipelines%2Fmetrics_viz_run_compare_kfp.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/pipelines/metrics_viz_run_compare_kfp.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/metrics_viz_run_compare_kfp.ipynb)

Agent Platform Pipelines 可讓您以無伺服器的方式，執行使用 Kubeflow Pipelines SDK 或 TensorFlow Extended 建立的機器學習 (ML) 管線。本文件說明如何使用 Agent Platform Pipelines 來視覺化、分析及比較管線執行。

如要進一步瞭解如何執行及排程管線，請參閱 [執行管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/run-pipeline.md.txt)指南。

## 使用 Google Cloud 控制台將管線執行視覺化

請依照下列指示，進一步瞭解如何使用 Google Cloud 控制台將管線執行視覺化。

1. 在 Google Cloud 控制台中開啟 Agent Platform Pipelines。

   [前往 Agent Platform Pipelines](https://console.cloud.google.com/agent-platform/pipelines?project=_)
2. 在「**選取最近的專案**」中，按一下專案圖塊。

3. 按一下要分析的管線執行的執行名稱。

   接著會顯示管線執行頁面，並顯示管線的執行階段圖表。管線摘要會顯示在「**管線執行分析**」窗格中。
   - 管線圖表會顯示管線中的工作流程步驟。
   - 管線摘要會顯示管線執行的基本資訊，以及這次管線執行所使用的參數。
4. 如要進一步瞭解管線步驟或成品，請按一下執行階段圖表中的步驟或成品。

   「**管線執行分析**」窗格會顯示這個管線步驟或成品的相關資訊。
   - 對於管線步驟，這些資訊包括執行詳細資料、傳遞給該步驟的輸入參數，以及該步驟傳遞給管線的所有輸出參數。

     如要進一步瞭解所選的管線步驟：
     - 按一下「**查看工作**」即可查看工作詳細資料。

       工作詳細資料頁面包含的資訊，例如用來執行此步驟的機器類型、此步驟執行的容器映像檔，以及此步驟使用的加密金鑰。
     - 按一下「**查看記錄**」即可查看這個管線步驟產生的記錄。

       接著會顯示記錄窗格。請使用記錄來協助偵錯管線的行為。
   - 對於成品，這些資訊包括成品的資料類型、成品儲存的位置，以及成品的指標。

     如要進一步瞭解所選的成品：
     - 按一下成品的「**URI**」，即可在 Cloud Storage 中開啟該位置。

     - 按一下「**在 ML Metadata 中開啟**」，即可在 Vertex ML Metadata 中查看成品的血緣關係。如需進一步瞭解管線成品血緣關係，請參閱 [追蹤管線成品的血緣關係](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/lineage.md.txt)。如果您剛開始使用 Vertex ML Metadata，請先閱讀 [Vertex ML Metadata 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/introduction.md.txt)。

## 使用 Google Cloud 控制台比較管線執行

請依照下列指示，在 Google Cloud 控制台中比較管線執行。

1. 在 Google Cloud 控制台中開啟 Agent Platform Pipelines。

   [前往 Agent Platform Pipelines](https://console.cloud.google.com/agent-platform/pipelines?project=_)
2. 勾選要比較的管線執行旁的核取方塊。

3. 在 Agent Platform Pipelines 選單列中，按一下「**比較**」。

   接著會顯示「**比較執行**」窗格。
4. 「**比較執行**」窗格會列出管線的參數與指標。

   這些資訊有助於您進行分析，例如分析不同超參數組合如何影響模型的指標。

## 後續步驟

- 請閱讀 [Agent Platform Pipelines 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt)，進一步瞭解如何協調 ML 工作流程。
- 瞭解如何 [建立機器學習管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline.md.txt)。
