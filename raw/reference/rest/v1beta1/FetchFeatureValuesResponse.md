Response message for `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/fetchFeatureValues#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreService.FetchFeatureValues`
Fields `dataKey` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureViewDataKey`)`` The data key associated with this response. Will only be populated for `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/streamingFetchFeatureValues#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreService.StreamingFetchFeatureValues` RPCs.
`format` `Union type` The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `keyValues` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FetchFeatureValuesResponse#FeatureNameValuePairList`)`` feature values in keyvalue format.
`protoStruct` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` feature values in proto Struct format.
End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { "dataKey": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureViewDataKey`) }, // format "keyValues": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FetchFeatureValuesResponse#FeatureNameValuePairList`) }, "protoStruct": { object } // Union type } ``` |

## FeatureNameValuePairList

Response structure in the format of key (feature name) and (feature) value pair.
Fields `features[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FetchFeatureValuesResponse#FeatureNameValuePair`)`` List of feature names and values.

| JSON representation |
|---|
| ``` { "features": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FetchFeatureValuesResponse#FeatureNameValuePair`) } ] } ``` |

## FeatureNameValuePair

feature name \& value pair.
Fields `name` `string` feature short name.
`data` `Union type` The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: `value` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue`)`` feature value.
End of mutually exclusive fields.

| JSON representation |
|---|
| ``` { "name": string, // data "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue`) } // Union type } ``` |