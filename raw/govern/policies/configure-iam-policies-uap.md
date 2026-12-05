You can create [Identity and Access Management (IAM)
Unified Access Policies (UAPs)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap#uaps)
that govern agentic communication between agents and destination resources, such
as [agent registries](https://docs.cloud.google.com/agent-registry/overview.md.txt),
MCP servers, agents, and registered and unregistered endpoints.

[Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt)
uses Identity-Aware Proxy (IAP) to evaluate and enforce
UAPs.

In the Google Cloud console, you can use the **Policies** page to create
Agent Gateway IAM UAPs.
UAPs can contain allow rules, deny rules, or
both.

You can use the Google Cloud CLI, the REST API, or Terraform to create
IAM UAPs and bind them to projects or
directly to Agent Gateway instances.

To learn how to update and delete UAPs, see
[Manage IAM UAPs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/manage-iam-policies-uap.md.txt).

## Before you begin

Before you create an IAM UAP, do the
following:

1. You must turn the enforcement off for the **Disable binding access
   policy to resource** (`constraints/iam.managed.disableAccessPolicyBindings`)
   managed constraint. By default, this boolean constraint is enabled for
   new organizations, and prevents you from binding an IAM v3 API access policy to a resource. For more information, see
   [Updating policies with boolean rules](https://docs.cloud.google.com/organization-policy/apply-policies.md.txt#boolean_constraints).

2. Set up a Google Cloud billing project.

3. Enable the required APIs:

   ```sh
   gcloud services enable \
       agentregistry.googleapis.com \
       aiplatform.googleapis.com \
       iam.googleapis.com \
       networkservices.googleapis.com
   ```
4. Make sure that you have [set up an Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt)
   and IAP using an IAP v2 policy. We recommend
   that you initially configure Agent Gateway in [dry-run mode](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization.md.txt#configure-authz-iap).
   For more information about Agent Gateway, see
   [Agent Gateway overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt).

5. Populate your Agent Registry with target destination resources,
   such as agents, MCP servers, and endpoints.

6. Determine the [agent identities](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt)
   of the source agents that you want to manage access from. To manage access
   from an entire registry using the Google Cloud console, select the project
   that contains the registry.

7. Review [IAP and UAP best practices](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap.md.txt#best-practices).

### Required roles


To get the permissions that
you need to configure Agent Platform for AI agents,

ask your administrator to grant you the
following IAM roles on your project:

- Create Agent Gateway instances: IAP Policy Admin (`roles/iap.admin`) or Network Security Admin (`roles/networksecurity.admin`)
- Create and bind UAPs: [Access Policy Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/iam.md.txt#iam.accessPolicyAdmin) (`roles/iam.accessPolicyAdmin`)
- Bind a policy to a project: [Project IAM Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/resourcemanager.md.txt#resourcemanager.projectIamAdmin) (`roles/resourcemanager.projectIamAdmin`)
- Bind a policy to an Agent Gateway instance: [Network Services Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/networkservices.md.txt#networkservices.admin) (`roles/networkservices.admin`)


For more information about granting roles, see [Manage access to projects, folders, and organizations](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt).


You might also be able to get
the required permissions through [custom
roles](https://docs.cloud.google.com/iam/docs/creating-custom-roles) or other [predefined
roles](https://docs.cloud.google.com/iam/docs/roles-overview#predefined).

## Create IAM UAPs

UAPs let you configure multiple rules. Each rule can
have an allow effect or a deny effect.

> [!NOTE]
> **Note:** Deny rules are evaluated first. If a deny rule
> condition evaluates to `true`, access is immediately blocked, even if a parallel
> allow rule also evaluates to `true`.

### Create a UAP with an allow rule

You can create a UAP with an allow rule using the
Google Cloud console, the gcloud CLI, the REST API, or Terraform.

### Console

To create a UAP in the Google Cloud console, do the
following:

1.
   In the Google Cloud console, go to the **Policies** page:


   [Go to Policies](https://console.cloud.google.com/agent-platform/policies/iam)
2. In the project selector, select the project that contains the agent gateways that will use the UAP.
3. To add an IAM UAP for Agent Gateway egress, click **Create**.
4. In **Policy details** , do the following:
   1. Click the **Policy** field.
   2. In the drop-down list, select **Create new policy**.
   3. In the **Policy name** field, enter the name of the policy. The policy ID is automatically generated based on the policy name.
   4. Optional: Click **Edit** to edit the policy ID. In the **Policy ID** field, you can change the name of the policy ID.
   5. In **Add Rules** , expand the default rule, **Rule 1** or click **Add a rule**.
5. Create one or more [rules](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#rules) for your UAP, and then click **Save** . View [examples of different policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#example-policies).
6. To create your policy, click **Create**.

After you save your policy, the following happens:

- Your policy rules allow or deny the IAM
  `iap.googleapis.com/resources.egressViaIAP` permission for the principals in
  your policy.

- The policy is automatically bound to the selected project.

- All Agent Gateway instances in this project can enforce any
  policy associated with the project.


### gcloud


To create a UAP in the gcloud CLI, do the
following:

1. Create a JSON-formatted policy file. UAPs can contain
   one or more [rules](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#rules). Each rule controls access from one or more
   agent principals to one or more target resources.


   ```json
   [
     {
       "description": "RULE_DESCRIPTION",
       "effect": "RULE_EFFECT",
       "principals": [
         AGENT_PRINCIPALS
       ],
       "operation": {
         "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
       },
       
       "conditions": {
         "iap.googleapis.com": {
           "expression": "CEL_EXPRESSION"
         }
       }
       
     }
   ]
   ```

   Replace the following:
   - `RULE_DESCRIPTION`: the description of the rule
   - `RULE_EFFECT`: the effect of the rule, which is either `ALLOW` or `DENY`
   - `AGENT_PRINCIPALS`: the principals for the source agent identity. Agent principals can be an array of one or more individual principals or principal sets:
     - **Built-in agent identities:** `principal://TRUST_DOMAIN/AGENT_UNIQUE_IDENTIFIER`

       The structure of `AGENT_UNIQUE_IDENTIFIER` depends on the Google Cloud service hosting the agent:
       - **Agent Runtime (Reasoning Engine):** `principal://agents.global.org-123456789012.system.id.goog/resources/aiplatform/projects/9876543210/locations/us-central1/reasoningEngines/my-agent`
       - **Gemini Enterprise (Discovery Engine):** `principal://agents.global.org-123456789012.system.id.goog/resources/discoveryengine/projects/9876543210/locations/global/engines/my-engine/assistants/default_assistant/agents/default/core_assistant`
       - **Cloud Run (Agent Identity):** `principal://agents.global.org-123456789012.system.id.goog/resources/run/projects/9876543210/locations/us-central1/services/my-cloud-run-agent`

       Replace the following:
       - `TRUST_DOMAIN`: the trust domain of the project or organization that contains the agent principal (for example, `agents.global.org-ORGANIZATION_ID.system.id.goog` or `agents.global.proj-PROJECT_NUMBER.system.id.goog`)
       - `AGENT_UNIQUE_IDENTIFIER`: the resource URI path of the agent instance
     - **Workload Identity Federation (custom or external agents)** : `principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/subject/SUBJECT`---for example, `principal://iam.googleapis.com/projects/1234567890/locations/global/workloadIdentityPools/my-agent-identity/subject/ns/default/sa/my-agent`

       Replace the following:
       - `PROJECT_NUMBER`: the project number of the project that contains the workload identity pool
       - `POOL_ID`: the ID of the workload identity pool
       - `SUBJECT`: the subject identifier of the agent principal
   - `CONDITION`: the condition parameter, formatted as follows:

     ```json
     "conditions": {
       "iap.googleapis.com": {
         "expression": "CEL_EXPRESSION"
       }
     }
     ```

     Replace `CEL_EXPRESSION` with a conditional
     expression---for
     example:

     ```
     "destination.agent_registry.mcp_server.name == 'projects/corp-apim-prod/locations/us-east1/mcpServers/finance-data-service' && destination.agent_registry.mcp_server.tool.name == 'updateRecord'"
     ```

     This expression must be a valid CEL expression. It must evaluate to
     `true` for access to be allowed.

   <br />

   In all agent egress policies, you must set the permission to
   `iap.googleapis.com/resources.egressViaIAP`.

   For more information, see [UAP rules](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#rules) and [Example policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#example-policies).
2. To create the UAP, run the following command:


   ```sh
   gcloud iam access-policies create POLICY_NAME \
       --details-rules=POLICY_FILE \
       --project=PROJECT_ID \
       --location=global
   ```

   Replace the following:
   - `POLICY_NAME`: the name of the policy
   - `POLICY_FILE`: the path to the policy file---for example, `my-policy.json`
   - `PROJECT_ID`: the project ID that contains the policy

   <br />

3. To activate the policy, [bind the UAP to a target
   resource](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#bind-uap).

### REST API

To create a UAP using the REST API, do the following:

1. Save the JSON-formatted policy details to a file named
   `agent-access-policy.json`:

   ```json
   {
     "details": {
       "rules": [
         RULES
       ]
     }
   }
   ```

   Replace `RULES` with one or more [rules](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#rules).
2. To create the UAP, make a `POST` request to the
   `accessPolicies` endpoint:

   ```sh
   curl -X POST \
   "https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies?accessPolicyId=POLICY_NAME" \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   -d @agent-access-policy.json
   ```

   Replace the following:
   - `PROJECT_ID`: the project ID
   - `POLICY_NAME`: the policy name
3. To activate the policy, [bind the UAP to a target
   resource](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#bind-uap).

### Terraform

To declaratively create a UAP and bind it to a target
resource, configure the `google_iam_project_access_policy` and
`google_iam_projects_policy_binding` resources:

```terraform
resource "google_iam_project_access_policy" "agent_egress_policy" {
project          = "PROJECT_ID"
location         = "global"
access_policy_id = "POLICY_NAME"
display_name     = "POLICY_DISPLAY_NAME"

details {
  rules {
    effect      = "ALLOW"
    description = "Allow runtime agents to call registered MCP tool"

    principals = [
      "principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platformContainer/aiplatform/projects/AGENT_RUNTIME_PROJECT_NUMBER"
    ]

    operation {
      permissions = ["iap.googleapis.com/resources.egressViaIAP"]
    }

    conditions {
      service    = "iap.googleapis.com"
      expression = "destination.agent_registry.mcp_server.name == 'projects/PROJECT_ID/locations/REGION/mcpServers/MCP_SERVER_ID' && destination.agent_registry.mcp_server.tool.name == 'TOOL_NAME'"
    }
  }
}
}

resource "google_iam_projects_policy_binding" "agent_egress_binding" {
project           = "PROJECT_ID"
location          = "global"
policy_binding_id = "POLICY_BINDING_ID"
policy_kind       = "ACCESS"
policy            = "projects/PROJECT_ID/locations/global/accessPolicies/${google_iam_project_access_policy.agent_egress_policy.access_policy_id}"

target {
  resource = "TARGET_RESOURCE"
}
}
```

Replace the following:

- `PROJECT_ID`: the ID of the project hosting the
  Agent Gateway and Agent Registry

- `POLICY_NAME`: the ID for the access policy

- `POLICY_DISPLAY_NAME`: a human-readable description
  of the access policy

- `ORGANIZATION_ID`: your organization ID

- `AGENT_RUNTIME_PROJECT_NUMBER`: the project number of
  the project hosting your agents

- `REGION`: the registry location

- `MCP_SERVER_ID`: the ID of the registered MCP server

- `TOOL_NAME`: the name of the allowed MCP tool

- `POLICY_BINDING_ID`: the ID for the policy binding

- `TARGET_RESOURCE`: the full resource URI for the
  binding target, formatted as follows:

- **Project** :
  `//cloudresourcemanager.googleapis.com/projects/PROJECT_ID`---for
  example, `//cloudresourcemanager.googleapis.com/projects/my-project`

- **Agent Gateway** :
  `//networkservices.googleapis.com/projects/PROJECT_ID/locations/LOCATION/agentGateways/GATEWAY_NAME`---for
  example,
  `//networkservices.googleapis.com/projects/my-project/locations/us-central1/agentGateways/my-agent-gateway`

  Replace the following:
  - `LOCATION`: the location of the Agent Gateway instance---for example, `us-central1`
  - `GATEWAY_NAME`: the name of the Agent Gateway instance---for example, `my-agent-gateway`

### Create a combination allow and deny UAP

You can configure a UAP containing both allow and deny
rules by using the Google Cloud console, the gcloud CLI, and the
REST API.

> [!NOTE]
> **Note:** Deny rules are evaluated before and override allow
> rules. This means that deny rules can disallow access even if an allow rule
> would otherwise permit access.

### Console

To create a UAP with both allow and deny rules in the
Google Cloud console, do the following:

1. In **Add Rules** , configure the allow rule:
   1. In **Rule description**, enter the description for the allow rule.
   2. In **Rule effect** , select **Allow**.
   3. Select the agent principals and target resources, and add the allow [CEL conditions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#conditions).
   4. To save the allow rule, click **Save**.
2. To add the deny rule, click **Add a rule** :
   1. In **Rule description**, enter the description for the deny rule.
   2. In **Rule effect** , select **Deny**.
   3. Select the agent principals and target resources, and add the deny [CEL conditions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#conditions).
   4. To save the deny rule, click **Save**.
3. To create the policy, click **Create**.

### gcloud

To create a UAP file containing both allow and deny
rules, do the following:

1. Save the following to your JSON-formatted policy file:

   ```json
   [
     {
       "description": "ALLOW_RULE_DESCRIPTION",
       "effect": "ALLOW",
       "principals": [
         "AGENT_PRINCIPALS_ALLOW"
       ],
       "operation": {
         "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
       },
       "conditions": {
         "iap.googleapis.com": {
           "expression": "CEL_EXPRESSION_ALLOW"
         }
       }
     },
     {
       "description": "DENY_RULE_DESCRIPTION",
       "effect": "DENY",
       "principals": [
         "AGENT_PRINCIPALS_DENY"
       ],
       "operation": {
         "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
       },
       "conditions": {
         "iap.googleapis.com": {
           "expression": "CEL_EXPRESSION_DENY"
         }
       }
     }
   ]
   ```

   Replace the following:
   - `ALLOW_RULE_DESCRIPTION`: the description of the allow rule
   - `DENY_RULE_DESCRIPTION`: the description of the deny rule
   - `AGENT_PRINCIPALS_ALLOW`: the agent principals that you want to allow---for example, `principal://agents.global.proj-PROJECT_NUMBER.system.id.goog/resources/aiplatform/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_NAME`
   - `AGENT_PRINCIPALS_DENY`: the agent principals that you want to deny---for example, `principal://agents.global.proj-PROJECT_NUMBER.system.id.goog/resources/aiplatform/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_NAME`
   - `CEL_EXPRESSION_ALLOW`: the CEL expression for the allow rule---for example, `destination.agent_registry.mcp_server.name == "projects/my-project/locations/us-east1/mcpServers/finance-data-service" && destination.agent_registry.mcp_server.tool.name == "getStatements"`
   - `CEL_EXPRESSION_DENY`: the CEL expression for the deny rule---for example, `destination.agent_registry.mcp_server.name == "projects/my-project/locations/us-east1/mcpServers/finance-data-service" && destination.agent_registry.mcp_server.tool.name == "updateRecord"`
2. To create the UAP, run the following command:


   ```sh
   gcloud iam access-policies create POLICY_NAME \
       --details-rules=POLICY_FILE \
       --project=PROJECT_ID \
       --location=global
   ```

   Replace the following:
   - `POLICY_NAME`: the name of the policy
   - `POLICY_FILE`: the path to the policy file---for example, `my-policy.json`
   - `PROJECT_ID`: the project ID that contains the policy

   <br />

3. To activate the policy, [bind the UAP to a target
   resource](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#bind-uap).

### REST API

To create a UAP containing both allow and deny rules
using the REST API, do the following:

1. Save the following to a JSON-formatted policy file named
   `agent-access-policy.json`:

   ```json
   {
     "details": {
       "rules": [
         {
           "description": "ALLOW_RULE_DESCRIPTION",
           "effect": "ALLOW",
           "principals": [
             "AGENT_PRINCIPALS_ALLOW"
           ],
           "operation": {
             "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
           },
           "conditions": {
             "iap.googleapis.com": {
               "expression": "CEL_EXPRESSION_ALLOW"
             }
           }
         },
         {
           "description": "DENY_RULE_DESCRIPTION",
           "effect": "DENY",
           "principals": [
             "AGENT_PRINCIPALS_DENY"
           ],
           "operation": {
             "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
           },
           "conditions": {
             "iap.googleapis.com": {
               "expression": "CEL_EXPRESSION_DENY"
             }
           }
         }
       ]
     }
   }
   ```

   Replace the following:
   - `ALLOW_RULE_DESCRIPTION`: the description of the allow rule
   - `DENY_RULE_DESCRIPTION`: the description of the deny rule
   - `AGENT_PRINCIPALS_ALLOW`: the agent principals that you want to allow
   - `AGENT_PRINCIPALS_DENY`: the agent principals that you want to deny
   - `CEL_EXPRESSION_ALLOW`: the CEL expression for the allow rule
   - `CEL_EXPRESSION_DENY`: the CEL expression for the deny rule
2. To create the policy, run the following `curl` command:

   ```sh
   curl -X POST \
   "https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies?accessPolicyId=POLICY_NAME" \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   -d @agent-access-policy.json
   ```

   Replace the following:
   - `PROJECT_ID`: the project ID
   - `POLICY_NAME`: the policy name
3. To activate the policy, [bind the UAP to a target
   resource](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#bind-uap).

### Bind a UAP to a target resource

To enforce a UAP, bind it to a target resource, such as
a project or an Agent Gateway instance. If you use Terraform,
configure the `google_iam_projects_policy_binding` resource as shown in
[Create a UAP with an allow rule](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#create-ag-iam-policy-allow).

Select one of the following options:

### Console

After you save your policy, the following happens:

- Your policy rules allow or deny the IAM
  `iap.googleapis.com/resources.egressViaIAP` permission for the principals in
  your policy.

- The policy is automatically bound to the selected project.

- All Agent Gateway instances in this project can enforce any
  policy associated with the project.


### gcloud

To bind the policy to the target resource, run the following command:


```sh
gcloud iam policy-bindings create BINDING_NAME \
    --policy="projects/PROJECT_ID/locations/global/accessPolicies/POLICY_NAME" \
    --target-resource="TARGET_RESOURCE" \
    --project=PROJECT_ID \
    --location=global
```

Replace the following:

- `BINDING_NAME`: the name for your policy binding---for example, `my-policy-binding`
- `PROJECT_ID`: your Google Cloud project ID---for example, `my-project`
- `POLICY_NAME`: the name of your UAP---for example, `my-access-policy`
- `TARGET_RESOURCE`: the full resource URI for the binding target, formatted as follows:
  - **Project** : `//cloudresourcemanager.googleapis.com/projects/PROJECT_ID`---for example, `//cloudresourcemanager.googleapis.com/projects/my-project`
  - **Agent Gateway** : `//networkservices.googleapis.com/projects/PROJECT_ID/locations/LOCATION/agentGateways/GATEWAY_NAME`---for example, `//networkservices.googleapis.com/projects/my-project/locations/us-central1/agentGateways/my-agent-gateway`

    Replace the following:
    - `LOCATION`: the location of the Agent Gateway instance---for example, `us-central1`
    - `GATEWAY_NAME`: the name of the Agent Gateway instance---for example, `my-agent-gateway`

<br />

### REST API

To bind the policy to the target resource, make a `POST` request to the
`policyBindings` endpoint:

```sh
curl -X POST \
  "https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/policyBindings?policyBindingId=BINDING_NAME" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  -d '{
    "policy": "projects/PROJECT_ID/locations/global/accessPolicies/POLICY_NAME",
    "target": {
      "resource": "TARGET_RESOURCE"
    }
  }'
```

Replace the following:

- `PROJECT_ID`: your Google Cloud project ID---for example, `my-project`
- `BINDING_NAME`: a name for the policy binding---for example, `my-policy-binding`
- `POLICY_NAME`: the name of the UAP that you created earlier in this document---for example, `my-access-policy`
- `TARGET_RESOURCE`: the full resource URI for the binding target, formatted as follows:
- **Project** : `//cloudresourcemanager.googleapis.com/projects/PROJECT_ID`---for example, `//cloudresourcemanager.googleapis.com/projects/my-project`
- **Agent Gateway** :
  `//networkservices.googleapis.com/projects/PROJECT_ID/locations/LOCATION/agentGateways/GATEWAY_NAME`---for
  example,
  `//networkservices.googleapis.com/projects/my-project/locations/us-central1/agentGateways/my-agent-gateway`

  Replace the following:
  - `LOCATION`: the location of the Agent Gateway instance---for example, `us-central1`
  - `GATEWAY_NAME`: the name of the Agent Gateway instance---for example, `my-agent-gateway`

### Create rules

UAPs can contain one or more rules. Each rule controls
access from one or more agent principals to one or more target resources.

### Console

In the Google Cloud console, edit your UAP and do
the following:

1. Edit your existing rule. To add a rule, click **Add a rule**.
2. **Rule description**: a human-readable description for this rule
3. **Select principals** : The source agent principals that the rule manages access from. Principals can be one of the following:
   - **All agents in this project**: All agents that exist in the current project.
   - **Individual agents**: One or more specific principals that you can select. Agents are defined by their agent identities.
   - **Custom principal set** : One or more principal sets that you can specify by entering a [principal identifier](https://docs.cloud.google.com/iam/docs/principal-identifiers.md.txt). Principal identifiers must start with `principalSet://` and refer to agent identities.
4. **Effect** : the rule's effect, which can be one of the following:
   - **Allow**: allows the principals to access the resources
   - **Deny**: disallows the principals from accessing the resources
5. **Select resources** : One or more types of destination resources that you can select. Resource types include the following:
   - **Registry**: All resources that are registered in an Agent Registry location
   - **Agent**: A destination agent that is registered in Agent Registry
   -
     **MCP server** : A destination MCP server that is registered in
     Agent Registry. You can use [conditions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#conditions) to
     further control MCP server access.

     **Important:** The condition builder and condition editor
     support a subset of CEL attributes. To create a condition with full
     attribute support, use the **Custom** tab in
     **Select resources**, or use the gcloud CLI or the
     IAP REST API.
   - **Endpoint**: A destination endpoint that is registered in Agent Registry
   -
     **Unregistered endpoint** : A destination endpoint that is not
     registered in Agent Registry and is accessed through an
     external URL. You can use [conditions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#conditions) to further control
     unregistered endpoint access.

### gcloud

Rules in a JSON-formatted file have the following general format:

```json
{
  "description": "RULE_DESCRIPTION",
  "effect": "EFFECT",
  "principals": [
    "AGENT_PRINCIPALS"
  ],
  "operation": {
    "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
  },
  "conditions": {
    "iap.googleapis.com": {
      "expression": "CONDITION"
    }
  }
}
```

The policy file contains the following:

- `RULE_DESCRIPTION`: a human-readable description for this rule
- `EFFECT`: the rule's effect, which can be one of the
  following:

- `ALLOW` allows the principal to access the resources

- `DENY` disallows the principal from accessing the resources

- `CONDITION`: a CEL expression that conditionally
  evaluates to true or false. If the expression evaluates to true, then the
  rule goes into effect. Conditions can also contain references to specific
  resources that principals can access:

- `destination.agent_registry`: the destination resource is registered in
  Agent Registry.

- `destination.unregistered`: the destination resource is unregistered. It is
  accessed through a URL. Access can be controlled in the condition.

To learn more about conditions, see [Conditions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#conditions).
Learn more about conditions attributes in [CEL attributes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/cel-attributes-uap.md.txt).

### REST API

To create and bind a policy using the REST API, do the following:

1. Save the JSON-formatted policy details to a file named
   `agent-access-policy.json`:

   ```json
   {
     "details": {
       "rules": [
         {
           "description": "RULE_DESCRIPTION",
           "effect": "EFFECT",
           "principals": [
             "AGENT_PRINCIPALS"
           ],
           "operation": {
             "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
           },
           "conditions": {
             "iap.googleapis.com": {
               "expression": "CONDITION"
             }
           }
         }
       ]
     }
   }
   ```

   Add one or more rules to the `details` field. In each rule, replace the
   following:
   - `RULE_DESCRIPTION`: one or more [rules](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#rules)
   - `EFFECT`: the rule's effect, which can be one of
     the following:

     - `ALLOW` allows the principal to access the resources

     - `DENY` disallows the principal from accessing the resources

   - `AGENT_PRINCIPALS`: the agent principals that you
     want to grant access to.

   - `CONDITION`: a CEL expression that conditionally
     evaluates to true or false. If the expression evaluates to true, then
     the rule goes into effect. Conditions can also contain references to
     specific resources that principals can access:

     - `destination.agent_registry`: the destination resource is registered in Agent Registry.
     - `destination.unregistered`: the destination resource is unregistered. It is accessed through a URL. Access can be controlled in the condition.

   To learn more about conditions, see [Conditions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#conditions).
   Learn more about conditions attributes in [CEL attributes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/cel-attributes-uap.md.txt).
2. To create the UAP, make a `POST` request to the
   `accessPolicies` endpoint:

   ```sh
   curl -X POST \
   "https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies?accessPolicyId=POLICY_NAME" \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   -d @agent-access-policy.json
   ```

   Replace the following:
   - `PROJECT_ID`: the project ID
   - `POLICY_NAME`: the policy name
3. To bind the policy to the target resource, make a `POST` request to the
   `policyBindings` endpoint:

   ```sh
   curl -X POST \
   "https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/policyBindings?policyBindingId=BINDING_NAME" \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   -d '{
     "policy": "projects/PROJECT_ID/locations/global/accessPolicies/POLICY_NAME",
     "target": {
       "resource": "TARGET_RESOURCE"
     }
   }'
   ```

   Replace the following:
   - `PROJECT_ID`: your Google Cloud project ID---for example, `my-project`
   - `BINDING_NAME`: a name for the policy binding---for example, `my-policy-binding`
   - `POLICY_NAME`: the name of the UAP that you created earlier in this document---for example, `my-access-policy`
   - `TARGET_RESOURCE`: the full resource URI for the binding target, formatted as follows:
   - **Project** : `//cloudresourcemanager.googleapis.com/projects/PROJECT_ID`---for example, `//cloudresourcemanager.googleapis.com/projects/my-project`
   - **Agent Gateway** :
     `//networkservices.googleapis.com/projects/PROJECT_ID/locations/LOCATION/agentGateways/GATEWAY_NAME`---for
     example,
     `//networkservices.googleapis.com/projects/my-project/locations/us-central1/agentGateways/my-agent-gateway`

     Replace the following:
     - `LOCATION`: the location of the Agent Gateway instance---for example, `us-central1`
     - `GATEWAY_NAME`: the name of the Agent Gateway instance---for example, `my-agent-gateway`

### Create conditions

Conditions are Boolean CEL expressions that determine access from agent
principals to certain resources.

### Console

In the Google Cloud console you can create conditions by doing the
following:

1. In the **Select resource(s)** section of your rule, select one of the
   following tabs:

   - **Standard** : In the **Standard** tab, select one or more resource types
     and then use the condition builder or the condition editor to create a condition.


     **Important:** The condition builder and condition editor
     support a subset of CEL attributes. To create a condition with full
     attribute support, use the **Custom** tab in
     **Select resources**, or use the gcloud CLI or the
     IAP REST API.

     <br />

   - **Custom** : In the **Custom** tab, you can use the condition editor to
     create a custom condition in which you can use CEL attributes to specify
     your destination resources and other conditions.

2. To save the condition along with your rule, click **Save**.

### gcloud

In the policy file, conditions determine which destination resources
your agent principals can access and under what conditions they are accessed.

Conditions are defined in the `conditions` field of a rule. For example:

```json
"conditions": {
  "iap.googleapis.com": {
    "expression": "destination.agent_registry.mcp_server.name == 'projects/my-project/locations/us-east1/mcpServers/finance-data-service' && destination.agent_registry.mcp_server.tool.name == 'getStatements'"
  }
}
```

For more information, see [Example policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#example-policies).

### REST API

In the policy file, conditions determine which destination resources
your agent principals can access and under what conditions they are accessed.

Conditions are defined in the `conditions` field of a rule. For example:

```json
"conditions": {
  "iap.googleapis.com": {
    "expression": "destination.agent_registry.mcp_server.name == 'projects/my-project/locations/us-east1/mcpServers/finance-data-service' && destination.agent_registry.mcp_server.tool.name == 'getStatements'"
  }
}
```

For more information, see [Example policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#example-policies).

## Test and verify UAPs

After you create and bind your policies, verify that your agent can access the
resources by doing the following:

1. Trigger actions from your agents to test the rules in your
   UAP. Make sure that you test that allow effect rules
   and deny effect rules perform as you expect.

2. Inspect Cloud Audit Logs for IAP entries by filtering logs with
   the following query:

   ```text
   protoPayload.metadata.iapPolicyVersion="v2"
   protoPayload.serviceName="iap.googleapis.com"
   resource.labels.project_id="PROJECT_ID"
   ```

   Replace `PROJECT_ID` with your project ID.

   The log entries display the access decision, principal, target, and CEL
   expression evaluation details. We recommend that, during testing, you use
   `DRY_RUN` mode (`iamEnforcementMode: "DRY_RUN"`, or **Audit-only** in the
   Google Cloud console) so that policy violations don't block access. To
   query dry-run violations across all governance controls, see [Audit dry-run
   policy violations across controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/dry-run-report).
3. Adjust policy rules based on evaluation results in the audit logs.

4. After you confirm that your rules operate as expected, enable active
   enforcement by selecting **Enforce policies** in the Google Cloud console
   (which writes `iamEnforcementMode: "ENFORCED"` when creating a gateway, or
   removes `iamEnforcementMode` when updating an existing gateway), or by
   removing `iamEnforcementMode: "DRY_RUN"` in your gateway authorization
   extension metadata.

## Example policies

The following are examples of egress policies for agent principal interactions:

- [Agent to registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#agent-to-registry)
- [Agent to agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#agent-to-agent)
- [Agent to MCP server](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#agent-to-mcp-server)
- [Agent to endpoint](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#agent-to-endpoint)
- [Agent to unregistered endpoint](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#example-unregistered-endpoints)

For instructions on creating and binding policies, see [Create
UAPs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#create-ag-iam-policy).

### Create an agent-to-registry UAP

An agent-to-registry policy lets your agent access all of the agents, MCP
servers, and endpoints in a specific Agent Registry location in
a project.

### Console

To create an agent-to-registry policy in the Google Cloud console, do the
following:

1.
   In the Google Cloud console, go to the **Policies** page:


   [Go to Policies](https://console.cloud.google.com/agent-platform/policies/iam)
2. In the project selector, select the project that contains the agent gateways that will use the UAP.
3. In **Policy details** , select a policy or create a new one. If you're creating a new policy, enter a policy name---for example, `allow-registry-access`.
4. In **Add Rules** , configure the rule:
   - **Rule description** : `Allow all agents in project to access us-central1 registry`
   - **Rule effect** : **Allow**
   - **Select principals** : In **Principal sets** , select **All agents in this project**.
   - **Select resource(s)** : Select **Standard** \> **Registry** , and select `us-central1`.
5. To save the rule, click **Save**.
6. To create the policy, click **Create**.

To learn how to create and bind policies, see [Create IAM
UAPs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#create-ag-iam-policy).

### gcloud

The following example policy shows a UAP rule that
allows all agents in a project access to all destination resources in a
specific registry:

```json
[
  {
    "description": "Allow all agents in project 9876543210 to access all destination resources in the us-central1 registry",
    "effect": "ALLOW",
    "principals": [
      "principalSet://agents.global.org-123456789012.system.id.goog/attribute.platformContainer/aiplatform/projects/9876543210"
    ],
    "operation": {
      "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
    },
    "conditions": {
      "iap.googleapis.com": {
        "expression": "destination.is_registered == true && destination.agent_registry.location == 'us-central1'"
      }
    }
  }
]
```

To activate the policy, [bind the UAP to a target
resource](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#bind-uap).

### REST API

To create a UAP that allows all agents in a project
access to all destination resources in a specific registry, do the following:

1. Save the following to a JSON-formatted policy file named
   `agent-access-policy.json`:

   ```json
   {
     "details": {
       "rules": [
         {
           "description": "Allow all agents in project 9876543210 to access all destination resources in the us-central1 registry",
           "effect": "ALLOW",
           "principals": [
             "principalSet://agents.global.org-123456789012.system.id.goog/attribute.platformContainer/aiplatform/projects/9876543210"
           ],
           "operation": {
             "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
           },
           "conditions": {
             "iap.googleapis.com": {
               "expression": "destination.is_registered == true && destination.agent_registry.location == 'us-central1'"
             }
           }
         }
       ]
     }
   }
   ```
2. To create the policy, run the following `curl` command:

   ```sh
   curl -X POST \
   "https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies?accessPolicyId=POLICY_NAME" \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   -d @agent-access-policy.json
   ```

   Replace the following:
   - `PROJECT_ID`: the project ID
   - `POLICY_NAME`: the policy name

To activate the policy, [bind the UAP to a target
resource](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#bind-uap).

#### Agent-to-registry CEL attributes

The following table describes the CEL attributes that you can use in an
agent-to-registry rule condition:
Attribute Details `destination.is_registered` Value type Boolean Supported values `true`, `false` Supported operations `==`, `!=` `destination.agent_registry.resource_type` Value type String Supported values `'AGENT'`, `'ENDPOINT'`, `'MCP_SERVER'`, `'SKILL'` Supported operations `==`, `!=`, `in` `destination.agent_registry.location` Value type String Supported values Google Cloud location ID (for example, `'global'`, `'us-central1'`) Supported operations `==`, `!=`, `in` `destination.agent_registry.project_id` Value type String Supported values Google Cloud project ID Supported operations `==`, `!=`, `in`

### Create an agent-to-agent egress UAP

An agent-to-agent policy allows a source agent to invoke a target agent
registered in Agent Registry.

### Console

To create an agent-to-agent policy in the Google Cloud console, do the
following:

1.
   In the Google Cloud console, go to the **Policies** page:


   [Go to Policies](https://console.cloud.google.com/agent-platform/policies/iam)
2. In the project selector, select the project that contains the agent gateways that will use the UAP.
3. In **Policy details** , select a policy or create a new one. If you're creating a new policy, enter a policy name---for example, `allow-orchestrator-to-support-agent`.
4. In **Add Rules** , configure the rule:
   - **Rule description** : `Allow orchestrator agent to invoke customer-support agent`
   - **Rule effect** : **Allow**
   - **Select principals** : Select **Specific agents** , and select `orchestrator-agent`.
   - **Select resource(s)** : Select **Standard** \> **Agent** , and select `customer-support-agent`.
5. To save the rule, click **Save**.
6. To create the policy, click **Create**.

When you click **Create**, IAM automatically binds the policy
to the selected project.

### gcloud

The following example policy shows an IAM allow rule that allows
an orchestrator agent to invoke a specific subagent registered in the
Agent Registry:

```json
[
  {
    "description": "Allow orchestrator agent to invoke customer-support agent",
    "effect": "ALLOW",
    "principals": [
      "principal://agents.global.org-123456789012.system.id.goog/resources/aiplatform/projects/9876543210/locations/us-central1/reasoningEngines/orchestrator-agent"
    ],
    "operation": {
      "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
    },
    "conditions": {
      "iap.googleapis.com": {
        "expression": "destination.agent_registry.agent.name == 'projects/9876543210/locations/us-central1/agents/customer-support-agent'"
      }
    }
  }
]
```

To create and bind the policy by using the gcloud CLI, see
[Create IAM UAPs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#create-ag-iam-policy).

### REST API

To create an IAM policy with an allow rule that allows an
orchestrator agent to invoke a specific subagent registered in the
Agent Registry, do the following:

1. Save the following to a JSON-formatted policy file named
   `agent-access-policy.json`:

   ```json
   {
     "details": {
       "rules": [
         {
           "description": "Allow orchestrator agent to invoke customer-support agent",
           "effect": "ALLOW",
           "principals": [
             "principal://agents.global.org-123456789012.system.id.goog/resources/aiplatform/projects/9876543210/locations/us-central1/reasoningEngines/orchestrator-agent"
           ],
           "operation": {
             "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
           },
           "conditions": {
             "iap.googleapis.com": {
               "expression": "destination.agent_registry.agent.name == 'projects/9876543210/locations/us-central1/agents/customer-support-agent'"
             }
           }
         }
       ]
     }
   }
   ```
2. To create the policy, run the following `curl` command:

   ```sh
   curl -X POST \
   "https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies?accessPolicyId=POLICY_NAME" \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   -d @agent-access-policy.json
   ```

   Replace the following:
   - `PROJECT_ID`: the project ID
   - `POLICY_NAME`: the policy name

To activate the policy, [bind the UAP to a target
resource](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#bind-uap).

#### Agent-to-agent CEL attributes

The following table describes the CEL attributes that you can use in an
agent-to-agent policy condition:
Attribute Details `destination.agent_registry.agent.name` Value type String Supported values Agent resource name (`projects/PROJECT_ID/locations/LOCATION/agents/AGENT_NAME`) Supported operations `==`, `!=`, `in`

### Create an agent-to-MCP server egress UAP

An agent-to-MCP server egress policy controls access from an agent to specific
tools or annotations on a Model Context Protocol (MCP) server.

### Console

To create an agent-to-MCP server policy in the Google Cloud console, do the
following:

1.
   In the Google Cloud console, go to the **Policies** page:


   [Go to Policies](https://console.cloud.google.com/agent-platform/policies/iam)
2. In the project selector, select the project that contains the agent gateways that will use the UAP.
3. In **Policy details** , select a policy or create a new one. If you're creating a new policy, enter a policy name---for example, `allow-github-read-only`.
4. In **Add Rules** , configure the rule:
   - **Rule description** : `Allow read-only access to GitHubTool on MCP server`
   - **Rule effect** : **Allow**
   - **Select principals** : Select the agent principal---for example, `my-ae-agent`.
   - **Select resource(s)** : Select the **Custom** tab.
   - **Conditions** : In the condition editor, enter:

     ```text
     destination.agent_registry.mcp_server.tool.name == 'GitHubTool' && destination.agent_registry.mcp_server.tool.annotations.read_only_hint == true
     ```
5. To save the rule, click **Save**.
6. To create the policy, click **Create**.

When you click **Create**, IAM automatically binds the policy
to the selected project.

### gcloud

The following example policy shows an IAM allow rule that
allows a Workload Identity Federation-formatted agent principal
read-only access to a tool called `GitHubTool`:

```json
[
  {
    "description": "Allow read-only access to GitHubTool on MCP server",
    "effect": "ALLOW",
    "principals": [
      "principal://iam.googleapis.com/projects/9876543210/locations/global/workloadIdentityPools/POOL_ID/subject/ns/default/sa/my-ae-agent"
    ],
    "operation": {
      "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
    },
    "conditions": {
      "iap.googleapis.com": {
        "expression": "destination.agent_registry.mcp_server.tool.name == 'GitHubTool' && destination.agent_registry.mcp_server.tool.annotations.read_only_hint == true"
      }
    }
  }
]
```

Replace the following:

- `POOL_ID`: the workload identity pool ID. Depending on your pool type, format the ID as follows:
- **Google-managed pool:** `PROJECT_ID.svc.id.goog`
- **Self-managed pool:** `POOL_NAME.global.POOL_HOST_PROJECT_NUMBER.workload.id.goog`

To create and bind the policy by using the gcloud CLI, see
[Create IAM UAPs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#create-ag-iam-policy).

### REST API

To create an IAM Access policy that allows an agent using
Workload Identity Federation read-only access to a tool called `GitHubTool`,
do the following:

1. Save the following to a JSON-formatted policy file named
   `agent-access-policy.json`:

   ```json
   {
     "details": {
       "rules": [
         {
           "description": "Allow read-only access to GitHubTool on MCP server",
           "effect": "ALLOW",
           "principals": [
             "principal://iam.googleapis.com/projects/9876543210/locations/global/workloadIdentityPools/POOL_ID/subject/ns/default/sa/my-ae-agent"
           ],
           "operation": {
             "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
           },
           "conditions": {
             "iap.googleapis.com": {
               "expression": "destination.agent_registry.mcp_server.tool.name == 'GitHubTool' && destination.agent_registry.mcp_server.tool.annotations.read_only_hint == true"
             }
           }
         }
       ]
     }
   }
   ```
2. To create the policy, run the following `curl` command:

   ```sh
   curl -X POST \
   "https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies?accessPolicyId=POLICY_NAME" \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   -d @agent-access-policy.json
   ```

   Replace the following:
   - `POOL_ID`: the workload identity pool ID. Depending on your pool type, format the ID as follows:
   - **Google-managed pool:** `PROJECT_ID.svc.id.goog`
   - **Self-managed pool:** `POOL_NAME.global.POOL_HOST_PROJECT_NUMBER.workload.id.goog`
   - `PROJECT_ID`: the project ID
   - `POLICY_NAME`: the policy name

To create and bind the policy by using the REST API, see
[Create UAPs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#create-ag-iam-policy).

#### Agent-to-MCP CEL attributes

The following table describes the CEL attributes that you can use in an
agent-to-MCP server policy condition:
Attribute Details `destination.agent_registry.mcp_server.name` Value type String Supported values MCP server resource name (`projects/PROJECT_ID/locations/LOCATION/mcpServers/MCP_SERVER_NAME`) Supported operations `==`, `!=`, `in` `destination.agent_registry.mcp_server.method` Value type String Supported values MCP method name (for example, `'tools'`, `'prompts'`, `'resources'`) Supported operations `==`, `!=`, `in` `destination.agent_registry.mcp_server.tool.name` Value type String Supported values Tool name (for example, `'search_code'`, `'execute'`) Supported operations `==`, `!=`, `in` `destination.agent_registry.mcp_server.tool.annotations.read_only_hint` Value type Boolean Supported values `true`, `false` Supported operations `==`, `!=` `destination.agent_registry.mcp_server.tool.annotations.destructive_hint` Value type Boolean Supported values `true`, `false` Supported operations `==`, `!=` `destination.agent_registry.mcp_server.tool.annotations.idempotent_hint` Value type Boolean Supported values `true`, `false` Supported operations `==`, `!=` `destination.agent_registry.mcp_server.tool.annotations.open_world_hint` Value type Boolean Supported values `true`, `false` Supported operations `==`, `!=` `destination.agent_registry.mcp_server.prompt.name` Value type String Supported values Prompt name Supported operations `==`, `!=`, `in` `destination.agent_registry.mcp_server.resource.name` Value type String Supported values Resource name Supported operations `==`, `!=`, `in`

### Create an agent-to-endpoint egress UAP

An agent-to-endpoint egress policy allows an agent to access a registered service
endpoint in Agent Registry.

### Console

To create an agent-to-endpoint policy in the Google Cloud console, do the
following:

1.
   In the Google Cloud console, go to the **Policies** page:


   [Go to Policies](https://console.cloud.google.com/agent-platform/policies/iam)
2. In the project selector, select the project that contains the agent gateways that will use the UAP.
3. In **Policy details** , select a policy or create a new one. If you're creating a new policy, enter a policy name---for example, `allow-translator-to-endpoint`.
4. In **Add Rules** , configure the rule:
   - **Rule description** : `Allow translator agent to access translation endpoint`
   - **Rule effect** : **Allow**
   - **Select principals** : Select **Specific agents** , and select `translator-agent`.
   - **Select resource(s)** : Select the **Custom** tab.
   - **Conditions** : In the condition editor, enter:

     ```text
     destination.agent_registry.endpoint.name == 'projects/9876543210/locations/us-central1/endpoints/translation-service'
     ```
5. To save the rule, click **Save**.
6. To create the policy, click **Create**.

When you click **Create**, IAM automatically binds the policy
to the selected project.

### gcloud

The following example shows an IAM allow policy that allows
an agent to access a registered service endpoint:

```json
[
  {
    "description": "Allow translator agent access to registered translation endpoint",
    "effect": "ALLOW",
    "principals": [
      "principal://agents.global.org-123456789012.system.id.goog/resources/aiplatform/projects/9876543210/locations/us-central1/reasoningEngines/translator-agent"
    ],
    "operation": {
      "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
    },
    "conditions": {
      "iap.googleapis.com": {
        "expression": "destination.agent_registry.endpoint.name == 'projects/9876543210/locations/us-central1/endpoints/translation-service'"
      }
    }
  }
]
```

To activate the policy, [bind the UAP to a target
resource](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#bind-uap).

### REST API

To create an IAM allow policy that allows an agent to access a
registered service endpoint, do the following:

1. Save the following to a JSON-formatted policy file named
   `agent-access-policy.json`:

   ```json
   {
     "details": {
       "rules": [
         {
           "description": "Allow translator agent access to registered translation endpoint",
           "effect": "ALLOW",
           "principals": [
             "principal://agents.global.org-123456789012.system.id.goog/resources/aiplatform/projects/9876543210/locations/us-central1/reasoningEngines/translator-agent"
           ],
           "operation": {
             "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
           },
           "conditions": {
             "iap.googleapis.com": {
               "expression": "destination.agent_registry.endpoint.name == 'projects/9876543210/locations/us-central1/endpoints/translation-service'"
             }
           }
         }
       ]
     }
   }
   ```
2. To create the policy, run the following `curl` command:

   ```sh
   curl -X POST \
   "https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies?accessPolicyId=POLICY_NAME" \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   -d @agent-access-policy.json
   ```

   Replace the following:
   - `PROJECT_ID`: the project ID
   - `POLICY_NAME`: the policy name

To activate the policy, [bind the UAP to a target
resource](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#bind-uap).

#### Agent-to-endpoint CEL attributes

The following table describes the CEL attributes that you can use in an
agent-to-endpoint policy condition:
Attribute Details `destination.agent_registry.endpoint.name` Value type String Supported values Endpoint resource name (`projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_NAME`) Supported operations `==`, `!=`, `in`

### Create an agent-to-unregistered endpoint UAP

An agent-to-unregistered endpoint policy allows an agent to access external,
third-party APIs and endpoints that aren't registered in
Agent Registry.

> [!CAUTION]
> **Caution:** Don't use wildcard or unanchored egress rules in
> production:
>
> - **Scope every unregistered allow rule to an explicit domain
>   allowlist** : Never allow `destination.is_registered == false` without restricting `destination.unregistered.host`. Prefer an exact hostname list (`destination.unregistered.host in
>   ['api.example-ocr.com', 'ocr.example-ocr.com']`). If you match subdomains with `endsWith()`, always include a leading period and explicitly check the apex domain---for example, `(destination.unregistered.host == 'example-ocr.com' ||
>   destination.unregistered.host.endsWith('.example-ocr.com'))`---so that lookalike domains such as `untrusted-example-ocr.com` don't match.
> - **Anchor path prefixes at a slash boundary** : Check `(destination.unregistered.path == '/v2/process' ||
>   destination.unregistered.path.startsWith('/v2/process/'))` rather than an unanchored `startsWith('/v2/process')`, which also matches sibling paths such as `/v2/process-admin`.
> - **Don't create a blanket `DENY` rule on
>   `destination.is_registered == false`** : Agent Gateway already enforces default-deny when no `ALLOW` rule matches, and an explicit blanket `DENY` rule overrides `ALLOW` rules and blocks essential runtime telemetry such as `telemetry.mtls.googleapis.com`.

### Console

To create an agent-to-unregistered endpoint policy with a scoped domain
allowlist in the Google Cloud console, do the following:

1.
   In the Google Cloud console, go to the **Policies** page:


   [Go to Policies](https://console.cloud.google.com/agent-platform/policies/iam)
2. In the project selector, select the project that contains the agent gateways that will use the UAP.
3. In **Policy details** , select a policy or create a new one. If you're creating a new policy, enter a policy name---for example, `allow-ocr-api-access`.
4. In **Add Rules** , configure the rule:
   - **Rule description** : `Allow POST access to scoped OCR domain allowlist`
   - **Rule effect** : **Allow**
   - **Select principals** : Select the agent principal (for example, `my-ae-agent`).
   - **Select resource(s)** : Select the **Custom** tab.
   - **Conditions** : In the condition editor, enter:

     ```text
     (destination.is_registered == false) && (destination.unregistered.host in ['api.example-ocr.com', 'ocr.example-ocr.com']) && ((destination.unregistered.path == '/v2/process') || destination.unregistered.path.startsWith('/v2/process/')) && (destination.unregistered.method == 'POST')
     ```
5. To save the rule, click **Save**.
6. To create the policy, click **Create**.

When you click **Create**, IAM automatically binds the policy
to the selected project.

### gcloud

The following example shows a UAP that allows an agent
to send `POST` requests only to an explicit domain allowlist
(`api.example-ocr.com` and `ocr.example-ocr.com`) under the `/v2/process`
path:

```json
[
  {
    "description": "Allow POST access to scoped OCR domain allowlist",
    "effect": "ALLOW",
    "principals": [
      "principal://iam.googleapis.com/projects/9876543210/locations/global/workloadIdentityPools/POOL_ID/subject/ns/default/sa/my-ae-agent"
    ],
    "operation": {
      "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
    },
    "conditions": {
      "iap.googleapis.com": {
        "expression": "(destination.is_registered == false) && (destination.unregistered.host in ['api.example-ocr.com', 'ocr.example-ocr.com']) && ((destination.unregistered.path == '/v2/process') || destination.unregistered.path.startsWith('/v2/process/')) && (destination.unregistered.method == 'POST')"
      }
    }
  }
]
```

Replace the following:

- `POOL_ID`: the workload identity pool ID. Depending on your pool type, format the ID as follows:
- **Google-managed pool:** `PROJECT_ID.svc.id.goog`
- **Self-managed pool:** `POOL_NAME.global.POOL_HOST_PROJECT_NUMBER.workload.id.goog`

To activate the policy, [bind the UAP to a target
resource](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#bind-uap).

### REST API

To create a UAP that allows an agent to send `POST`
requests only to an explicit domain allowlist (`api.example-ocr.com` and
`ocr.example-ocr.com`) under the `/v2/process` path, do the following:

1. Save the following to a JSON-formatted policy file named
   `agent-access-policy.json`:

   ```json
   {
     "details": {
       "rules": [
         {
           "description": "Allow POST access to scoped OCR domain allowlist",
           "effect": "ALLOW",
           "principals": [
             "principal://iam.googleapis.com/projects/9876543210/locations/global/workloadIdentityPools/POOL_ID/subject/ns/default/sa/my-ae-agent"
           ],
           "operation": {
             "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
           },
           "conditions": {
             "iap.googleapis.com": {
               "expression": "(destination.is_registered == false) && (destination.unregistered.host in ['api.example-ocr.com', 'ocr.example-ocr.com']) && ((destination.unregistered.path == '/v2/process') || destination.unregistered.path.startsWith('/v2/process/')) && (destination.unregistered.method == 'POST')"
             }
           }
         }
       ]
     }
   }
   ```
2. To create the policy, run the following `curl` command:

   ```sh
   curl -X POST \
   "https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies?accessPolicyId=POLICY_NAME" \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   -d @agent-access-policy.json
   ```

   Replace the following:
   - `POOL_ID`: the workload identity pool ID. Depending on your pool type, format the ID as follows:
   - **Google-managed pool:** `PROJECT_ID.svc.id.goog`
   - **Self-managed pool:** `POOL_NAME.global.POOL_HOST_PROJECT_NUMBER.workload.id.goog`
   - `PROJECT_ID`: the project ID
   - `POLICY_NAME`: the policy name

To activate the policy, [bind the UAP to a target
resource](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#bind-uap).

#### Agent-to-unregistered endpoint CEL attributes

The following table describes the CEL attributes that you can use in an
agent-to-unregistered endpoint policy condition:
Attribute Details `destination.unregistered.host` Value type String Supported values Hostname (for example, `'google.com'`, `'example.com'`) Supported operations `==`, `!=`, `in`, `.startsWith()`, `.endsWith()`, `.contains()` `destination.unregistered.path` Value type String Supported values Request path (for example, `'/admin'`, `'/api/v1'`) Supported operations `==`, `!=`, `in`, `.startsWith()`, `.endsWith()`, `.contains()` `destination.unregistered.method` Value type String Supported values HTTP method (for example, `'get'`, `'post'`, `'put'`, `'delete'`) Supported operations `==`, `!=`, `in`

> [!NOTE]
> **Note:** The `startsWith()`, `endsWith()`,
> and `contains()` functions (or `STARTS_WITH`,
> `ENDS_WITH`, and `CONTAINS`) are supported only for the
> `destination.unregistered.host` and
> `destination.unregistered.path` attributes. Other attributes don't
> support these string functions.

## What's next

- [CEL attributes for UAPs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/cel-attributes-uap.md.txt)
- [Manage IAM UAPs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/manage-iam-policies-uap.md.txt)
- [Audit dry-run policy violations across controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/dry-run-report.md.txt)
- [Troubleshoot IAM UAPs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-iam-policies-uap.md.txt)

Overview

### [Agent Gateway overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt)


Get an overview of Agent Gateway.

Guide

### [Configure content and business policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt)


Learn how to configure content and business policies.

Guide

### [Test policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt#config-agent-to-anywhere)


Learn how to test policies.