This page provides an overview of the support [Access Transparency](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/overview.md.txt)
provides for Agent Platform.

## Overview

Access Transparency provides you with logs that capture the actions Google
personnel take when accessing your content.

[Cloud Audit Logs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/audit-logging.md.txt) show when members of your
organization access content in your Google Cloud projects. Similarly,
Access Transparency provides
[logs](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/reading-logs.md.txt) of the actions
taken by Google personnel.

You can
[enable Access Transparency](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/enable.md.txt)
for a Google Cloud project, if the project resides in an organization.

## Supported services

Access Transparency supports the following Gemini Enterprise Agent Platform services:

- [Gemini Enterprise Agent Platform Colab Enterprise](https://docs.cloud.google.com/colab/docs/introduction.md.txt)
- [Generative AI on Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models.md.txt)
- [AutoML training on Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/automl-training-overview.md.txt)
- [Gemini Enterprise Agent Platform custom training](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview.md.txt)
- [Agent Platform Feature Store](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore.md.txt)
- [Model Monitoring on Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview.md.txt)
- [Gemini Enterprise Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt)
- [Gemini Enterprise Agent Platform Inference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions.md.txt)
- [Vector Search on Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview.md.txt)
- [Vertex AI TensorBoard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-introduction.md.txt)
- [Gemini Enterprise Agent Platform Workbench instances](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/introduction.md.txt)
- [Vertex Explainable AI](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai)
- [Gemini Enterprise Agent Platform ML Metadata](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/introduction.md.txt)
- [Agent Platform Vizier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/vizier/overview.md.txt)
- [Agent Runtime on Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime.md.txt)
- [Gemini Enterprise Agent Platform model tuning](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt)

## Limitations of Access Transparency in Agent Platform

All access to your data in Gemini Enterprise Agent Platform by Google personnel is logged,
except for the following scenarios:

- [Scenarios where Access Transparency logs are excluded in all supported
  Google Cloud services](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/exclusions)
- Using [custom containers](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container.md.txt) to serve [online inference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt) or [batch inference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-predictions.md.txt) requests from custom-trained models
- Using [Vertex Explainable AI](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview.md.txt) with [custom containers](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container.md.txt)
- Using AutoML forecasting-related resources such as forecasting datasets and forecasting models.
- Using the following components:
  - [Agent Platform Vizier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/vizier/overview.md.txt)
  - [RAG Engine on Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt)
  - [Agent Retrieval on Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/overview.md.txt)

## What's next

- Learn about the [content of Access Transparency logs](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/reading-logs.md.txt).
- Learn [when you would use Access Transparency](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/overview.md.txt#when-to-use).