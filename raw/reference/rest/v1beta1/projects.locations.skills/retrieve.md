# Method: skills.retrieve

**Full name**: projects.locations.skills.retrieve

Retrieves skills.

### Endpoint

get `https://{service-endpoint}/v1beta1/{parent}/skills:retrieve`   
Where `{service-endpoint}` is one of the [supported service endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints).

### Path parameters

`parent` `string` Required. The location to retrieve the Skills in. Format: `projects/{project}/locations/{location}`

### Query parameters

`query` `string` Optional. The query to find matching skills.
`topK` `integer` Optional. The maximum number of skills to return. The service may return fewer than this value. If unspecified, at most 10 skills will be returned. The maximum value is 100.

### Request body

The request body must be empty.

### Response body

Response message for `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills/retrieve#google.cloud.aiplatform.v1beta1.SkillRegistryService.RetrieveSkills`.

If successful, the response body contains data with the following structure:
Fields `retrievedSkills[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills/retrieve#RetrievedSkill`)`` Skills ranked by similarity if applicable; otherwise, the order is undefined.

| JSON representation |
|---|
| ``` { "retrievedSkills": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills/retrieve#RetrievedSkill`) } ] } ``` |

## RetrievedSkill

A retrieved skill.
Fields `skillName` `string` The skill resource name. Format: projects/{project}/locations/{location}/skills/{skill}
`description` `string` The skill description.

| JSON representation |
|---|
| ``` { "skillName": string, "description": string } ``` |