Gemini Enterprise Agent Platform implements Google Cloud security controls to help secure your
models and training data.

> [!NOTE]
> **Note:** Security controls are not supported for preview models.

The following table lists the security controls available for Generative AI features:

|   | [Data residency (at rest)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt) | [Customer-managed encryption keys (CMEK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt) | [VPC Service Controls (VPC-SC)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt) | [Access Transparency (AXT)](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/overview.md.txt) |
| **Gemini 4 Neon** |||||
|---|---|---|---|---|
| Online prediction | Yes | Yes | Yes | Yes |
| Batch inference | Yes | Yes | Yes | Yes |
| Context caching | Yes | No | Yes | Yes |
| Online prediction | Yes | Yes | Yes | Yes |
| Batch inference | Yes | Yes | Yes | Yes |
| Context caching | Yes | No | Yes | Yes |
| Online prediction | Yes | Yes | Yes | Yes |
| Batch inference | Yes | Yes | Yes | Yes |
| Context caching | Yes | No | Yes | Yes |
| Online prediction | Yes | Yes | Yes | Yes |
| Batch inference | Yes | Yes | Yes | Yes |
| Context caching | Yes | No | Yes | Yes |
| Online prediction | Yes | Yes | Yes | Yes |
| Batch inference | Yes | Yes | Yes | Yes |
| Context caching | Yes | No | Yes | Yes |
| Online prediction | Yes | Yes | Yes | Yes |
| Batch inference | Yes | Yes | Yes | Yes |
| Context caching | Yes | No | Yes | Yes |
| Online prediction | Yes | Yes | Yes | Yes |
| Batch inference | Yes | Yes | Yes | Yes |
| Context caching | Yes | No | Yes | Yes |
| Online prediction | Yes | Yes | Yes | Yes |
| Online prediction | Yes | Yes | Yes | Yes |
| Context caching | Yes | Yes | Yes | Yes |
| Online prediction | Yes | Yes | Yes | Yes |
| Batch inference | Yes | Yes | Yes | No |
| Tuning | Yes | Yes | Yes | No |
| Context caching | Yes | Yes | Yes | Yes |
| Online prediction | No | No | Yes | Yes |
| Online prediction | Yes | Yes | Yes | Yes |
| Batch inference | Yes | Yes | Yes | No |
| Context caching | Yes | Yes | Yes | Yes |
| Online prediction | Yes | Yes | Yes | Yes |
| Batch inference | Yes | Yes | Yes | No |
| Context caching | Yes | Yes | Yes | Yes |
| Online prediction | Yes | Yes | Yes | Yes |
| Batch inference | Yes | Yes | Yes | No |
| Context caching | Yes | Yes | Yes | Yes |
| Online prediction | Yes | Yes | Yes | Yes |
| Batch inference | Yes | No | Yes | No |
| Context caching | Yes | Yes | Yes | Yes |
| Online prediction | Yes | Yes | Yes | Yes |
| Batch inference | Yes | No | Yes | No |
| Context caching | Yes | Yes | Yes | Yes |
| Online prediction | Yes | Yes | Yes | Yes |
| Batch inference | Yes | No | Yes | No |
| Context caching | Yes | Yes | Yes | Yes |
| Online prediction | Yes | Yes | Yes | Yes |
| Batch inference | Yes | No | Yes | No |
| Context caching | Yes | Yes | Yes | Yes |
| Online prediction | Yes | Yes | Yes | Yes |
| Batch inference | Yes | Yes | Yes | No |
| Tuning | Yes | Yes | Yes | No |
| Context caching | Yes | Yes | Yes | Yes |
| Online prediction | Yes | Yes | Yes | Yes |
| Batch inference | Yes | Yes | Yes | No |
| Context caching | Yes | Yes | Yes | Yes |
| Online prediction | Yes | Yes | Yes | Yes |
| Batch inference | Yes | No | Yes | No |
| Tuning | Yes | Yes | Yes | No |
| Context caching | Yes | Yes | Yes | Yes |
| RAG Engine | No | Yes | Yes | No |
| Grounding with Google Search and Grounding with Google Maps | No | No | No | No |
| Online prediction | Yes | Yes | Yes | Yes |
| Batch inference | Yes | No | Yes | No |
| Online prediction | Yes | Yes | Yes | Yes |
| Batch inference | Yes | No | Yes | No |
| Tuning | Yes | Yes | Yes | No |
| Context caching | Yes | Yes | Yes | Yes |
| RAG Engine | No | Yes | Yes | No |
| Grounding with Google Search and Grounding with Google Maps | No | No | No | No |
| Online prediction | Yes | Yes | Yes | Yes |
| Batch inference | Yes | No | Yes | No |
| Tuning | Yes | Yes | Yes | No |
| Context caching | Yes | Yes | Yes | Yes |
| RAG Engine | No | Yes | Yes | No |
| Grounding with Google Search and Grounding with Google Maps | No | No | No | No |
| Online prediction | Yes | No | Yes | Yes |
| Online prediction | Yes | Yes | Yes | Yes |
| Deferred model calls | No | No | Yes | Yes |
| Online prediction | No | No | Yes | No |
| Online prediction | Yes | Yes | Yes | Yes |
| Batch prediction | Yes | Yes | Yes | Yes |
| Tuning | Yes | Yes | Yes | Yes |
| Online prediction | Yes | Yes | Yes | Yes |
| Batch prediction | Yes | Yes | Yes | Yes |
| Tuning | Yes | Yes | Yes | Yes |
| RAG Engine | No | Yes | Yes | No |
| Online prediction | Yes | No | No | Yes |
| Online prediction | Yes | Yes | Yes | Yes |
| Online prediction | Yes | Yes | Yes | Yes |


Prompt logging for Partner and Open Models (MaaS) is turned off by default and adheres to the
[Agent Platform Zero Data Retention](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention.md.txt)
policy.

<br />

## Deferred tier controls

The [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) queues turns and persists
their state on the `global` endpoint. In addition to the controls in the
preceding table, the following controls apply to deferred model calls:

- **Supported**: Cloud Audit Logs and FedRAMP High.
- **VPC-SC restriction** : External `mcp_server` tools aren't allowed inside a VPC-SC perimeter.
- **Not supported** : Stateless zero data retention (ZDR), DoD IL5, and ITAR. Deferred execution requires `store=true`, so setting `store=false` or enforcing the `constraints/vertexai.disableAPIStorage` organization policy fails with HTTP `400` (`"code": "invalid_request"`).