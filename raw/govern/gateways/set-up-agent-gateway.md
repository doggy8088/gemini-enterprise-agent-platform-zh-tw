To centralize access control and secure connectivity across your agentic
workflows, you can set up an Agent Gateway resource for governed
client access or governed agent outbound access.

Before you set up a gateway, review the conceptual basics and core
components in the [Agent Gateway
overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview).

## Required permissions

The following permissions are required to create and manage
Agent Gateways. You can get these permissions either
with [custom roles](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt) or by using other
[predefined roles](https://docs.cloud.google.com/iam/docs/roles-overview.md.txt#predefined).

#### Required permissions

- `agentregistry.agents.list`
- `agentregistry.endpoints.list`
- `agentregistry.mcpServers.list`
- `compute.networkAttachments.create`
- `compute.networkAttachments.delete`
- `compute.networkAttachments.get`
- `compute.networkAttachments.list`
- `compute.networkAttachments.update`
- `compute.regionOperations.get`
- `compute.regions.list`
- `modelarmor.templates.list`
- `networksecurity.authzPolicies.create`
- `networksecurity.authzPolicies.delete`
- `networksecurity.authzPolicies.get`
- `networksecurity.authzPolicies.list`
- `networksecurity.operations.get`
- `networkservices.agentConnectivityTemplates.create`
- `networkservices.agentConnectivityTemplates.delete`
- `networkservices.agentConnectivityTemplates.get`
- `networkservices.agentConnectivityTemplates.list`
- `networkservices.agentConnectivityTemplates.update`
- `networkservices.agentGateways.create`
- `networkservices.agentGateways.createPolicyBinding`
- `networkservices.agentGateways.delete`
- `networkservices.agentGateways.deletePolicyBinding`
- `networkservices.agentGateways.get`
- `networkservices.agentGateways.list`
- `networkservices.agentGateways.searchPolicyBindings`
- `networkservices.agentGateways.update`
- `networkservices.agentGateways.updatePolicyBinding`
- `networkservices.agentGateways.use`
- `networkservices.authzExtensions.create`
- `networkservices.authzExtensions.delete`
- `networkservices.authzExtensions.get`
- `networkservices.authzExtensions.list`
- `networkservices.authzExtensions.update`
- `networkservices.authzExtensions.use`
- `networkservices.operations.get`
- `certificatemanager.trustconfigs.create`
- `certificatemanager.trustconfigs.get`
- `certificatemanager.trustconfigs.list`
- `certificatemanager.trustconfigs.use`

> [!NOTE]
> **Note:** Because Workforce Identity Federation is in Preview, it has limited support for Agent Platform and Agent Gateway. If you encounter loading, creation, or import errors in Google Cloud console or gcloud CLI, access the service using a standard Google Account managed through Cloud Identity or Google Workspace.

## Required APIs

Enable the following minimum required APIs in the Google Cloud project
where you deploy Agent Gateway:

- **Compute Engine API (`compute.googleapis.com`):** Provides core networking infrastructure, subnets, routing, and Private Service Connect (PSC) network attachments.
- **Network Security API (`networksecurity.googleapis.com`):** Creates and enforces authorization policies (`authzPolicies`) for gateway traffic.
- **Network Services API (`networkservices.googleapis.com`):** Manages Agent Gateway resources (`agentGateways`), connectivity templates (`agentConnectivityTemplates`), and authorization extensions (`authzExtensions`).
- **Identity and Access Management API (`iam.googleapis.com`):** Manages service accounts and IAM Unified Access Policies (UAPs) for agent identities.
- **Identity-Aware Proxy API (`iap.googleapis.com`):** Authorizes requests that pass through the gateway by evaluating IAM Unified Access Policies.
- **Agent Registry API (`agentregistry.googleapis.com`):** Registers and manages agents, MCP servers, and tool endpoints governed by the gateway.

To enable the minimum required APIs, run the following command:

```
gcloud services enable \
    compute.googleapis.com \
    networksecurity.googleapis.com \
    networkservices.googleapis.com \
    iam.googleapis.com \
    iap.googleapis.com \
    agentregistry.googleapis.com \
    --project=PROJECT_ID
```

Replace `PROJECT_ID` with the project ID where you deploy
Agent Gateway.

Depending on the features, observability tools, and agent runtimes that you use
with Agent Gateway, you might also need to enable optional APIs:

#### Optional APIs by feature

- **Private VPC connectivity and TLS:**
  - **Cloud DNS API (`dns.googleapis.com`):** Required only if you configure [VPC connectivity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt) with Cloud DNS peering for private domain resolution.
  - **Certificate Manager API (`certificatemanager.googleapis.com`):** Required only if you configure [custom TLS trust anchors](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt#tls-certificate-requirements) (`TrustConfig`) when connecting to private backends that use private CAs or self-signed certificates.
- **AI safety and content filtering:**
  - **Model Armor API (`modelarmor.googleapis.com`):** Required only if you enable [Model Armor guardrails](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor.md.txt) to inspect and filter prompt injection, toxic content, and sensitive data.
- **Observability and auditing:**
  - **Cloud Logging API (`logging.googleapis.com`):** Captures gateway access logs, security audit logs, and dry-run policy evaluation events.
  - **Cloud Monitoring API (`monitoring.googleapis.com`):** Tracks gateway health, latency, throughput, and error rates, and configures operational alerts.
  - **Observability API (`observability.googleapis.com`):** Provides unified observability and operational dashboards for agent and gateway activity.
  - **Telemetry API (`telemetry.googleapis.com`):** Collects and streams runtime telemetry and performance metrics across platform components.
  - **Cloud Trace API (`cloudtrace.googleapis.com`):** Provides distributed tracing to inspect multi-hop requests across agents and backends.
- **Agent runtimes and semantic governance:**
  - **Agent Platform API (`aiplatform.googleapis.com`):** Required in projects that host Agent Runtime agents or use [Semantic governance policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt).
  - **Discovery Engine API (`discoveryengine.googleapis.com`):** Required in projects that host Gemini Enterprise apps and agents.
  - **Agent Identity API (`agentidentity.googleapis.com`):** Required only if you manage outbound credentials with [Agent Identity auth manager](https://docs.cloud.google.com/iam/docs/auth-manager-overview.md.txt) or view Agent Identity auth providers in the Google Cloud console.

## Plan your Agent Gateway deployment

Use this section to plan your Agent Gateway deployment and
understand governance architecture requirements. You can revisit these steps as
you register new destinations, add new access control policies, or deploy more
agents.

### Choose your deployment mode

Agent Gateway supports two deployment modes:

- **Client-to-Agent (Agent Gateway for governed
  client access)**: Secures communications from clients to your agents running on Google Cloud.
- **Agent-to-Anywhere (Agent Gateway for governed agent
  outbound access)**: Secures communications from your agents to external targets, public APIs, and MCP servers.

### Select your runtime, project, and region of deployment

Agent Gateway governs traffic from agents running on
Gemini Enterprise and Runtime.

- **Agent Runtime**: Agent Gateway supports both
  Agent-to-Anywhere and Client-to-Agent modes. In Agent-to-Anywhere mode, agents
  can be either in the same project as the gateway or in a different one. In
  Client-to-Agent mode, agents must be in the same project as the gateway. In
  either mode, agents must be in the same region as the gateway.

- **Gemini Enterprise** : Agent Gateway supports
  only Agent-to-Anywhere (egress) mode. Apps can bind to a gateway in the same
  project or in a different project, provided the gateway is deployed in the
  region that corresponds to the app's location. For cross-project setup steps
  and validation, see [Connect Gemini Enterprise to a
  cross-project
  Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy#cross-project-integration).

To govern agents across Gemini Enterprise and
Runtime, you can use a single Agent Gateway
instance. Alternatively, you can also deploy independent
Agent Gateway instances for Gemini Enterprise and
Runtime.

#### Sample deployment patterns

Here are some sample deployment patterns for your consideration:

Cross-project governance for Runtime agents

:   In this deployment pattern, you deploy an Agent Gateway for
    governed agent outbound access (Agent-to-Anywhere) in a dedicated governance
    project. Runtime agents are deployed in separate projects in
    the same region as the gateway and can belong to any folder within your
    organization.

    To set up a cross-project Agent Gateway for governed agent
    outbound access, you configure the following resources:

    In the **central governance project**:

    - Create the Agent Gateway. Ensure that the gateway is associated with an Agent Registry instance.
    - Register cross-project agents along with any tools, servers, or endpoints with the Agent Registry attached to the gateway.
    - Grant cross-project IAM permissions to the Runtime service agent of each project where the agents are based so that agents in these projects can bind to the gateway in the governance project. For an example, see [Route
      Runtime traffic through
      Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy).
    - Configure IAP policies, Principal Access Boundaries, and SPIFFE-compatible workload identities to govern and secure egress traffic to authorized endpoints.
    - Create any Model Armor templates you want to use for egress.
    - If you want to [egress to a VPC
      network](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity), you can create the PSC network attachment, custom TLS trust anchors (`tlsConfig`) for private CAs, and DNS peering configuration in the governance project.

    In the **Agent Runtime projects**:

    - Deploy the agents and bind them to the central gateway in the governance project.

    For cross-project governance with Gemini Enterprise apps, see
    [Connect Gemini Enterprise to a cross-project
    Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy#cross-project-integration).

Shared governance for Gemini Enterprise and Runtime agents

:   In this deployment pattern, all traffic from
    Gemini Enterprise apps and Runtime agents routes
    through a single Agent Gateway.

    Here is a sample deployment:

    - The Gemini Enterprise app is deployed as a `global` deployment.
    - Runtime agents are deployed within a single region (`us-central1`) that [corresponds to the Gemini Enterprise
      deployment](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy#plan-ge-agw).
    - The Agent Gateway is deployed in the same region (`us-central1`).
    - The `us-central1` Agent Registry instance is associated with the Agent Gateway. You must register your agents and destinations in this Agent Registry instance.

Independent governance for Gemini Enterprise and Runtime agents

:   In this deployment pattern, each region has a dedicated
    Agent Gateway to monitor and govern agent traffic, ensuring
    regional isolation:

    - The Gemini Enterprise app is deployed in `global`, `us`, or `eu`.
    - Runtime agents are deployed in each region where needed.
    - Agent Gateway instances are deployed in each region where agents and apps are located.
    - You must register your agents and destinations in the regional Agent Registry instance associated with each gateway.

### Set up agent identity

Every agent governed by Agent Gateway requires its own unique
Agent Identity (a SPIFFE ID). Because IAM access policies depend
on this workload identity, traffic from unidentified agents is blocked by
default.

You can provision an Agent Identity when you deploy an agent in
Runtime or assign it to existing agent workloads. For detailed
instructions, see [Use Agent Identity with
Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity).

### Register your agents and destination resources

To enable secure communication, you must identify your
Agent Registry instance and register the resources that your
gateway governs.

1. Identify the regional Agent Registry instance to use. Each
   Agent Gateway is associated with a single regional registry
   (`//agentregistry.googleapis.com/projects/PROJECT_ID/locations/REGION`)
   in the same project and region where the gateway is deployed:

   - **Agent Runtime**: Reference the regional registry in the same project and region where the Agent Gateway is deployed. Register cross-project agents in the regional registry of the central governance project that hosts the gateway.
   - **Gemini Enterprise** : Reference the regional registry in the same project and region as the Agent Gateway (`us-central1` for `global` and `us` apps, or `europe-west1` for `eu` apps). For details, see [Plan your location and
     Agent Registry
     mappings](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy#plan-ge-agw).

   Ensure that the regional registry instance you associate with your
   Agent Gateway is the one where your agents, endpoints, and MCP
   servers are registered.
2. Register your agents with Agent Registry. If you haven't
   already created the agent, you must complete this step later. For
   instructions, see [Register agents](https://docs.cloud.google.com/agent-registry/register-agents.md.txt).

3. Recommended: Identify and register all tools, MCP servers, and API endpoints
   your agents will call (including [essential platform
   APIs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy)). Agent
   access to destinations always requires an
   IAM access policy that grants the
   `iap.resources.egressViaIAP` permission to the agent identity. We recommend
   registering destinations in Agent Registry because it lets
   you scope policies to specific resources and apply fine-grained tool
   controls. If destinations are not registered in
   Agent Registry, you must grant the
   `iap.resources.egressViaIAP` permission to the agent by configuring a policy
   for [unregistered
   endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap#unregistered-resources).
   Ensure that any registry-wide rule matches the regional
   Agent Registry instance configured for your
   Agent Gateway.

   Destinations in a different project than the gateway must be
   registered with the Agent Registry in the gateway project.
   Such destinations are only valid in Agent-to-Anywhere mode (for
   Runtime agents and Gemini Enterprise apps).

   For instructions, see the following guides:
   - [Register MCP servers](https://docs.cloud.google.com/agent-registry/register-mcp-servers.md.txt)
   - [Register endpoints](https://docs.cloud.google.com/agent-registry/register-endpoints.md.txt)

### Configure access control policies

Every Agent-to-Anywhere Agent Gateway requires an
attached authorization policy (`AuthzPolicy`). Without an attached authorization
policy, an Agent-to-Anywhere Agent Gateway adopts a default-deny
policy and blocks all outbound traffic.

Client-to-Agent Agent Gateway deployments don't adopt a
default-deny policy. For these gateways, attaching a `CONTENT_AUTHZ`
authorization policy, such as Model Armor or a semantic
governance policy, is optional, and inbound requests pass through if no
authorization policy is attached.

IAM (Agent-to-Anywhere mode only)

:   Configure an IAM UAP that assigns the
    `iap.resources.egressViaIAP` permission to your agent identity principal for
    each of the [destination
    resources](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap#destination-resources) or
    [unregistered
    endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap#unregistered-resources)
    that the agent calls. Note that Agent Gateway blocks all
    outbound traffic unless an IAM UAP
    explicitly authorizes agent access.

    You can [bind an IAM
    UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#bind-uap)
    at either of the following scopes:

    - **A project**: All Agent Gateway instances in the project enforce the policy.
    - **An Agent Gateway instance**: Only that specific Agent Gateway instance enforces the policy.

    To validate your configuration without blocking traffic, we recommend that
    you deploy IAP in dry-run mode initially. For instructions, see
    [Create IAM
    UAPs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap).

    > [!NOTE]
    > **Note:** Turn off enforcement for the **Disable binding access policy to
    > resource** (`constraints/iam.managed.disableAccessPolicyBindings`) managed organization policy constraint. By default, this boolean constraint is enabled for new organizations, and prevents you from binding an IAM UAP to a resource. For more information, see [Updating policies with boolean
    > rules](https://docs.cloud.google.com/organization-policy/apply-policies#boolean_constraints).

Model Armor

:   (Optional) If your deployment requires
    safeguarding against prompt injection attacks, jailbreaks, toxic content, or
    sensitive data leakage, you should plan your Model Armor
    guardrail integration and create templates with the safety filters you require.

    For more information, see the following documents:

    - [Configure Model Armor on a
      gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor)
    - [Delegate authorization using
      Service Extensions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization#configure-authz-ma)

Semantic governance policies

:   (Optional) You can opt to add natural language-based context-aware controls on
    your agents to enable protections against toxic combinations of tools.

    We recommend that you start by deploying Semantic governance policies in
    dry-run mode so that you can validate your configuration without blocking
    traffic. For details, see [Configure semantic governance
    policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance).

Custom authorization engines

:   (Optional) If you want to delegate authorization to custom authorization
    engines or third party systems by using Service Extensions, you
    should ensure that the custom authorization engines are available when
    deploying the gateway.

Model Armor, Semantic governance policies, and any other custom
authorization engines can be enabled either during initial
Agent Gateway setup or attached post-deployment as an incremental
security policy update.

## Configure Agent Gateway for governed agent outbound access (Agent-to-Anywhere)

When setting up Agent Gateway for governed agent outbound access
(Agent-to-Anywhere), you can configure how governed traffic reaches destination
endpoints and tools.
Depending on your networking and security requirements, choose between the
following deployment options:

- **Internet egress**: The gateway securely routes agent traffic to publicly
  accessible endpoints and APIs over the internet. To configure an
  Agent Gateway with Internet egress, you can use the
  instructions on this page.

- **VPC network egress** : The gateway routes agent traffic
  privately into a VPC network using
  Private Service Connect network attachments. You can choose to
  route either all traffic through the VPC network
  (`ALL_TRAFFIC`) or only traffic destined for private IP address ranges
  (`PRIVATE_RANGES_ONLY`).

  To configure an Agent Gateway with VPC egress,
  you must use the instructions at [Set up VPC
  connectivity for Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity).

  > [!NOTE]
  > **Note:** Setting up VPC egress is required if you want to enable VPC Service Controls perimeter enforcement for Agent Gateway deployments. VPC Service Controls are only supported for Agent Gateway deployments created after September 8, 2026 that use the agent connectivity template to configure VPC connectivity.

Use the following steps to create an Agent Gateway resource for
[Agent-to-Anywhere](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt#governed-access-paths)
communications.

### Google Cloud console

1. In the Google Cloud console, go to the **Agent Gateway** page.

   [Go to Gateways](https://console.cloud.google.com/agent-platform/gateways)
2. Click **Add gateway**.
3. Enter a **Name**.
4. From the **Region** list, select a region.
5. For **Deployment mode** , verify that **Google-managed** is selected.
6. The **Agent registry** field is automatically populated with the URI of the regional registry that matches your Agent Gateway region.
7. From the **Governed Access Path** list, select **Agent-to-Anywhere (egress)**.
8. In the **Access Authorization** section, choose how traffic is
   handled by IAP:

   - To deploy the gateway in a dry-run mode where the gateway permits all traffic through and only generates [audit logs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway.md.txt), select **Audit-only** (which sets `iamEnforcementMode: "DRY_RUN"` on the authorization extension). Your IAM policies are not enforced by IAP in dry-run mode. Once you gain confidence, you can disable dry-run mode to enforce IAM policies.
   - To block requests that don't have an explicit `Allow` IAM policy, select **Enforce policies** (which writes `iamEnforcementMode: "ENFORCED"` on the authorization extension when creating a gateway, or removes `iamEnforcementMode` when updating an existing gateway). This option is recommended for production environments.
   - For **Policy model** , select **Unified Access Policy**.

   > [!NOTE]
   > **Note:** We strongly recommend using Unified Access Policy for advanced, expressive, and fine-grained access control. To replace a legacy Allow policy on an existing gateway, navigate to the Policies UI and manually redefine your rules under the UAP tab. For more information, see [Create IAM agent
   > policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap).

9. Optional: In the **AI Security** section, configure additional security:

   1. To protect AI model interactions with Model Armor, turn on **Enable Model Armor**.
   2. Select a [template](https://docs.cloud.google.com/model-armor/manage-templates.md.txt) that applies to incoming requests to the gateway from the list.
   3. To use a different template for responses, clear **Use same template for
      requests and responses** and select a template from the list.

      > [!IMPORTANT]
      > **Important:** When you're using Model Armor, you must grant the Agent Gateway service account the permissions required to be able to use the Model Armor templates. For details, see [Delegate authorization to
      > Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization#configure-authz-ma).

10. Click **Add Gateway**.

### gcloud

You define Agent Gateways declaratively using YAML.

1. Define the resource and save the configuration to a YAML file. For this
   example, we use `my-agent-gateway-egress.yaml`.

   ```yaml
   name: AGENT_GATEWAY_NAME
   protocols:
     - MCP
   googleManaged:
     governedAccessPath: AGENT_TO_ANYWHERE
   registries:
     - AGENT_REGISTRY_PATH
   ```

   Replace the following:
   - `AGENT_GATEWAY_NAME`: The name of the Agent Gateway resource.
   - `AGENT_REGISTRY_PATH`: The path to the regional Agent Registry instance in the same project and region as the gateway, formatted as `//agentregistry.googleapis.com/projects/PROJECT_ID/locations/LOCATION`. For guidance, see [Plan your Agent Gateway
     deployment](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway#plan-agw).
2. Run the following command to create an Agent Gateway
   resource based on the YAML specification:

   ```
   gcloud network-services agent-gateways import AGENT_GATEWAY_NAME \
    --source="my-agent-gateway-egress.yaml" \
    --location=LOCATION
   ```

   Replace `LOCATION` with the location where you want
   to create the Agent Gateway resource. For example,
   `us-central1`.

   Note that for Gemini Enterprise, you must deploy
   Agent Gateway in a region that corresponds to your
   app's location. For the required location mappings, see [Route
   Gemini Enterprise traffic through
   Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy#plan-ge-agw).
3. Create and attach an authorization policy (`AuthzPolicy`) to enforce
   centralized access control and governance policies on traffic passing
   through the Agent Gateway. Without an authorization policy
   attached, an Agent-to-Anywhere Agent Gateway adopts a
   default-deny policy and blocks all outbound traffic. The following steps
   show you how to configure an authorization policy that uses
   IAP.

   1. Configure an authorization extension that points to IAP.
      Define the extension in a YAML file, such as
      `iap-request-authz-extension.yaml`. Use the sample values provided:

      ```yaml
      cat >iap-request-authz-extension.yaml <<EOF
      name: AUTHORIZATION_EXTENSION_NAME
      service: iap.googleapis.com
      failOpen: false
      timeout: 1s
      metadata:
        iapPolicyVersion: "V2"
      EOF
      ```

      If you want to deploy the extension in a dry run *audit-only* mode to
      test the authorization policy without enforcing it, you can specify the
      `iamEnforcementMode` field inside the `metadata` block. This lets you
      verify your policy and minimize the risk of disrupting traffic due to
      configuration errors:

      ```yaml
      cat >iap-request-authz-extension.yaml <<EOF
      name: AUTHORIZATION_EXTENSION_NAME
      service: iap.googleapis.com
      failOpen: false
      timeout: 1s
      metadata:
        iapPolicyVersion: "V2"
        iamEnforcementMode: "DRY_RUN"
      EOF
      ```

      Remove the `iamEnforcementMode: "DRY_RUN"` field from the `metadata` block
      when you're ready to start enforcing policies. For instructions on auditing
      dry-run violations across controls before enabling enforcement, see
      [Audit dry-run policy violations across
      controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/dry-run-report).

      > [!NOTE]
      > **Note:** We strongly recommend using UAP (`iapPolicyVersion: "V2"`) for advanced, expressive, and fine-grained access control. To replace a legacy Allow policy (`iapPolicyVersion:
      > "V1"`) on an existing gateway, navigate to the Policies UI and manually redefine your rules under the UAP tab. For more information, see [Create IAM agent
      > policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap).

   2. Import the YAML configuration file to an authorization extension.

      ```
      gcloud beta service-extensions authz-extensions import AUTHORIZATION_EXTENSION_NAME \
        --source=iap-request-authz-extension.yaml \
        --location=LOCATION
      ```

      Replace `AUTHORIZATION_EXTENSION_NAME` with the
      name of the authorization extension---for example,
      `my-iap-request-authz-ext`.
   3. Define an authorization policy in a YAML file, such as
      `iap-request-authz-policy.yaml`, to associate the extension with
      your gateway:

      ```yaml
      cat >iap-request-authz-policy.yaml <<EOF
      name: AUTHORIZATION_POLICY_NAME
      target:
        resources:
          - "projects/PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME"
      policyProfile: REQUEST_AUTHZ
      action: CUSTOM
      customProvider:
        authzExtension:
          resources:
            - "projects/PROJECT_ID/locations/LOCATION/authzExtensions/AUTHORIZATION_EXTENSION_NAME"
      EOF
      ```

      Replace the following:
      - `AUTHORIZATION_POLICY_NAME`: the name of the authorization policy---for example, `my-iap-request-authz-policy`
      - `PROJECT_ID`: the [project
        ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects#identifying_projects)
   4. Import the YAML configuration file to an authorization policy.

      ```
      gcloud network-security authz-policies import AUTHORIZATION_POLICY_NAME \
        --source=iap-request-authz-policy.yaml \
        --location=LOCATION
      ```
4. Optional: If you want to configure Model Armor guardrails to
   help protect your deployment against prompt injection attacks and sensitive
   data leaks, see [Delegate authorization to
   Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization#configure-authz-ma).

### Terraform

To provision an Agent Gateway for governed agent outbound
access (Agent-to-Anywhere) and its associated IAP authorization
extension and policy declaratively in a central governance project using the
`google` provider, complete the following steps.

> [!IMPORTANT]
> **Important:** Without a `google_network_security_authz_policy` resource, the gateway adopts a default-deny policy and blocks all outbound traffic.

1. Create the `google_network_services_agent_gateway` resource and associate
   your regional Agent Registry instance:

   ```terraform
   resource "google_network_services_agent_gateway" "egress_gateway" {
     project   = "PROJECT_ID"
     location  = "LOCATION"
     name      = "AGENT_GATEWAY_NAME"
     protocols = ["MCP"]

     google_managed {
       governed_access_path = "AGENT_TO_ANYWHERE"
     }

     registries = [
       "//agentregistry.googleapis.com/projects/PROJECT_ID/locations/LOCATION",
     ]
   }
   ```
2. Configure the IAP `google_network_services_authz_extension`
   and attach it to the gateway with a `google_network_security_authz_policy`:

   ```terraform
   resource "google_network_services_authz_extension" "iap_request_authz_ext" {
     project   = "PROJECT_ID"
     location  = "LOCATION"
     name      = "my-iap-request-authz-ext"
     service   = "iap.googleapis.com"
     timeout   = "1s"
     fail_open = false

     metadata = {
       iapPolicyVersion = "V2"
       # Uncomment the following line to deploy in dry-run (audit-only) mode:
       # iamEnforcementMode = "DRY_RUN"
     }
   }

   resource "google_network_security_authz_policy" "iap_request_authz_policy" {
     project        = "PROJECT_ID"
     location       = "LOCATION"
     name           = "my-iap-request-authz-policy"
     policy_profile = "REQUEST_AUTHZ"
     action         = "CUSTOM"

     target {
       resources = [
         google_network_services_agent_gateway.egress_gateway.id
       ]
     }

     custom_provider {
       authz_extension {
         resources = [
           google_network_services_authz_extension.iap_request_authz_ext.id
         ]
       }
     }
   }
   ```

1. After an Agent Gateway has been created, it serves as the
   primary connection point for routing agent traffic within your project and
   chosen region. You can now use this endpoint to establish secure, encrypted,
   and authenticated communication channels between agents and their
   destinations (tools, other agents, or other endpoints).

   Review the [Plan your Agent Gateway deployment](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt#plan-agw)
   section on this page again and make sure that your agents
   are registered with Agent Registry and that your
   agent has been granted the `iap.resources.egressViaIAP` permission for all
   the destinations it is attempting to connect to. If you encounter
   connectivity issues, see [Troubleshoot
   Agent Gateway
   connectivity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway).

Next, learn how to [deploy agents and route traffic through
Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway#route-traffic).

## Configure Agent Gateway for governed client access (Client-to-Agent)

This section shows you how to set up an Agent Gateway for
[Client-to-Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt#governed-access-paths)
communications.

Use the following steps to create an Agent Gateway resource.

### Google Cloud console

1. In the Google Cloud console, go to the **Agent Gateway** page.

   [Go to Gateways](https://console.cloud.google.com/agent-platform/gateways)
2. Click **Add gateway**.
3. Enter a **Name**.
4. From the **Region** list, select a region.
5. For **Deployment mode** , verify that **Google-managed** is selected.
6. Leave the **Agent registry** setting as is. The registry isn't used for ingress.
7. From the **Governed Access Path** list, select **Client-to-Agent (ingress)**.
8. Optional: In the **AI Security** section, configure
   additional security:

   1. To protect AI model interactions with Model Armor,
      turn on **Enable Model Armor**.

      > [!NOTE]
      > **Note:** If your Model Armor templates are in a different project from the gateway, you'll need to manually grant certain permissions to the Agent Gateway service account. For details, see [Delegate authorization to
      > Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization#configure-authz-ma).

   2. Select a [template](https://docs.cloud.google.com/model-armor/manage-templates.md.txt) that applies to
      incoming requests to the gateway from the list.

   3. To use a different template for responses, clear **Use same template for
      requests and responses** and select a template from the list.

9. Click **Add Gateway**.

### gcloud

You define Agent Gateways declaratively using YAML.

1. Define the resource and save the configuration to a YAML file. For this
   example, we use `my-agent-gateway-ingress.yaml`.

   ```yaml
   name: AGENT_GATEWAY_NAME
   protocols:
     - MCP
   googleManaged:
     governedAccessPath: CLIENT_TO_AGENT
   ```

   Replace <var translate="no">AGENT_GATEWAY_NAME</var> with a name for the
   Agent Gateway resource.
2. Run the following command to create an Agent Gateway resource based on the
   YAML specification:

   ```
   gcloud network-services agent-gateways import AGENT_GATEWAY_NAME \
    --source="my-agent-gateway-ingress.yaml" \
    --location=LOCATION
   ```

   Replace `LOCATION` with the location where you want
   to create the Agent Gateway resource. For example,
   `us-central1`.

### Terraform

To provision an Agent Gateway for governed client access
(Client-to-Agent) declaratively using the `google` provider:

```terraform
resource "google_network_services_agent_gateway" "ingress_gateway" {
  project   = "PROJECT_ID"
  location  = "LOCATION"
  name      = "AGENT_GATEWAY_NAME"
  protocols = ["MCP"]

  google_managed {
    governed_access_path = "CLIENT_TO_AGENT"
  }
}
```

After an Agent Gateway has been created, it serves as the primary
connection point for routing traffic to agents in your project and chosen
region.

Next, learn how to deploy agents and route traffic through Agent Gateway.

## Deploy agents and route traffic through Agent Gateway

To deploy a Agent Runtime agent that routes traffic through
Agent Gateway, see [Route traffic through
Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy).

To deploy a Gemini Enterprise agent that routes traffic through
Agent Gateway, see [Route Gemini Enterprise traffic
through Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy).

## Codelabs

For end-to-end demonstrations on how to set up and use
Agent Gateway, see the following codelabs:

- **[Govern agentic workloads with
  Agent Platform](https://codelabs.developers.google.com/cloudnet-agent-gateway)**: Learn how to deploy a governed ADK agent on Agent Runtime.
- **[Agent Gateway egress from Agent Runtime to
  Google Cloud MCP servers](https://codelabs.developers.google.com/agw-cuj-arun-egress-gmcp)**: Learn how to configure Agent Gateway in Agent-to-Anywhere mode to govern ADK agent calls to a Google Cloud MCP servers.
- **[Agent Gateway egress from Agent Runtime to external
  MCP servers](https://codelabs.developers.google.com/agw-cuj-arun-egress-emcp)**: Learn how to configure Agent Gateway in Agent-to-Anywhere mode to govern ADK agent calls to external MCP servers.
- **[Agent Gateway egress from Agent Runtime to VPC
  network](https://codelabs.developers.google.com/agw-cuj-arun-egress-vpc)**: Learn how to configure Agent Gateway in Agent-to-Anywhere mode to govern ADK agent calls to destinations in a VPC network.
- **[Agent Gateway governance for cross-project
  Agent Runtime
  agents](https://codelabs.developers.google.com/agw-multiproject)**: Learn how to configure Agent Gateway in Agent-to-Anywhere mode for governing cross-project Agent Runtime agents.
- **[Private Agent Gateway egress from
  Gemini Enterprise](https://codelabs.developers.google.com/agw-ge-custom-mcp-egress-vpc-registry)**: Learn how to set up private Agent Gateway egress governance for Gemini Enterprise.

## What's next

Guide

### [Route Agent Runtime traffic through Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy.md.txt)


Learn how to route Agent Runtime traffic through Agent Gateway for secure and governed connectivity.

Guide

### [Delegate authorization for Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization.md.txt)


Learn how to delegate authorization for Agent Gateway to IAP, Model Armor, or your own custom authorization service.

Guide

### [Manage Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/manage-agent-gateways.md.txt)


Learn how to view, update, disassociate, and delete Agent Gateway resources.

Guide

### [Monitor Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway.md.txt)


Learn how to monitor Agent Gateway.

Troubleshooting

### [Troubleshoot Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway.md.txt)


Learn how to troubleshoot Agent Gateway connectivity.

Guide

### [Route Gemini Enterprise traffic through Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy.md.txt)


Learn how to route Gemini Enterprise traffic through Agent Gateway.