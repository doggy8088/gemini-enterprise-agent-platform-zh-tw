Agent Registry serves as the central hub for governance, discovery,
and search for your AI ecosystem within Gemini Enterprise Agent Platform. It provides a unified
catalog that lets you securely store, discover, and manage Model Context
Protocol (MCP) servers, tools, standalone skills (Preview), and AI agents across
your organization.

As you scale your AI workloads, consolidating these agents, MCP servers,
skills, and endpoints in Agent Registry helps you resolve common
challenges in AI deployments, such as fragmented tool access, isolated data, and
redundant implementations, while maintaining security and access controls.

## Learn more about Agent Registry

Explore the Agent Registry documentation to learn how to integrate and
govern your AI agentic components.

### Discover and get started

- **[Agent Registry overview](https://docs.cloud.google.com/agent-registry/overview.md.txt)**: Understand the core concepts, architecture, and benefits of the registry.
- **[Set up Agent Registry](https://docs.cloud.google.com/agent-registry/setup.md.txt)**: Enable the required API and configure IAM roles for your project.

### Register your agentic components

- **[Register agents](https://docs.cloud.google.com/agent-registry/register-agents.md.txt)**: Register agents automatically from supported runtimes or manually for custom deployments.
- **[Deploy and register cross-cloud
  agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/deploy-agents)
  (Limited Preview)** : Automatically register agent workloads and MCP servers running on Kubernetes clusters outside of Google Cloud using [Agent Gateway for
  cross-cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/overview).
- **[Register MCP servers](https://docs.cloud.google.com/agent-registry/register-mcp-servers.md.txt)**: Make remote MCP servers and tools discoverable to your orchestrators.
- **[Register endpoints](https://docs.cloud.google.com/agent-registry/register-endpoints.md.txt)**: Define target destinations to centrally govern the external APIs and services that your agents can connect to.
- **[Register skills](https://docs.cloud.google.com/agent-registry/register-skills.md.txt) (Preview)**: Centrally govern, version, and share executable capabilities across your organization's AI agents.

### Search and authenticate

- **[Search for agents, tools, and skills](https://docs.cloud.google.com/agent-registry/search-agents-and-tools.md.txt)**: Perform keyword, prefix, and semantic searches to find specific capabilities across your organization.
- **[Authenticate to tools and resources](https://docs.cloud.google.com/agent-registry/authenticate-toolsets.md.txt)**: Use the auth manager and bindings to securely authenticate agents to discovered tools.

### Compose and orchestrate agents

- **[Resolve endpoints and build orchestrators](https://docs.cloud.google.com/agent-registry/resolve-endpoints-and-build-orchestrators.md.txt)**: Resolve endpoints dynamically and build orchestrator agents using the Agent Development Kit (ADK).
- **[Register a custom ADK agent](https://docs.cloud.google.com/agent-registry/register-custom-adk-agents.md.txt)**: Expose and register custom ADK agents in Agent Registry.
- **[Use registered A2A agents in Agent Studio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/design-agents.md.txt)**: Select registered Agent2Agent (A2A) agents directly within Agent Studio to design multi-agent applications.

### Govern registry resources declaratively with Terraform

- **[Register cross-project and custom agents](https://docs.cloud.google.com/agent-registry/manual-registration.md.txt#cross-project)** : Provision `google_agent_registry_service` resources across central and workload projects.
- **[Manage tool and auth provider bindings](https://docs.cloud.google.com/agent-registry/manage-bindings.md.txt#create)** : Connect source agents to downstream MCP servers, endpoints, and auth providers using `google_agent_registry_binding`.
- **[Configure IAM egress policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies.md.txt)** : Grant `roles/iap.egressor` access to registered agents, MCP servers, and endpoints using `google_iap_agent_registry_*` IAM resources.