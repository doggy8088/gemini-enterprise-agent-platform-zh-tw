# REST Resource: projects.locations.nasJobs.nasTrialDetails

## Resource: NasTrialDetail

Represents a NasTrial details along with its parameters. If there is a corresponding train NasTrial, the train NasTrial is also returned.
Fields `name` `string` Output only. Resource name of the NasTrialDetail.
`parameters` `string` The parameters for the NasJob NasTrial.
`searchTrial` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NasTrial`)`` The requested search NasTrial.
`trainTrial` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NasTrial`)`` The train NasTrial corresponding to `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs.nasTrialDetails#NasTrialDetail.FIELDS.search_trial`. Only populated if `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs.nasTrialDetails#NasTrialDetail.FIELDS.search_trial` is used for training.

| JSON representation |
|---|
| ``` { "name": string, "parameters": string, "searchTrial": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NasTrial`) }, "trainTrial": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NasTrial`) } } ``` |

| ## Methods ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs.nasTrialDetails/get` | Gets a NasTrialDetail. |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs.nasTrialDetails/list` | List top NasTrialDetails of a NasJob. |