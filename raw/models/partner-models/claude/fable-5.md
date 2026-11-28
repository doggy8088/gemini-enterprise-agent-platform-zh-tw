Anthropic's Claude Fable 5 on Google Cloud is optimized for autonomous knowledge work and coding,
handling long-running, complex, and asynchronous tasks.


> [!NOTE]
> **Advanced AI Safety Notice:** Anthropic's Claude Fable 5 on Google Cloud is within the scope of the [Advanced AI Safety Addendum](https://cloud.google.com/terms/advanced-ai-safety-addendum). All prompts and responses are stored for up to 30 days for the sole purpose of monitoring for potential abuse of relevant terms of service. See [Responsible AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt) and [Abuse Monitoring](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt#advanced_ai_safety) to learn more.

<br />

**Retirement Date:** Not sooner than June 8, 2027.

- **Long-running agents**: Run Anthropic's Claude Fable 5 on Google Cloud in an agent harness like Claude Code or Claude Managed Agents and it can work for days at a time: planning across stages, delegating to sub-agents, and checking its own work.
- **Coding**: Anthropic's Claude Fable 5 on Google Cloud is our most capable model for ambitious coding projects, including large migrations, complex implementations, and multi-day autonomous sessions. It can write its own tests to verify its work, implements designs with high fidelity, and uses vision to check outputs against goals.
- **Enterprise workflows**: Anthropic's Claude Fable 5 on Google Cloud handles complex, multi-stage knowledge work with minimal oversight, from deep research and analysis to finished deliverables. Teams can hand off large projects and review completed work rather than supervising every step.
- **Financial analysis**: Anthropic's Claude Fable 5 on Google Cloud brings deeper reasoning and best-in-class vision to financial workflows, reading dense filings, charts, and tables nested in PDFs at high fidelity. It supports investment research, earnings analysis, credit and risk review, and compliance workflows.
- **Vision**: Anthropic's Claude Fable 5 on Google Cloud understands diagrams, charts, and tables nested in files and PDFs, improving document-heavy work in finance, legal, analytics, and architecture. It also uses vision to verify its own work, checking outputs against the original design or goal.
- **Computer use**: Anthropic's Claude Fable 5 on Google Cloud is our most capable computer use model, pairing improved vision with deep reasoning for multi-step tasks that span multiple applications and require planning and judgment, including verifying and testing the same applications it creates.


[Try in Agent Studio](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5)


[View model card in Model Garden](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5)

| Model ID | `claude-fable-5` ||
| Launch stage | GA ||
| Supported inputs \& outputs | - Inputs: Text, Image, PDF - Outputs: Text ||
| Token limits | - Maximum input tokens: 1,000,000 - Maximum output tokens: 128,000 ||
| Capabilities | - Supported - [Computer use](https://docs.anthropic.com/en/docs/build-with-claude/computer-use) - [Web search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/web-search.md.txt) - [Batch predictions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/batch.md.txt) - [Prompt caching](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/prompt-caching.md.txt) - [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#tool_use_function_calling) - [Count tokens](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/count-tokens.md.txt) - Not supported ||
| Usage types | - Supported - [Shared Model Lineage Quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/quotas.md.txt) - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) - Not supported ||
| Technical specifications |
| Technical specifications |
| Technical specifications |
|---|---|---|
| Images | - **Limitation and specifications:** See [Vision](https://docs.anthropic.com/en/docs/build-with-claude/vision) in Anthropic's documentation |
| Documents | - **Limitation and specifications:** See [PDF support](https://docs.anthropic.com/en/docs/build-with-claude/pdf-support) in Anthropic's documentation |
| Model availability (Includes fixed quota \& Provisioned Throughput) | - United States - `us (US multi-region)` - Europe - `eu (Europe multi-region)` - Global - `global endpoint` |
| ML processing | - United States - `Multi-region` - Europe - `Multi-region` - Asia Pacific - `asia-southeast1` |

## Enable Anthropic's Claude Fable 5 on Google Cloud in your project

Follow these steps to enable Anthropic's Claude Fable 5 on Google Cloud in your project:

- Consent to the [Advanced AI Safety Addendum](https://cloud.google.com/terms/advanced-ai-safety-addendum) in Model Garden (required once per project). See [Abuse Monitoring](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt#advanced-ai-safety) to learn more.
- For online terms customers, click 'enable' on the [Model Garden
  model card](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5) to:
  - Answer relevant company and use case questions in Model Garden.
  - Accept Anthropic and Marketplace terms of service in Cloud Marketplace.
- For Private Offer customers:
  - [Accept the Private Offer in Cloud Marketplace](https://docs.cloud.google.com/marketplace/docs/offers/accepting-private-offer.md.txt) (required once per Billing Account).
  - Enable the model location using the `enableModel` API
- As required by Section F of Anthropic's [Service Specific Terms](https://www.anthropic.com/legal/service-specific-terms), enable prompt-response sharing with Anthropic for each model location. See [Request-Response Logging and Sharing](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/request-response-logging.md.txt#share-requests-responses-with-maas-partners) to learn more.