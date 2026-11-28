This page lists the supported locations for Google agents and agent
infrastructure features in Gemini Enterprise Agent Platform.

Supported locations for agent infrastructure features provide [data-at-rest residency](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt#data-at-rest) for your data (including agent source code, deployment packages, session history, memory bank entries, and metadata) in the selected location. When an agent invokes foundation models or generative AI services, ML processing support is governed by the [location and endpoint](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt) configured for that model.

For more information about regions and zones, see [Geography and regions](https://docs.cloud.google.com/docs/geography-and-regions.md.txt).

The following agent infrastructure features are supported in the zones, regions, and multi-regions listed in the table:

- [Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime.md.txt)
- [Sessions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions.md.txt)
- [Agent Platform Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank.md.txt)
- [Sandboxes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox.md.txt) ([Code Execution](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/code-execution-overview.md.txt), [shell execution](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/shell-sandbox-quickstart.md.txt), [Agent Platform Computer Use](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/computer-use.md.txt), and [custom container images](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/custom-containers.md.txt))
- [Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy.md.txt)

| Region | Location | Supported versions |
|---|---|---|
| `us-east1` | South Carolina | `v1` is supported for GA features. `v1beta1` is supported for Preview features. |
| `us-east4` | Northern Virginia | `v1` is supported for GA features. `v1beta1` is supported for Preview features. |
| `us-west1` | Oregon | `v1` is supported for GA features. `v1beta1` is supported for Preview features. |
| `us-central1` | Iowa | `v1` is supported for GA features. `v1beta1` is supported for Preview features. |
| `europe-west1` | Belgium | `v1` is supported for GA features. `v1beta1` is supported for Preview features. |
| `europe-west2` | London | `v1` is supported for GA features. `v1beta1` is supported for Preview features. |
| `europe-west3` | Frankfurt | `v1` is supported for GA features. `v1beta1` is supported for Preview features. |
| `europe-west4` | Netherlands | `v1` is supported for GA features. `v1beta1` is supported for Preview features. |
| `europe-west6` | Zurich | `v1` is supported for GA features. `v1beta1` is supported for Preview features. |
| `europe-west8` | Milan | `v1` is supported for GA features. `v1beta1` is supported for Preview features. |
| `europe-southwest1` | Madrid | `v1` is supported for GA features. `v1beta1` is supported for Preview features. |
| `asia-east1` | Taiwan | `v1` is supported for GA features. `v1beta1` is supported for Preview features. |
| `asia-east2†` | Hong Kong | `v1` is supported for GA features. `v1beta1` is supported for Preview features. |
| `asia-northeast1` | Tokyo | `v1` is supported for GA features. `v1beta1` is supported for Preview features. |
| `asia-northeast3†` | Seoul | `v1` is supported for GA features. `v1beta1` is supported for Preview features. |
| `asia-south1` | Mumbai | `v1` is supported for GA features. `v1beta1` is supported for Preview features. |
| `asia-southeast1` | Singapore | `v1` is supported for GA features. `v1beta1` is supported for Preview features. |
| `asia-southeast2\*†` | Jakarta | `v1` is supported for GA features. `v1beta1` is supported for Preview features. |
| `australia-southeast2\*` | Melbourne | `v1` is supported for GA features. `v1beta1` is supported for Preview features. |
| `me-west1` | Tel Aviv | `v1` is supported for GA features. `v1beta1` is supported for Preview features. |
| `northamerica-northeast1` | Montréal | `v1` is supported for GA features. `v1beta1` is supported for Preview features. |
| `northamerica-northeast2\*` | Toronto | `v1` is supported for GA features. `v1beta1` is supported for Preview features. |
| `southamerica-east1` | São Paulo | `v1` is supported for GA features. `v1beta1` is supported for Preview features. |

^\*^ Memory Bank is not supported in this region.

^†^ Agent Gateway is not supported in this region.

## Multi-regional and global endpoints

[Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank.md.txt),
[Sessions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions.md.txt),
[Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime.md.txt), and
[Code Execution](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/code-execution-overview.md.txt) support multi-regional
endpoints. Memory Bank and Sessions also support
global endpoints. For global requests, set your location to `global`. For
multi-regional requests, set your location to `us` or `eu`.

> [!NOTE]
> **Note:** You can't use CMEK if your Memory Bank or Sessions is configured to use the global endpoint. Cloud Key Management Service requires encryption keys to reside within a fixed geographic data residency boundary. Because the global region lacks a physical geographic boundary, it is barred from encrypting localized regional or multi-regional resources.

> [!NOTE]
> **Note:** You can't use CMEK if your Runtime is configured to use a multi-regional endpoint.

### Supported agents

Usage of the global endpoint is supported for the following Google agents.

- [CodeMender](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt) (Preview)
- [Gemini Deep Research Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/google/deep-research.md.txt) (Preview)