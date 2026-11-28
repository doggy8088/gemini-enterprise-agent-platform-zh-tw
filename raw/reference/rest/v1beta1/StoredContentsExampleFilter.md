# StoredContentsExampleFilter

The metadata filters that will be used to remove or fetch StoredContentsExamples. If a field is unspecified, then no filtering for that field will be applied.
Fields `searchKeys[]` `string` Optional. The search keys for filtering. Only examples with one of the specified search keys (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Example#StoredContentsExample.FIELDS.search_key`) are eligible to be returned.
`functionNames` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExamplesArrayFilter`)`` Optional. The function names for filtering.

| JSON representation |
|---|
| ``` { "searchKeys": [ string ], "functionNames": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExamplesArrayFilter`) } } ``` |