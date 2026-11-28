You can define, apply, and manage policies that govern agent interactions.

By using the **Policies** page, you can do the following:

- [Use Identity and Access Management (IAM) policies to govern agentic communication](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap.md.txt).

- [Use Semantic governance policies to govern traffic between agents and MCP servers and other tools](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview.md.txt).

## Use IAM policies to govern agentic communication

You can create IAM Unified Access Policies (UAPs) that
Agent Gateway uses to more securely govern agentic communication
between your agents and destination resources, including other agents, MCP
servers, and endpoints. Agent Gateway uses Identity-Aware Proxy (IAP)
to enforce the policies.

For detailed information about IAM policies for
Agent Gateway, see [IAM UAPs
overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap).
To create an IAM UAP, see
[Create IAM UAPs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt).

## Use semantic governance policies

Semantic governance policies provide a natural language-based security and
compliance layer that helps ensure an AI agent's tool invocations align with
both user intent and organizational business constraints. While security
mechanisms like IAM are static, semantic governance policies
handle the non-deterministic nature of large language models (LLMs) by allowing
administrators to define security and business rules using natural language
constraints (NLC).

To learn more about semantic governance policies, see
[Semantic governance policies overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview.md.txt).
To configure semantic governance policies, see
[Configure semantic governance policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt).

## What's next

Codelab

### [Codelab: Secure cross-cloud agentic AI applications](https://codelabs.developers.google.com/next26/aiinfra-learning-pod/screen1-securing-cross-cloud-agentic)


Learn how to secure your agentic applications in the Securing Cross-Cloud Agentic AI Applications codelab.

Overview

### [Agent Gateway overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt)


Get an overview of Agent Gateway.

Guide

### [Security controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt)


Learn about security controls for Google Agent Platform.