<!-- Generated file — do not edit; regenerated with the SDK. -->

# Support — operations

Accessor: `client.support` · Source: `firecrawl_api/apis/support.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.support.ask_support_agent

- **Route**: `POST /support/ask`
- **Auth**: `bearer_auth`
- **Signature**: `def ask_support_agent(body: SupportAskRequest | SupportAskRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SupportAskResponse`
- **Returns (raw)**: `ApiResult[SupportAskResponse, AskSupportAgentErrorBody]`
- **Error**: `AskSupportAgentErrorBody` — **Case A (typed)**
- **Error arms**: `SupportProxyErrorResponse` [400, 401, 503, 504] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SupportAskRequest` | `firecrawl_api/models/support_ask_request.py` |
| `SupportAskRequestDict` | `firecrawl_api/models/support_ask_request.py` |
| `SupportAskResponse` | `firecrawl_api/models/support_ask_response.py` |
| `AskSupportAgentErrorBody` | `firecrawl_api/errors/ask_support_agent_error.py` |
| `SupportProxyErrorResponse` | `firecrawl_api/models/support_proxy_error_response.py` |

### client.support.search_support_docs

- **Route**: `POST /support/docs-search`
- **Auth**: `bearer_auth`
- **Signature**: `def search_support_docs(body: SupportDocsSearchRequest | SupportDocsSearchRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SupportDocsSearchResponse`
- **Returns (raw)**: `ApiResult[SupportDocsSearchResponse, SearchSupportDocsErrorBody]`
- **Error**: `SearchSupportDocsErrorBody` — **Case A (typed)**
- **Error arms**: `SupportProxyErrorResponse` [400, 401, 503, 504] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SupportDocsSearchRequest` | `firecrawl_api/models/support_docs_search_request.py` |
| `SupportDocsSearchRequestDict` | `firecrawl_api/models/support_docs_search_request.py` |
| `SupportDocsSearchResponse` | `firecrawl_api/models/support_docs_search_response.py` |
| `SearchSupportDocsErrorBody` | `firecrawl_api/errors/search_support_docs_error.py` |
| `SupportProxyErrorResponse` | `firecrawl_api/models/support_proxy_error_response.py` |

