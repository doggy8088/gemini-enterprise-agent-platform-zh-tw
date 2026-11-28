> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

The Gemini Deep Research Agent is a managed AI agent designed to plan,
execute, and synthesize complex, multi-step research workflows. Powered by
Gemini, the agent navigates diverse information landscapes including
the public web and private enterprise data to generate comprehensive,
cited reports that accelerate informed decision-making.

For more information on how to get started using Deep Research, see
[Use the Gemini Deep Research Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/use-deep-research.md.txt).

| Agent ID | `deep-research-preview-04-2026` ||
| Supported APIs | - Interactions API ||
| Supported inputs \& outputs | - Inputs: Text, PDF - Outputs: Text, Images ||
| Token limits | - Maximum input tokens: 1,048,576 - Maximum output tokens: 65,536 ||
| Capabilities | - Supported - [Grounding with Google Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search.md.txt) - [Web Grounding for Enterprise](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/web-grounding-enterprise.md.txt) - [Grounding with Agent Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-vertex-ai-search.md.txt) - [Grounding on remote MCP servers](https://ai.google.dev/gemini-api/docs/interactions/deep-research#mcp-servers) Preview feature - [Thought summaries](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) - [Implicit context caching](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) - [Citations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search.md.txt#inline-citations) - Not supported - [Structured output](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) - [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) - [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) - [Thinking level](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) - [Explicit context caching](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) - [Content Credentials (C2PA)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/content-credentials.md.txt) ||
| Consumption options | - Supported - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) - [Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt) - Not supported ||
| Consumption options |
|---|---|---|
| See [Consumption options](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) for more information. ||
| **Documents** | - Maximum number of files per prompt: 3,000 - Maximum number of pages per file: 3,000 - Maximum file size per file from Cloud Storage: 2 GiB minus 500 KiB - Maximum file size per file for direct local uploads in the console: 7 MiB inline (up to 50 MiB staged to Cloud Storage) - Maximum file size per file for Google Drive imports in the console: 7 MB (10 MB total) - Default resolution tokens: 560 - OCR for scanned PDFs: Not used by default - Supported MIME types: `application/pdf`, `text/plain` |
| See [Agent locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt) for more information. ||