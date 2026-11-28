# Method: projects.locations.collections.dataObjects.aggregate

Aggregates data objects.

### HTTP request

`POST https://vectorsearch.googleapis.com/v1beta/{parent}/dataObjects:aggregate`

### Path parameters

| Parameters ||
|---|---|
| `parent` | `string` Required. The resource name of the Collection for which to query. Format: `projects/{project}/locations/{location}/collections/{collection}` |

### Request body

The request body contains data with the following structure:

| JSON representation |
|---|
| ``` { "filter": { object }, "aggregate": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/aggregate#AggregationMethod`) } ``` |

| Fields ||
|---|---|
| `filter` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` Optional. A JSON filter expression, e.g. {"genre": {"$eq": "sci-fi"}}, represented as a google.protobuf.Struct. |
| `aggregate` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/aggregate#AggregationMethod`)`` Required. The aggregation method to apply to the query. |

### Response body

Response message for `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/aggregate#google.cloud.vectorsearch.v1beta.DataObjectSearchService.AggregateDataObjects`.

If successful, the response body contains data with the following structure:

| JSON representation |
|---|
| ``` { "aggregateResults": [ { object } ] } ``` |

| Fields ||
|---|---|
| `aggregateResults[]` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` Output only. The aggregated results of the query. |

### Authorization scopes

Requires the following OAuth scope:

- `https://www.googleapis.com/auth/cloud-platform`

For more information, see the [Authentication Overview](https://docs.cloud.google.com/docs/authentication#authorization-gcp).

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `vectorsearch.dataObjects.query`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).

## AggregationMethod

Aggregation methods.

| Enums ||
|---|---|
| `AGGREGATION_METHOD_UNSPECIFIED` | Should not be used. |
| `COUNT` | Count the number of data objects that match the filter. |