Build, deploy, and manage AI agents that use reasoning and tools to perform complex enterprise tasks, such as automating workflows, discovering information across multiple systems, and generating content. Gemini Enterprise Agent Platform provides an end-to-end environment for the entire agent lifecycle, including low-code and code-first development tools; a managed runtime; and integrated services for security, governance, and observability.


[Go to Agent Platform](https://console.cloud.google.com/agent-platform/overview)
[Build an agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/quickstart.md.txt)

## Choose your development path

Depending on your technical requirements and expertise, you can build agents using the following primary paths:

- **[Agent Studio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio.md.txt) (Low-code):** A
  collaborative, visual workspace for discovering models, engineering prompts,
  and building agents without writing code. Ideal for rapid prototyping and
  business-centric agents.

- **[Managed Agents API on Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents.md.txt) (Managed
  code):** A config-driven, REST-first API for building autonomous agents
  inside a fully managed sandbox environment for actions. Create and manage agent configurations and
  sandbox environments with mounted sources, such as skills and artifacts, by
  using the **Agents API** , and interact directly with your deployed agents at
  runtime by using the **Interactions API**.

- **[Agent Development Kit (ADK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/quickstart-adk.md.txt) (Custom code):**
  A powerful framework for developers to build complex, multi-agent
  orchestrations with granular control over logic, tools, and environment
  simulation.

## Platform architecture

Agent Platform provides an integrated suite of tools and services to support the end-to-end agent lifecycle across four key pillars:

- **[Build](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build.md.txt)**: Create agents using low-code Studio or the code-first ADK. Access over 200 foundation models in Model Garden.
- **[Scale](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale.md.txt)**: Deploy agents to a fully managed runtime with integrated session management and long-term Agent Platform Memory Bank.
- **[Govern](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern.md.txt)**: Secure agents with unique identity, centralize tool access in the Registry, and enforce policies using Agent Gateway.
- **[Optimize](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation.md.txt)**: Improve quality with Gen AI evaluation and gain deep visibility with Cloud Observability and Topology.

### Build

The Build pillar provides foundation models and tool connectivity (including
Model Garden, ADK, and MCP). Key components include:

- **[Agent Studio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio.md.txt):** Provides a low-code development environment for agent creation.
- **[Agent Garden](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/agent-garden.md.txt):** Provides a library of prebuilt agent samples that accelerate agent development for common AI patterns and use cases.
- **[CodeMender](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt):** Provides an autonomous AI code security agent that finds, verifies, and generates patches for vulnerabilities in your codebase.
- **[Gemini Deep Research Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/use-deep-research.md.txt):** Provides an autonomous research agent that plans, executes, and synthesizes multi-step research reports.
- **[ADK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/adk.md.txt):** Is used for code-first development of complex agents and orchestration logic.
- **[Model Garden](https://console.cloud.google.com/agent-platform/model-garden):** Is a library of over 200 foundation models from Google, partners, and open source communities for discovery and experimentation.

### Scale

The Scale pillar provides managed runtimes, serverless efficiency, and long-term
memory for deploying and running agents. Key components include:

#### Agent Runtime

[Agent Runtime on Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime.md.txt) is a fully managed runtime environment
(Agent Runtime) for hosting, deploying, and scaling agents
built with ADK or other tools.

#### Sessions

[Agent Platform Sessions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions.md.txt) are used to
maintain the history of interactions between a user and an agent over the course
of a single conversation. A session provides the context for an ongoing
interaction and is a source for generating long-term memory.

#### Agent Platform Memory Bank

[Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank.md.txt) provides agents with long-term memory by extracting, storing,
and retrieving personalized information about a user across multiple sessions,
enabling personalization and cross-session continuity.

### Govern

The Govern pillar provides comprehensive tools to manage Agent Identities
(IAM), Agent Gateway, and Model Armor. Key components include:

#### AI application

An [App Hub](https://docs.cloud.google.com/app-hub/docs/overview.md.txt) application logically groups the services and workloads that deliver a business function. AI applications extend this concept with specialized features like function calling, proactive planning, and choreographed agent meshes. Agents are automatically mapped to these applications upon deployment.

#### Agent Registry

Once your agents are deployed to Agent Platform, they are automatically registered with the [Agent Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-registry.md.txt). During deployment, you can link agents to an existing AI application or automatically create a new one.

The registry provides a queryable, centralized store for all your own, Google, and third-party agents and MCP servers. It captures critical metadata, including versions, frameworks (like ADK), and capabilities such as MCP tool names and annotations.

Query the registry for endpoints and configure managed OAuth 2.0 connections for user-delegated authentication using [Agent Identity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt). The underlying [Agent Identity Auth Manager](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt#agent-auth-manager) handles the complexity of OAuth and refresh token management, allowing agents to securely invoke tools on behalf of users without requiring developers to manage sensitive credentials.

#### Agent Identity

When deploying agents, agents must be configured with [Agent Identity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt)---a unique, SPIFFE-formatted ID that serves as a granular alternative to shared service accounts. Supported directly in IAM, it allows administrators to assign specific permissions (such as to Cloud Storage buckets or BigQuery datasets) directly to the agent. This identity also works with [Agent Identity Auth Manager](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt#agent-auth-manager) for user-delegated tool access, providing a clear audit trail. Agent Gateway uses this identity to enforce fine-grained access control across all agent interactions.

#### Agent Gateway

Agent traffic is managed by the
[Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt),
a fully managed networking component that governs all traffic from an agent. It
acts as the runtime enforcement point, intercepting calls to tools or other
agents to enforce access control policies and support Model Armor inspection of
tool calls and responses. See the [Agent Gateway ISV ecosystem](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agw-partners.md.txt).

#### Application Design Center

[App Design Center](https://docs.cloud.google.com/application-design-center/docs/overview.md.txt)
helps you design and provision secure infrastructure templates for AI
applications. It ensures that dependent services---such as the
Agent Gateway, Model Armor security policies, and
IAM configurations---are correctly instantiated within your
environment. App Design Center simplifies ensuring governance
policies are enforced from the moment an agent is deployed. You can copy and
customize the following Google-provided templates:

- [Simple Agent Platform](https://docs.cloud.google.com/application-design-center/docs/simple-agent-platform.md.txt).
- [Agent Platform with governance](https://docs.cloud.google.com/application-design-center/docs/agent-platform-with-governance.md.txt).

### Optimize

The Optimize pillar provides forensic observability and evaluation tools to improve
agent performance and quality. Key components include:

#### Cloud Observability

The [Cloud Observability suite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/overview.md.txt) (Cloud Trace, Cloud Logging, Cloud Monitoring, and Topology) collects information from your agent by default when you deploy
using ADK, providing deep visibility into agent performance and behavior. It
uses Open Telemetry protocols to collect traces (execution paths), logs (events
and errors), and metrics (latency, token usage) from
Agent Platform, Agent Gateway, and Model Armor. This unified telemetry
lets you debug failures, monitor costs, trace the full path of an agent's
reasoning, and view your application topology.

#### Evaluation

The [Gen AI evaluation service](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation.md.txt)
lets you conduct online evaluations of agent quality using Auto SxS.

## Common use cases

Agents can be applied to a wide variety of enterprise scenarios:

- **Customer Support:** Automate responses to common inquiries and resolve tickets by integrating agents with your knowledge base and ticketing systems.
- **Information Discovery:** Enable users to search across fragmented internal systems (like Drive, Jira, and Slack) using natural language to find experts or project status.
- **Business Operations:** Automate repetitive tasks such as scheduling meetings, preparing daily briefings, or processing expense reports.
- **Sales \& Marketing:** Draft personalized outreach, summarize campaign performance, or research prospects using real-time enterprise data.
- **Software Development:** Assist developers in debugging code, navigating complex repositories, or troubleshooting infrastructure issues.

## Admin surfaces

The Agent Platform is the central console for platform and security
administrators to govern the entire agent lifecycle. Gemini
Enterprise Admin manages and adds agents within a Gemini
Enterprise instance. It integrates with the Agent Registry and Agent Gateway.
The Google Workspace Admin Console governs interactions between
Gemini Enterprise agents and Google Workspace services and data.

### Agent Platform

- **[Agent Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-registry.md.txt)**: View, manage, version, register, and monitor agents.
- **[Agent Gateway Management](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt)**: Configure, manage, and monitor Agent Gateway instances.
- **[Policy Enforcement](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/overview.md.txt)**: Define and apply IAM and Model Armor policies.
- **[Observability](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/overview.md.txt)**: Monitor agent metrics, traces, and logs, and visualize agent dependencies and interactions.
- **[Identity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies.md.txt)**: Manage agent service accounts and permissions.
- **[Security](https://docs.cloud.google.com/gemini-enterprise-agent-platform/security-findings.md.txt)**: Integrate with Security Command Center for threat detection.
- **[Audit Logging](https://docs.cloud.google.com/gemini-enterprise-agent-platform/security-findings.md.txt#iam-audit)**: Track agent activities.
- **[Build](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build.md.txt)** , **[Scale](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale.md.txt)** , and **[Optimize](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation.md.txt)** workflows within Agent Platform.

### Gemini Enterprise Admin

- Manage Gemini Enterprise licenses and users.
- Manage Gemini Enterprise instances and data connectors.
- Attach to [Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt) to set up routing for Gemini Enterprise instances.
- Add agents and tools to the Gemini Enterprise instance from Agent and Tool Registry (also support existing paths for BYO-MCP and A2A agents).
- Manage Gemini Enterprise user permissions for agents.
- Enable observability (logs, metrics, traces) using Google Cloud tools for Gemini Enterprise agents.
- Direct to Agent Platform for policy enforcement and additional observability.

### Google Workspace Admin Console

- Enable or disable Gemini Enterprise service for Google Workspace users.
- Manage Google Workspace user permissions for accessing Gemini Enterprise agents.
- Enforce Google Workspace domain policies on agent data access.
- Google Workspace Audit Logging for agent interactions.
- Direct admins to Agent Platform for [Agent Gateway configuration](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt).
- Link to Agent Platform for [comprehensive agent governance](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern.md.txt).

## What's next

Overview

### [Build overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build.md.txt)


Learn how to build agents in Google Agent Platform.

Overview

### [Agent Development Kit](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/adk.md.txt)


Use the Agent Development Kit (ADK) to create, deploy, and orchestrate agentic architectures that range from simple tasks to complex workflows.

Guide

### [Deploy agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)


Learn the five ways to deploy an agent on Agent Platform Runtime based on your development needs.

Codelab

### [Codelab: Secure cross-cloud agentic AI applications](https://codelabs.developers.google.com/next26/aiinfra-learning-pod/screen1-securing-cross-cloud-agentic)


Learn how to secure your agentic applications in the Securing Cross-Cloud Agentic AI Applications codelab.

Overview

### [Policies overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/overview.md.txt)


Get an overview of policies in Google Agent Platform.

Guide

### [Evaluate your agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents.md.txt)


Create and deploy a basic agent and use the Gen AI evaluation service to evaluate the agent

Resource

### [Gemini Enterprise Agent Ready](https://g.dev/cloud/gear-docs-ai-ml)


Go from prototyping with Gemini to deploying secure, enterprise-grade agents with hands-on training and guidance from Google experts.