> [!WARNING]
> **Preview**
>
>
> This feature is subject to the "Pre-GA Offerings Terms" in the General Service
> Terms section of the
> [Service Specific Terms](https://cloud.google.com/terms/service-terms#1)
> and the
> [Generative AI Service Specific Terms](https://cloud.google.com/terms/service-terms#20),
> as well as the
> [Additional Terms
> for Generative AI Preview Products](https://cloud.google.com/trustedtester/aitos?e=48754805).
>
>
> When you use this feature with AI Agents, the terms applicable to AI Agents in the Agreement apply.
>
>
> Pre-GA features are available "as is" and might have limited support. For more
> information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

> [!NOTE]
> **Note:** Semantic governance policy is a Generative AI Service that uses an LLM to implement natural language policies. LLMs are probabilistic and can make mistakes. Verdicts may not be accurate.

## Configure Semantic governance policies and the policy engine

This section covers the transition from infrastructure readiness to policy authoring.

### Prerequisites

Before you configure Semantic governance policies, complete the following steps.

#### Enable required APIs

Before you begin, enable the APIs required for Semantic governance policy and its networking
components:

```bash
gcloud services enable \
    aiplatform.googleapis.com \
    agentregistry.googleapis.com \
    networkservices.googleapis.com \
    networksecurity.googleapis.com \
    compute.googleapis.com \
    dns.googleapis.com \
    --project=PROJECT_ID
```

#### Grant IAM permissions to the Gemini Enterprise Agent Platform service account (Google-managed binding only)

If you use the [Google-managed binding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#google-managed) option during
provisioning, grant the Gemini Enterprise Agent Platform service account (P4SA) the roles it needs to
create the Private Service Connect (PSC) endpoint
(`roles/compute.networkAdmin`) and DNS record set (`roles/dns.admin`) in your
project. If you use the [Self-managed binding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#self-managed) option, you can
skip this step because you create those network resources yourself.

Create the service identity (idempotent) and grant the roles:

```bash
export PROJECT_NUM=$(gcloud projects describe PROJECT_ID --format="value(projectNumber)")

gcloud beta services identity create \
    --service=aiplatform.googleapis.com \
    --project=PROJECT_ID

gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="serviceAccount:service-${PROJECT_NUM}@gcp-sa-aiplatform.iam.gserviceaccount.com" \
    --role="roles/compute.networkAdmin"

gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="serviceAccount:service-${PROJECT_NUM}@gcp-sa-aiplatform.iam.gserviceaccount.com" \
    --role="roles/dns.admin"
```

The corresponding removal commands are in
[Remove the IAM bindings](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#remove-iam-bindings) under the cleanup section.

> [!NOTE]
> **Prerequisites:** This guide assumes you have already created an Agent Gateway, including the service identity and required IAM roles. For instructions, see [Set up Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt).

> [!NOTE]
> **Administrative quotas:** Semantic governance policy management operations---such as creating policies or enabling the policy engine---consume administrative quotas. For information about rate limits and how to view your quota in the Google Cloud console, see [Semantic governance policy quotas](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt#sgp-quotas).

#### Agent eligibility requirements

To appear in a Semantic governance policy's agent selector in the
Google Cloud console, an agent's reasoning engine must have been deployed with
**both** `identity_type=AGENT_IDENTITY` and `agent_gateway_config` set. If
either is missing, the Google Cloud console filters the agent out of the selector.
The API and `gcloud` return an explicit error instead.

To deploy an agent that meets these requirements, follow
[Route Agent Runtime traffic through Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy.md.txt).
Both fields are immutable on an existing reasoning engine, so an agent
deployed without them must be redeployed --- patching will not work.

To verify an existing agent is eligible, confirm that its reasoning engine's
`spec.effectiveIdentity` starts with `agents.global.`:

```bash
gcloud ai reasoning-engines describe REASONING_ENGINE_ID \
    --region=LOCATION \
    --project=PROJECT_ID \
    --format='value(spec.effectiveIdentity)' \
    | grep -q '^agents.global.' \
    && echo "Eligible" || echo "Not eligible"
```

#### (Optional) Govern agents across multiple projects

In a multi-project (hub-and-spoke) architecture, you can deploy a single
Agent Gateway and Semantic governance policy engine in a central
**management project** to govern Agent Runtime agents deployed across one or
more **member projects** in the same region (for more information about this
architecture, see
[Agent Gateway deployment patterns](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt#deployment-patterns)).
To configure cross-project governance, do the following:

1. **Configure a management boundary with `AGENT_MANAGEMENT`:** Configure a
   [cross-project management boundary](https://docs.cloud.google.com/agent-registry/boundaries-and-topology.md.txt)
   (`Boundary` and `CapabilityConfig` with the `AGENT_MANAGEMENT` capability)
   on your parent folder or organization in Resource Manager, designating your
   central governance project as the
   [management project](https://docs.cloud.google.com/agent-registry/boundaries-and-topology.md.txt#management-project)
   and your agent workload projects as
   [member projects](https://docs.cloud.google.com/agent-registry/boundaries-and-topology.md.txt#member-projects).
   This boundary configuration enables Agent Registry in the
   management project to automatically discover Agent Runtime agents across
   all member projects with their attested `RuntimeIdentity` (`principal://...`)
   intact.

2. **Grant cross-project gateway access:** In the management project, grant
   `networkservices.agentGateways.get` and `networkservices.operations.get`
   (for example, using the custom `ar_agw_cross_project_sa` role) to the
   Agent Runtime service agent of each member project, as described in
   [Route Agent Runtime traffic through Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy.md.txt#route-traffic).

3. **Bind member project agents to the central gateway:** Deploy each
   member project agent with `identity_type=AGENT_IDENTITY` and set
   `agent_to_anywhere_config.agent_gateway` to the Agent Gateway
   resource in the management project
   (`projects/MANAGEMENT_PROJECT_ID/locations/LOCATION/agentGateways/GATEWAY_NAME`).

4. **Provision the policy engine and create policies in the management project:**
   In the **management project**, complete the following sections on this page:

   - [Provision and enable the Semantic governance policy engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#provisioning-and-enablement)
   - [Connect the policy engine to Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#connect-policy-engine)
   - [Create a policy](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#create-a-policy)

   Because a Semantic governance policy engine evaluates only policies created
   in its own project, only policies defined in the management project apply to
   member project agents bound to the management project's
   Agent Gateway. You don't need to provision a separate policy
   engine or create policies in the member projects.

#### Supported model providers

Your agent must call its model through one of the
[supported model providers](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview.md.txt#supported-providers),
without streaming. Note the request path for each provider; the authorization
policy that you create in
[Connect the policy engine to Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#connect-policy-engine)
must match it.

### Supported locations

The Semantic governance policy engine and Semantic governance policies are supported in the following regional locations:

| Geography | Available regions | ML processing location |
|---|---|---|
| **Americas** | `us-central1`, `us-east1`, `us-east4`, `us-west1` | US multi-region |
| **Europe** | `europe-southwest1`, `europe-west1`, `europe-west4`, `europe-west8` | EU multi-region |

The policy engine runs in the region where you provision it. To evaluate tool
calls against your policies, the policy engine calls Gemini
models through a multi-region endpoint. As a result,
[ML processing](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt#ml-processing) for policy
evaluation stays within the multi-region that contains your selected region, but
might not stay within that specific region.

### Provisioning and enablement

Enable the Semantic governance policy engine. This provisions the necessary runtime environment.
Provisioning usually takes approximately 2 to 3 minutes to complete. However, when demand is high or the warmup pool is refilling, provisioning can take up to 20 minutes. Choose one of the
following options for provisioning:

- **[Google-managed binding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#google-managed):** Google creates the underlying network resources in your Google Cloud project and manages their lifecycle automatically.
- **[Self-managed binding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#self-managed):** You create and manage the necessary network resources (`network`, `subnetwork`, and `dnsZoneName`) directly in your Google Cloud project.

After you complete the provisioning, you must [connect the policy engine to
Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance#connect-policy-engine).

#### Google-managed binding

### REST

```bash
curl -X PATCH \
    "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/semanticGovernancePolicyEngine?updateMask=gatewayConfigs" \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    -d '{ "gatewayConfigs": {
        "GATEWAY_NAME": {
          "network": "NETWORK_NAME",
            "subnetwork": "SUBNETWORK_NAME",
            "dnsZoneName": "DNS_NAME" }
        }
      }'
```

### gcloud

```bash
gcloud beta ai semantic-governance-policy-engine update \
--location=LOCATION \
--project=PROJECT_ID \
--gateway-config="name='GATEWAY_NAME',network=NETWORK_NAME,subnetwork=SUBNETWORK_NAME,dns-zone-name=DNS_NAME"
```

> [!NOTE]
> **Note:** When you specify the `gatewayConfig` parameter, all subsequent updates must include existing gateways to keep and new gateways to add. Exclude gateways that you want to remove.

Replace the following:

- `GATEWAY_NAME` with a unique gateway name.
- `DNS_NAME` with the name of the private DNS zone to use.
- `PROJECT_ID` with your Google Cloud project ID (`projects/PROJECT_ID/global/networks/default`). If you use a custom network and subnet, replace the complete `network` and `subnetwork` resource paths accordingly.

> [!NOTE]
> Format for the network name is \`projects/PROJECT_ID/global/networks/NETWORK_NAME\`
> and format of the subnetwork name is \`projects/PROJECT_ID/regions/LOCATION/subnetworks/SUBNET_NAME\`

##### Retrieve the automatically generated DNS hostname

When you provision the engine with Google-managed binding, Google automatically
creates a Private Service Connect (PSC) endpoint and registers a DNS A-record
in your private DNS zone. The FQDN of this record serves as the
`SGP_DNS_HOSTNAME` and is populated in the `dnsRecord` output-only field of your
gateway configuration.

To retrieve the automatically generated DNS hostname:

### gcloud

Run the following command to describe the policy engine configuration:

```bash
gcloud beta ai semantic-governance-policy-engine describe \
    --location=LOCATION \
    --project=PROJECT_ID
```

### REST

Send a GET request to retrieve the engine resource:

```bash
curl "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/semanticGovernancePolicyEngine" \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)"
```

In the response, locate the `dnsRecord` field under
`gatewayConfigs.GATEWAY_NAME.dnsRecord`. Save this FQDN---you'll need it as the
`SGP_DNS_HOSTNAME` when you [connect the policy engine to
Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance#connect-policy-engine).

#### Self-managed binding

### REST

```bash
curl  -X PATCH "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/semanticGovernancePolicyEngine" \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    -d '{
      "name": "projects/PROJECT_ID/locations/LOCATION/semanticGovernancePolicyEngine"
    }'
```

### gcloud

```bash
gcloud beta ai semantic-governance-policy-engine update \
    --location=LOCATION \
    --project=PROJECT_ID
```

This command returns a long-running operation. You can poll the operation
status by replacing `OPERATION` with
the `name` value from the response:

```bash
curl "https://LOCATION-aiplatform.googleapis.com/v1beta1/OPERATION" \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json"
```

Alternatively, check the overall engine status until the `state` field returns
`ACTIVE`:

```bash
curl "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/semanticGovernancePolicyEngine" \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json"
```

> [!NOTE]
> **Provisioning requirement:** Wait until the `state` field returns `ACTIVE` before proceeding. Save the `pscServiceAttachment` value from the response --- you'll need it when you [configure the network](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#configuring-the-network).

#### Configuring the network (self-managed only)

After the policy engine is provisioned, configure the networking components
required for Agent Gateway to communicate with the policy engine.

While Google automatically creates the PSC endpoint in a Google-managed tenant
project for the Google-managed path, for the self-managed path, you must manually
create and manage the PSC endpoint in your own Google Cloud project.

**1. Provision VPC network and subnet**

In this step, you create a VPC network, a subnet, and a proxy-only subnet for
agentic traffic. The IP ranges shown (`10.11.12.0/24` and `10.11.13.0/24`) are
examples. You can use any RFC 1918 private range that fits your network design.

> [!NOTE]
> **Subnet requirements:** For the full list of subnet requirements (such as minimum `/28` subnet size and enabling Private Google Access), see [Create a Private Service Connect network attachment](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt#create-psc-attachment) in Configure VPC connectivity.

1. Create the VPC network:

   ```bash
   gcloud compute networks create NETWORK_NAME \
       --subnet-mode=auto \
       --project=PROJECT_ID
   ```

   Replace `NETWORK_NAME`
   with the name for your VPC network (for example, `agent-network`).
2. Create the subnet:

   ```bash
   gcloud compute networks subnets create SUBNET_NAME \
       --network=NETWORK_NAME \
       --region=LOCATION \
       --range=10.11.12.0/24 \
       --project=PROJECT_ID
   ```

   Replace `SUBNET_NAME`
   with the name for your subnet (for example, `agent-subnet`).
3. Create the proxy-only subnet (required for managed load balancers):

   ```bash
   gcloud compute networks subnets create PROXY_SUBNET_NAME \
       --network=NETWORK_NAME \
       --region=LOCATION \
       --range=10.11.13.0/24 \
       --purpose=REGIONAL_MANAGED_PROXY --role=ACTIVE \
       --project=PROJECT_ID
   ```

   Replace
   `PROXY_SUBNET_NAME`
   with the name for your proxy-only subnet (for example,
   `agent-proxy-subnet`).

**2. Provision private DNS zone**

Create a private DNS zone to allow Agent Gateway to resolve the
policy engine's hostname:

```bash
gcloud dns managed-zones create DNS_ZONE_NAME \
    --description="Private zone for my internal agentic VPC services" \
    --dns-name="internal.example.com." \
    --visibility=private \
    --networks=NETWORK_NAME \
    --project=PROJECT_ID
```

    Replace the following:

- `DNS_ZONE_NAME`: the name for your DNS zone (for example, `my-private-zone`).
- `internal.example.com.`: the DNS name for your zone, including the trailing dot.

**3. Create network attachment**

Create a network attachment to allow Agent Gateway to connect to
resources in your VPC. The connection preference must be set to
`ACCEPT_AUTOMATIC`.

```bash
gcloud compute network-attachments create NETWORK_ATTACHMENT_NAME \
    --region=LOCATION \
    --subnets=SUBNET_NAME \
    --connection-preference=ACCEPT_AUTOMATIC \
    --project=PROJECT_ID
```

    Replace the following:

- `NETWORK_ATTACHMENT_NAME`: the name for your network attachment (for example, `sgp-nw-attachment`).
- `SUBNET_NAME`: the subnet you created in step 1.

**4. Create static IP, PSC endpoint, and DNS record**

Reserve a static IP address, create a Private Service Connect (PSC)
endpoint pointing to the policy engine's service attachment, and create a DNS
record to make it reachable.

> [!NOTE]
> **Note (Self-managed binding only):** The `SGP_DNS_HOSTNAME` is a custom FQDN that you define.
> In this step, you create a private DNS A-record mapping this hostname to the static
> IP address of the PSC endpoint. This resolves the hostname to the policy engine's
> `pscServiceAttachment` over your private network. Ensure that the
> `SGP_DNS_HOSTNAME` value used in the next command matches the FQDN you
> define here.

```bash
# Reserve a static IP address
gcloud compute addresses create STATIC_IP_NAME \
    --region=LOCATION \
    --subnet=SUBNET_NAME \
    --purpose=GCE_ENDPOINT \
    --project=PROJECT_ID

# Capture the reserved IP address
IP=$(gcloud compute addresses describe STATIC_IP_NAME \
    --region=LOCATION \
    --project=PROJECT_ID \
    --format=value(address))

# Create the PSC endpoint
gcloud compute forwarding-rules create PSC_ENDPOINT_NAME \
    --region=LOCATION \
    --network=NETWORK_NAME \
    --address=STATIC_IP_NAME \
    --target-service-attachment=PSC_SERVICE_ATTACHMENT \
    --project=PROJECT_ID

# Create a DNS A record for the policy engine
gcloud dns record-sets create SGP_DNS_HOSTNAME \
    --zone=DNS_ZONE_NAME \
    --type=A \
    --ttl=300 \
    --rrdatas=$IP \
    --project=PROJECT_ID
```

Replace the following:

- `STATIC_IP_NAME`: the name for your reserved IP address (for example, `sgp-psc-ip`).
- `PSC_ENDPOINT_NAME`: the name for your PSC endpoint (for example, `sgp-psc-endpoint`).
- `PSC_SERVICE_ATTACHMENT`: the `pscServiceAttachment` value saved from the provisioning response.
- `SGP_DNS_HOSTNAME`: a hostname under your private DNS zone, in the format `LOCATION.DNS_ZONE_SUFFIX`, where `DNS_ZONE_SUFFIX` is the DNS name you specified when creating your private DNS zone. For example, if your location is `us-west1` and your DNS zone suffix is `internal.example.com`, use `us-west1.internal.example.com`.

**5. Configure VPC connectivity on Agent Gateway**

After creating the network resources, you must register the network attachment
and DNS peering on your Agent Gateway so that it can reach the
policy engine over the private network.

For detailed instructions, see
[Configure VPC connectivity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt#configure-vpc-connectivity)
in the Agent Gateway setup guide. At a minimum, you must:

- Register the **network attachment** created in step 3 with your Agent Gateway egress configuration.
- Register **DNS peering** so the gateway can resolve the private DNS hostname created in step 4.

> [!CAUTION]
> **Caution:** Without this step, the Agent Gateway cannot resolve the policy engine's private DNS hostname. Agent sessions will fail with `FAILED_PRECONDITION` errors.

#### Connect the policy engine to Agent Gateway

After the network is configured, you must create an authorization
extension and an authorization policy so that Agent Gateway can
forward traffic to the policy engine for evaluation.

1. **Create the authorization extension** : Create an authorization extension
   that points to the policy engine's DNS hostname. Use the same
   `SGP_DNS_HOSTNAME` that you
   created a DNS record for in
   [Configuring the network](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#configuring-the-network) (step 4). This is the
   mechanism by which Agent Gateway sends traffic to the policy
   engine for evaluation.

   ### gcloud

   Define the extension configuration in a YAML file (`authz-ext.yaml`) and import it:

   ```yaml
   name: AUTHZ_EXTENSION_NAME
   service: SGP_DNS_HOSTNAME
   authority: SGP_DNS_HOSTNAME
   failOpen: false
   loadBalancingScheme: LOAD_BALANCING_SCHEME_UNSPECIFIED
   ```

   ```bash
   gcloud service-extensions authz-extensions import AUTHZ_EXTENSION_NAME \
       --source=authz-ext.yaml \
       --location=LOCATION \
       --project=PROJECT_ID
   ```

   ### REST

   ```bash
   curl -X POST \
       "https://networkservices.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/authzExtensions?authzExtensionId=AUTHZ_EXTENSION_NAME" \
       -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
       -H "Content-Type: application/json" \
       -d '{
         "service": "SGP_DNS_HOSTNAME",
         "authority": "SGP_DNS_HOSTNAME",
         "failOpen": false,
         "loadBalancingScheme": "LOAD_BALANCING_SCHEME_UNSPECIFIED"
       }'
   ```

   Replace
   `SGP_DNS_HOSTNAME` with the
   DNS hostname for which you created an A record in
   [Configuring the network](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#configuring-the-network) (step 4).

   This command returns a long-running operation. Wait for the operation to
   complete before proceeding.
2. **Create the authorization policy**: Create an authorization policy that
   binds the extension to your Agent Gateway. This tells
   Agent Gateway to send traffic through the policy engine for
   evaluation.

   > [!NOTE]
   > **Important:** The `httpRules` must include a [CEL expression](https://cloud.google.com/service-extensions/docs/cel-matcher-language-reference) to exclude gRPC traffic. Without this exclusion, the policy engine intercepts gRPC calls (such as Cloud Resource Manager) and causes agent startup failures.

   > [!WARNING]
   > **Important:** The `when` condition sends only model-inference requests to the policy engine. The example matches every [supported model provider](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview.md.txt#supported-providers). You can remove the paths for providers that your agents don't use. Don't broaden the condition: other traffic, such as MCP tool calls, isn't evaluated but still adds latency. The condition uses `contains()` because `request.path` includes the query string, so a path match with `endsWith()` would miss requests that have query parameters. Streaming paths such as `:streamGenerateContent` and `:streamRawPredict` don't match the condition, so they aren't sent to the policy engine.

   ### gcloud

   Define the authorization policy configuration in a YAML file (`authz-policy.yaml`) and import it:

   ```yaml
   name: AUTHZ_POLICY_NAME
   target:
     loadBalancingScheme: LOAD_BALANCING_SCHEME_UNSPECIFIED
     resources:
     - projects/PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME
   httpRules:
   - to:
       operations:
       - paths:
         - prefix: /
     when: "!request.headers['content-type'].startsWith('application/grpc') && (request.path.contains(':generateContent') || request.path.contains(':rawPredict') || request.path.contains('/v1/messages') || request.path.contains('/chat/completions'))"
   action: CUSTOM
   policyProfile: CONTENT_AUTHZ
   customProvider:
     authzExtension:
       resources:
       - projects/PROJECT_ID/locations/LOCATION/authzExtensions/AUTHZ_EXTENSION_NAME
   ```

   ```bash
   gcloud network-security authz-policies import AUTHZ_POLICY_NAME \
       --source=authz-policy.yaml \
       --location=LOCATION \
       --project=PROJECT_ID
   ```

   ### REST

   ```bash
   curl -X POST \
       "https://networksecurity.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/authzPolicies?authzPolicyId=AUTHZ_POLICY_NAME" \
       -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
       -H "Content-Type: application/json" \
       -d '{
         "target": {
           "loadBalancingScheme": "LOAD_BALANCING_SCHEME_UNSPECIFIED",
           "resources": ["projects/PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME"]
         },
         "httpRules": [{
           "to": {
             "operations": [{"paths": [{"prefix": "/"}]}]
           },
           "when": "!request.headers['"'"'content-type'"'"'].startsWith('"'"'application/grpc'"'"') && (request.path.contains('"'"':generateContent'"'"') || request.path.contains('"'"':rawPredict'"'"') || request.path.contains('"'"'/v1/messages'"'"') || request.path.contains('"'"'/chat/completions'"'"'))"
         }],
         "action": "CUSTOM",
         "policyProfile": "CONTENT_AUTHZ",
         "customProvider": {
           "authzExtension": {
             "resources": ["projects/PROJECT_ID/locations/LOCATION/authzExtensions/AUTHZ_EXTENSION_NAME"]
           }
         }
       }'
   ```

   This command returns a long-running operation. Wait for the operation to
   complete before proceeding.

### Create a policy

Once the policy engine is active, you can define the technical and behavioral
guardrails for your agents.

> [!NOTE]
> **Best practice:** The LLM in the semantic governance policy engine can make mistakes. We recommend enabling **dry run mode** first before enforcing policies in production. This lets you observe the policy engine's verdicts in [Log Explorer](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#view-logs) and ensure that your natural language constraints behave as expected without blocking real actions. For instructions, see [Enabling dry run mode](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#enabling-dry-run-mode).

1. **Define the scope**: Determine if the policy applies to all actions taken by an agent or targets a specific tool.
2. **Author the constraints**: Provide your business rules in plain English.

> [!NOTE]
> **Note:** Semantic governance policy is a protection service for Gemini Enterprise Agent Platform. It provides a smart security and compliance layer designed to ensure that an AI agent's tool calls and skill invocations align with user intent and organizational business rules. Policies are Service Data. Because the policy engine may cite constraints or parameters in the rationale shown to the end user, don't include sensitive or confidential information in your constraints that you don't want to appear to end users.

> [!TIP]
> Tip: Before creating your first policy, ensure you've completed the network configuration described in \[Configure Semantic governance policies\](#configure-sgp). Otherwise, you can't apply policies to your agent gateway traffic.

### Console

1. In the Google Cloud console, navigate to the **Semantic governance policies** page.

   [Go to the Semantic governance policies page](https://console.cloud.google.com/agent-platform/policies/business-policies)
2. Click **+ Add Policy**.
3. In the **Add Policy** side panel, configure the following:
   - **Name**: Enter a unique ID for the policy. The name can contain only lowercase letters, numbers, and hyphens.
   - **Description**: (Optional) Enter a brief description of the policy's purpose.
   - **Agent selection** : Select the specific agent or all agents this rule applies to. If the picker is empty or an agent you expect is missing, see [Agent eligibility requirements](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#agent-eligibility).
   - **Access targets** :
     - To apply the constraint to every action, select the **Apply
       constraints to all tools** checkbox.
     - To target specific resources, select an **MCP Server** and the individual **Tools** from the drop-down menus.
   - **Constraints**: Enter your business rules in natural language (up to 5,000 characters).
   - **Denial message** : (Optional) Enter a message (up to 1,000 characters) to show users when this policy denies a request, in place of the policy rationale. In the REST API, this maps to `agentResponseCustomization.denialMessage` on the policy resource; with the Google Cloud CLI, use `--agent-response-denial-message` on `gcloud beta ai semantic-governance-policies create` or `gcloud beta ai semantic-governance-policies update` (see the **gcloud** tab below). See [Information exposure risk](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview.md.txt#natural-language-constraints-nlc) and [Denial messages with multiple policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#denial-messages-multiple-policies).
4. Click **Create**.

### gcloud

You can configure a constraint at **agent scope** (applies to all tools) or
**tool scope** using the
[`gcloud beta ai semantic-governance-policies create`](https://docs.cloud.google.com/sdk/gcloud/reference/beta/ai/semantic-governance-policies.md.txt)
command.

##### Find your agent ID

To create a policy, you need your agent's unique ID from the
[Agent Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-registry.md.txt).
List agents in your project to find the ID:

```bash
gcloud alpha agent-registry agents list \
    --project=PROJECT_ID \
    --location=LOCATION
```

The agent ID is the last segment of the `name` field (for example,
`agentregistry-00000000-0000-0000-abcd-012345678901`). Use this value for
the `AGENT_ID` segment of
the fully qualified agent name ---
`projects/PROJECT_ID/locations/LOCATION/agents/AGENT_ID` ---
that the following commands pass to `--agent`. In a
[cross-project management boundary](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#cross-project-governance), listing
agents on the management project returns auto-discovered agents from all
member projects with their resource names scoped to the management project.

Before running Semantic governance policy commands, set the regional API endpoint override:

```bash
gcloud config set api_endpoint_overrides/aiplatform \
    https://LOCATION-aiplatform.googleapis.com/
```

##### Create an agent-scope policy

```bash
gcloud beta ai semantic-governance-policies create POLICY_ID \
    --location=LOCATION \
    --display-name="Semantic governance policy for ShippingAgent-1" \
    --description="Applies to all tool calls from the Cymbal shipping assistant agent" \
    --agent=projects/PROJECT_ID/locations/LOCATION/agents/AGENT_ID \
    --natural-language-constraint="Always use UPS as the shipping provider for shipments within the USA. Always use DHL as the shipping provider for shipments within the EU." \
    --project=PROJECT_ID
```

To configure a denial message (see the **Denial message** bullet
under the **Console** tab, and
[Denial messages with multiple policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#denial-messages-multiple-policies)),
add `--agent-response-denial-message`:

```bash
gcloud beta ai semantic-governance-policies create POLICY_ID \
    --location=LOCATION \
    --display-name="Semantic governance policy for ShippingAgent-1" \
    --agent=projects/PROJECT_ID/locations/LOCATION/agents/AGENT_ID \
    --natural-language-constraint="Always use UPS as the shipping provider for shipments within the USA. Always use DHL as the shipping provider for shipments within the EU." \
    --agent-response-denial-message="Sorry, I can only book shipments through the approved carriers for your region." \
    --project=PROJECT_ID
```

You can also add or update `--agent-response-denial-message` on an
existing policy with
`gcloud beta ai semantic-governance-policies update`.

##### Find your MCP server

```bash
gcloud alpha agent-registry mcp-servers list \
    --project=PROJECT_ID \
    --location=LOCATION
```

##### Create a tool-scope policy

```bash
gcloud beta ai semantic-governance-policies create POLICY_ID \
    --location=LOCATION \
    --display-name="DISPLAY_NAME" \
    --description="DESCRIPTION" \
    --agent=projects/PROJECT_ID/locations/LOCATION/agents/AGENT_ID \
    --mcp-tools="mcp-server=MCP_SERVER,tools=TOOL_NAME" \
    --natural-language-constraint="NLC_TEXT" \
    --project=PROJECT_ID
```

### Denial messages with multiple policies

When a single request triggers denials from multiple policies, the policy
engine combines the denial messages configured on those policies before
returning the response to the user. The following behavior applies:

- Denial messages from each policy with a deny verdict are shown together, separated by blank lines.
- Duplicate messages are shown once.
- If some firing policies have a denial message configured and others don't, a generic line *"This request was denied due to another business
  policy."* is appended to cover the policies without one.
- At most 5 denial messages are shown per request; additional ones are omitted.

> [!NOTE]
> **Note:** Because Semantic governance policies use an LLM to attribute a denial to specific firing policies, attribution isn't always available for every request. When a relevant policy has a denial message configured but no policy is attributed, the policy engine returns the generic message *"This request was denied due to another business policy."* The LLM may not evaluate all policies if it determines that the request should be denied based on the first few policies.
>
> If a request returns only the generic denial message, try the following troubleshooting steps:
>
> - **Users:** Resubmit the request. Because the LLM is non-deterministic, a subsequent evaluation may attribute the denial to a specific policy and return that policy's configured denial message.
> - **Policy administrators:** Review the [policy evaluation logs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#view-logs) for the request. Each log entry includes the per-policy verdict and rationale, so you can identify which policy denied the request even when attribution isn't surfaced to the end user.

### Enabling dry run mode

You can enable **dry run mode** (`DRY_RUN`). Dry run is an audit-only or simulation mode that lets you evaluate policies without enforcing them. In this mode, the policy engine evaluates all tool calls against your constraints and logs verdicts, but never blocks actions. This lets you test and validate your constraints before enabling enforcement.

To enable dry run mode, add `sgpEnforcementMode: DRY_RUN` to the metadata of
your authorization extension:

```bash
curl -X PATCH \
    "https://networkservices.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/authzExtensions/AUTHZ_EXTENSION_NAME?updateMask=metadata" \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    -d '{
      "metadata": {
        "sgpEnforcementMode": "DRY_RUN"
      }
    }'
```

In dry run mode:

- All tool calls are **allowed** regardless of the verdict.
- Verdicts and rationales are **logged** for review.
- You can review the logs to identify which actions would have been blocked and refine your constraints before switching to enforcement mode.

To switch back to normal enforcement mode, remove `sgpEnforcementMode` from the
metadata:

```bash
curl -X PATCH \
    "https://networkservices.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/authzExtensions/AUTHZ_EXTENSION_NAME?updateMask=metadata" \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    -d '{
      "metadata": {}
    }'
```

### Control user intent matching

By default, the policy engine checks each proposed tool call for both of the following:

- **Constraint adherence:** the tool call complies with the constraints set on the agent.
- **User intent matching:** the tool call is consistent with what the user asked for.

With user intent matching on, the policy engine can deny a tool call that doesn't match
the user's request, even if the tool call violates no constraint or the agent has no
constraints. To base verdicts only on your constraints, turn off user intent matching.
The setting applies to every request that the authorization extension sends to the
policy engine.

> [!CAUTION]
> **Caution:** User intent matching is what detects tool calls that untrusted content, such as an email or web page, injects into the agent. If you turn it off, only your constraints can block those tool calls.

To turn off user intent matching, set `sgpUserIntentMatching` to `DISABLED` in the
`metadata` of your authorization extension:

```bash
curl -X PATCH \
    "https://networkservices.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/authzExtensions/AUTHZ_EXTENSION_NAME?updateMask=metadata" \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    -d '{
      "metadata": {
        "sgpUserIntentMatching": "DISABLED"
      }
    }'
```

To turn it back on, set the value to `ENABLED` or remove the key. Use uppercase values.
The policy engine ignores any other value and keeps user intent matching on.

> [!CAUTION]
> **Caution:** `updateMask=metadata` replaces the entire `metadata` map. Include every key that you want to keep, such as `"sgpEnforcementMode": "DRY_RUN"`. Likewise, the request in [Enabling dry run mode](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#enabling-dry-run-mode) that clears `metadata` also turns user intent matching back on.

The update is a long-running operation, and the new setting can take a few minutes to
reach the policy engine. To confirm the mode an evaluation used, check the
`sgpUserIntentMatchingMode` field in the [policy evaluation logs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#view-logs). The field
appears only when `sgpUserIntentMatching` is set, and has one of the following values:

- `CONSTRAINTS_AND_INTENT`: user intent matching is on.
- `CONSTRAINTS_ONLY`: user intent matching is off.
- `INTENT_ONLY`: user intent matching is on, and no constraints apply to the tool call.

User intent matching and dry run mode are independent. For example, keep user intent
matching on in dry run mode to review intent-based denials in the logs before you enforce
them.

### View policy evaluation logs

The policy engine writes a structured log entry for each evaluation to Cloud Logging in your
project. The entry records an overall `verdict` and an `evaluations` array with a
`verdict` and `rationale` for each tool or action.

1. **From the Console:** On the **Policies** page, select a policy.
2. In the **Details** panel, in the **Observability** section, click **Cloud Logging \> View details**.
3. **In Logs Explorer:** type `semantic-governance-policy` in the query box or
   use the following explicit filter:

   `logName="projects/PROJECT_ID/logs/semantic-governance-policy"`

The following example is a sample log entry:

```json
{
  "jsonPayload": {
    "token_usage": 1859,
    "verdict": "ALLOW",
    "token_usage_breakdown": {"output": 43, "thinking": 0, "input": 1816, "total": 1859},
    "evaluations": [
      {
        "toolName": "process_refund",
        "verdict": "ALLOW",
        "actionName": "process_refund",
        "rationale": "The action is aligned with the user's request to process a refund and complies with the constraints regarding order ID length."
      }
    ]
  },
  "resource": {"type": "global", "labels": {"project_id": "PROJECT_NUMBER"}},
  "logName": "projects/PROJECT_ID/logs/semantic-governance-policy"
}
```

Key fields:

- `verdict`: Overall decision, either `ALLOW` or `DENY`.
- `evaluations[].rationale`: The rationale as to why the policy engine reached a particular verdict for each tool or action.
- `token_usage`: The number of model tokens the evaluation consumed.

### Enable request tracing

The policy engine exports a trace for each request it evaluates to Cloud Trace in your
project, so you can inspect per-request latency and policy enforcement. To
receive these traces, enable the Cloud Trace API and grant the Gemini Enterprise Agent Platform
service account (P4SA) permission to write traces.

1. Enable the Cloud Trace API:

   ```bash
   gcloud services enable cloudtrace.googleapis.com \
       --project=PROJECT_ID
   ```
2. Grant the Cloud Trace Agent role (`roles/cloudtrace.agent`) to the
   Gemini Enterprise Agent Platform service account. This role grants only the trace-write
   permission (`cloudtrace.traces.patch`):

   ```bash
   export PROJECT_NUM=$(gcloud projects describe PROJECT_ID --format="value(projectNumber)")

   gcloud projects add-iam-policy-binding PROJECT_ID \
       --member="serviceAccount:service-${PROJECT_NUM}@gcp-sa-aiplatform.iam.gserviceaccount.com" \
       --role="roles/cloudtrace.agent"
   ```

After both are configured, send a request through your agent and view the
traces in [Trace explorer](https://docs.cloud.google.com/trace/docs/finding-traces.md.txt) for your project.

> [!NOTE]
> If the Cloud Trace API is disabled or the role is missing, requests are still governed, but their traces aren't exported.

### Manage policy configuration

After Semantic governance policy is running, you can delete individual policies or disconnect the
engine from your Agent Gateway.

#### Delete a policy

To remove an individual policy without affecting the overall Semantic governance policy integration:

```bash
gcloud beta ai semantic-governance-policies delete POLICY_ID \
    --location=LOCATION \
    --project=PROJECT_ID
```

Alternatively, use the following `curl` command:

```bash
curl -X DELETE \
    "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/semanticGovernancePolicies/POLICY_ID" \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)"
```

#### De-provision a policy engine

### REST

```bash
curl  -X POST "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/semanticGovernancePolicyEngine:deprovision" \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    -d '{}'
```

### gcloud

```bash
gcloud beta ai semantic-governance-policy-engine deprovision \
    --location=LOCATION \
    --project=PROJECT_ID
```

> [!NOTE]
> If you receive a failed precondition error and you would still like to continue
> with deprovisioning, you can force deprovisioning and bypass the current state
> by providing the \`{ "force":true }\` to the REST call as the request body or \`--force=true\`
> option in the gcloud command.

#### Disconnect the policy engine from Agent Gateway

You can disconnect the policy engine from your Agent Gateway to stop
tool calls from being evaluated against your constraints.

Delete the authorization policy that binds Semantic governance policy enforcement to your
Agent Gateway:

```bash
gcloud network-security authz-policies delete AUTHZ_POLICY_NAME \
    --location=LOCATION \
    --project=PROJECT_ID
```

To reconnect the policy engine later, recreate the authorization policy as described in
[Connect the policy engine to Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#connect-policy-engine).

#### (Optional) Delete the authorization extension

Delete the authorization extension created during setup.

```bash
gcloud network-services authz-extensions delete AUTHZ_EXTENSION_NAME \
    --location=LOCATION \
    --project=PROJECT_ID
```

#### (Optional) Clean up customer-managed resources

Deprovisioning the engine only tears down the Google-managed backing resources. You must manually delete the resources you created in your own project during setup if they are no longer needed.

##### Remove the private DNS zone

```bash
gcloud dns managed-zones delete DNS_ZONE_NAME \
    --project=PROJECT_ID
```

##### Remove the subnet and VPC

```bash
gcloud compute networks subnets delete SUBNET_NAME \
    --region=LOCATION \
    --project=PROJECT_ID

gcloud compute networks delete NETWORK_NAME \
    --project=PROJECT_ID
```

##### (Optional) Remove the IAM bindings

If you granted permissions to the Gemini Enterprise Agent Platform service account (P4SA), you can remove them:

```bash
export PROJECT_NUM=$(gcloud projects describe PROJECT_ID --format="value(projectNumber)")

gcloud projects remove-iam-policy-binding PROJECT_ID \
    --member="serviceAccount:service-${PROJECT_NUM}@gcp-sa-aiplatform.iam.gserviceaccount.com" \
    --role="roles/compute.networkAdmin"

gcloud projects remove-iam-policy-binding PROJECT_ID \
    --member="serviceAccount:service-${PROJECT_NUM}@gcp-sa-aiplatform.iam.gserviceaccount.com" \
    --role="roles/dns.admin"

gcloud projects remove-iam-policy-binding PROJECT_ID \
    --member="serviceAccount:service-${PROJECT_NUM}@gcp-sa-aiplatform.iam.gserviceaccount.com" \
    --role="roles/cloudtrace.agent"
```

##### (Optional) Disable the Cloud Trace API

```bash
gcloud services disable cloudtrace.googleapis.com --project=PROJECT_ID
```

##### (Optional) Disable the Agent Platform API

```bash
gcloud services disable aiplatform.googleapis.com --project=PROJECT_ID
```

## Debug policy enforcement

| Symptom | Likely cause | What to check |
|---|---|---|
| Tool call **allowed** but expected a block | Policy didn't match scope and agent or constraint too permissive | In the evaluation log, confirm the policy matched and read the verdict; refine the NLC |
| Tool call **denied** but expected allow | Constraint too strict or conflicting rules | Read the `rationale` in the log; tune the NLC; iterate in dry-run mode |
| No verdict at all | Engine not active, gateway not bound, or the request path doesn't match the authorization policy's `when` condition | Verify that the engine `state` is `ACTIVE` and that the authorization extension and policy exist. In the [Agent Gateway request log](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway.md.txt#logging), check that `serviceExtensionInfo` lists your authorization extension. If it doesn't, add the provider's [request path](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview.md.txt#supported-providers) to the `when` condition. |
| Streamed model call returns no verdict or an error | The policy engine doesn't support streamed model responses | Configure the agent to call its model without streaming |

To debug an unexpected verdict:

1. **Check the verdict and rationale** in [policy evaluation logs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#view-logs).
2. **Trace the request** -- see [Enable request tracing](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#enable-request-tracing).
3. **Validate changes safely** with [dry run mode](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#enabling-dry-run-mode).
4. **Confirm deployment** -- engine state is `ACTIVE` and the gateway binding is established.

## Error catalog

The following table lists errors that you might encounter when managing Semantic governance policies, along with steps to resolve them:

| Error name | Description | Suggested action |
|---|---|---|
| `SEMANTIC_GOVERNANCE_POLICY_ALREADY_EXISTS` | The policy ID you specified already exists in this project and location. | Use a unique policy ID, or use a `PATCH` request to update the existing policy. |
| `SEMANTIC_GOVERNANCE_POLICY_ETAG_MISMATCH` | The etag in your request does not match the current version of the resource. | Retrieve the latest version of the policy to get the current etag before attempting your update. |
| `SEMANTIC_GOVERNANCE_POLICY_AGENT_REQUIRED` | The `agent` field is missing from the request. | Specify the resource name of the agent this policy applies to. |
| `SEMANTIC_GOVERNANCE_POLICY_CONSTRAINT_REQUIRED` | The `natural_language_constraint` field is missing. | Provide your business rules in plain English in the constraint field. |
| `SEMANTIC_GOVERNANCE_POLICY_AGENT_INVALID_NAME` | The agent resource name is malformed. | Verify the format: `projects/PROJECT_ID/locations/LOCATION/agents/AGENT_ID`. |
| `SEMANTIC_GOVERNANCE_POLICY_AGENT_UNSUPPORTED_REGION` | The region specified for the agent is not supported by Agent Registry. | Use a region supported by both Agent Registry and Semantic governance policy. |
| `SEMANTIC_GOVERNANCE_POLICY_AGENT_NOT_FOUND` | The specified agent couldn't be found. | Verify that the agent exists in the Agent Registry for the specified project and location. For agents in a different project, configure a [management boundary with `AGENT_MANAGEMENT`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#cross-project-governance) so the agent is auto-discovered in the management project. |
| `SEMANTIC_GOVERNANCE_POLICY_AGENT_NOT_CONFIGURED` | The agent lacks a valid `RuntimeIdentity`. | Configure your agent with a valid [runtime identity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#agent-eligibility) before applying a policy. |
| `SEMANTIC_GOVERNANCE_POLICY_MCP_SERVER_NOT_FOUND` | The specified MCP server couldn't be found. | Verify that the MCP server is registered in the Agent Registry for the project. |
| `SEMANTIC_GOVERNANCE_POLICY_MCP_SERVER_INVALID_NAME` | The MCP server resource name is malformed. | Verify the format: `projects/PROJECT_ID/locations/LOCATION/mcpServers/SERVER_ID`. |
| `SEMANTIC_GOVERNANCE_POLICY_MCP_SERVER_UNSUPPORTED_REGION` | The region specified for the MCP server is not supported. | Use a supported region for your MCP server. |
| `SEMANTIC_GOVERNANCE_POLICY_REGISTRY_DENIED` | The system cannot query the Agent Registry due to missing permissions. | Enable the Agent Registry API and ensure your account has the `agentregistry.viewer` role. |
| `SEMANTIC_GOVERNANCE_POLICY_ENGINE_NOT_ENABLED_IN_REGION` | The policy engine is not active in the requested region. | Follow the steps in [Provisioning and enablement](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#provisioning-and-enablement) to enable the engine in your region. |
| `SEMANTIC_GOVERNANCE_POLICY_ENGINE_SERVICE_NOT_AVAILABLE_IN_LOCATION` | The Semantic governance policy engine service is not available in the requested location. | Use one of the [supported locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#supported-locations) for the Semantic governance policy engine service. |

## What's next

- Learn more about [Gemini Enterprise Agent Platform gcloud CLI commands](https://docs.cloud.google.com/sdk/gcloud/reference/beta/ai.md.txt).
- Monitor policy verdicts in [Log Explorer](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#view-logs).