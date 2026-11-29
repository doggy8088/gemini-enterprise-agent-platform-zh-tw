---
title: "教學課程"
original_title: "Tutorials"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials"
lastmod: "2026-11-20T00:24:58+00:00"
---

此處介紹的每個教學課程都會引導您完成特定的人工智慧 (AI) 工作流程，這些工作流程旨在呈現最常見的任務，並說明 Gemini Enterprise Agent Platform 的功能。請選擇最符合您的資料類型與 AI 任務的教學課程。完成教學課程後，您可以運用所學的模式來解決自己的 AI 問題。Gemini Enterprise Agent Platform 提供 Google Cloud 主控台教學課程，以及使用 Python SDK 的筆記本教學課程。您可以直接在 Colab 中開啟筆記本教學課程、將筆記本下載到您偏好的環境，或[在 Vertex AI Workbench 中開啟筆記本教學課程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials.md.txt#workbench).

## 訓練表格資料的分類模型

<br />

|---|---|
| ![表格分類訓練簡介](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/images/automl-tables.svg) | 從表格資料建立 Gemini Enterprise Agent Platform 資料集，然後使用 AutoML 訓練分類模型。將模型部署至端點並進行線上預測。 **Google Cloud 主控台**：您可以選擇提供 Google Cloud 主控台逐步操作說明的教學課程指南。 [在 cloud.google.com 上顯示](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-automl/overview.md.txt) \| [以互動格式在 Google Cloud 主控台中顯示](https://console.cloud.google.com/?walkthrough_id=vertex_tabular_part1) **筆記本**：您可以選擇以筆記本形式執行本教學課程。 [在 Colab 中執行](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/automl-tabular-classification.ipynb) \| [在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https:%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fautoml%2Fautoml-tabular-classification.ipynb) \| [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/automl-tabular-classification.ipynb) \| [在 Gemini Enterprise Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/notebooks/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/) |

<br />

## 訓練表格資料的迴歸模型

<br />

|---|---|
| ![表格迴歸訓練簡介](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/images/automl-tables.svg) | 從表格資料建立 Gemini Enterprise Agent Platform 資料集，然後使用 AutoML 訓練迴歸模型。將模型部署至端點並進行線上預測，或以批次格式進行預測。 **筆記本**：您可以選擇使用筆記本執行本教學課程並進行**線上預測**。 [在 Colab 中執行](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/sdk_automl_tabular_regression_online_bq.ipynb) \| [在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https:%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fautoml%2Fsdk_automl_tabular_regression_online_bq.ipynb) \| [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/sdk_automl_tabular_regression_online_bq.ipynb) \| [在 Gemini Enterprise Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/notebooks/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/) **筆記本**：您可以選擇使用筆記本執行本教學課程並進行**批次預測**。 [在 Colab 中執行](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/sdk_automl_tabular_regression_batch_bq.ipynb) \| [在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https:%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fautoml%2Fsdk_automl_tabular_regression_batch_bq.ipynb) \| [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/sdk_automl_tabular_regression_batch_bq.ipynb) \| [在 Gemini Enterprise Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/notebooks/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/) |

<br />

## 訓練表格資料的時間序列預測模型

<br />

|---|---|
| ![表格預測訓練簡介](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/images/automl-tables.svg) | 從表格資料建立 Gemini Enterprise Agent Platform 資料集，然後使用 AutoML 訓練預測模型。以批次格式進行預測。 **筆記本**：您可以選擇以筆記本形式執行本教學課程。 [在 Colab 中執行](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/sdk_automl_tabular_forecasting_batch.ipynb) \| [在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https:%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fautoml%2Fsdk_automl_tabular_forecasting_batch.ipynb) \| [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/sdk_automl_tabular_forecasting_batch.ipynb) \| [在 Gemini Enterprise Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/notebooks/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/) |

<br />

## 訓練影像資料的分類模型

<br />

|---|---|
| ![影像分類訓練簡介](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/images/automl-vision.svg) | 為影像資料建立 Gemini Enterprise Agent Platform 資料集，然後使用 AutoML 訓練分類模型。將模型部署至端點並進行線上預測。 **Google Cloud 主控台**：您可以選擇提供 Google Cloud 主控台逐步操作說明的教學課程指南。 [在 cloud.google.com 上顯示](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/overview.md.txt) |

<br />

## 如何在 Gemini Enterprise Agent Platform Workbench 中開啟筆記本


如要在 Vertex AI Workbench 執行個體中開啟筆記本教學課程，請執行下列操作：

1. 按一下[筆記本清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/jupyter-notebooks.md.txt)中的 **Vertex AI Workbench** 連結。該連結會開啟 Vertex AI Workbench 主控台。
2. 在 **Deploy to notebook** 畫面中，為新的 Vertex AI Workbench 執行個體輸入名稱，然後按一下 **Create**。
3. 在執行個體啟動後出現的 **Ready to open notebook** 對話方塊中，按一下 **Open**。
4. 在 **Confirm deployment to notebook server** 頁面上，選取 **Confirm**。
5. 執行筆記本之前，請選取 **Kernel \> Restart Kernel
   and Clear all Outputs**。

<br />

## 後續步驟

- 查看 [Gemini Enterprise Agent Platform 筆記本教學課程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/jupyter-notebooks.md.txt)的完整清單。
- 進一步瞭解[模型訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training-overview.md.txt)。