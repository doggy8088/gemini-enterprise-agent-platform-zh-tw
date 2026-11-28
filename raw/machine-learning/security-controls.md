Gemini Enterprise Agent Platform implements Google Cloud security controls to help secure your
models and training data. Some security controls aren't supported by
Generative AI features in Gemini Enterprise Agent Platform. The following table lists the
security controls available for Gemini Enterprise Agent Platform machine learning features.

|   | [Data residency (at-rest)^1^](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/security-controls.md.txt#drz1) | [Customer-managed encryption keys (CMEK)](https://docs.cloud.google.com/kms/docs/cmek.md.txt) | [VPC Service Controls (VPC-SC)](https://docs.cloud.google.com/vpc-service-controls/docs/overview.md.txt) | [Access Transparency (AXT)](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/overview.md.txt) |
|---|---|---|---|---|
| Gemini Enterprise Agent Platform | ✔ | ✔ | ✔ | ✔ |
| RAG Engine |   |   | ✔ |   |
| Vector Search | ✔ |   | ✔ |   |

^1^Vertex AI Feature Store and Vertex Data Labeling on Gemini Enterprise Agent Platform don't meet data-at-rest commitments.

Learn more about Data residency by expanding [General Service Terms](https://cloud.google.com/terms/service-terms#panel0-1) and reading **1. Data
Location**.

## Learn more

- Learn more about [Generative AI security controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt).