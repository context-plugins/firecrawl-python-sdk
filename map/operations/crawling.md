<!-- Generated file — do not edit; regenerated with the SDK. -->

# Crawling — operations

Accessor: `client.crawling` · Source: `firecrawl_api/apis/crawling.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.crawling.cancel_crawl

- **Route**: `DELETE /crawl/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def cancel_crawl(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `CrawlResponseCancelCrawl`
- **Returns (raw)**: `ApiResult[CrawlResponseCancelCrawl, CancelCrawlErrorBody]`
- **Error**: `CancelCrawlErrorBody` — **Case A (typed)**
- **Error arms**: `Crawl404ErrorCancelCrawl` [404] · `Crawl500ErrorModel` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CrawlResponseCancelCrawl` | `firecrawl_api/models/crawl_response_cancel_crawl.py` |
| `CancelCrawlErrorBody` | `firecrawl_api/errors/cancel_crawl_error.py` |
| `Crawl404ErrorCancelCrawl` | `firecrawl_api/models/crawl404_error_cancel_crawl.py` |
| `Crawl500ErrorModel` | `firecrawl_api/models/crawl500_error_model.py` |

### client.crawling.crawl_params_preview

- **Route**: `POST /crawl/params-preview`
- **Auth**: `bearer_auth`
- **Signature**: `def crawl_params_preview(body: CrawlParamsPreviewRequest | CrawlParamsPreviewRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CrawlParamsPreviewResponse`
- **Returns (raw)**: `ApiResult[CrawlParamsPreviewResponse, CrawlParamsPreviewErrorBody]`
- **Error**: `CrawlParamsPreviewErrorBody` — **Case A (typed)**
- **Error arms**: `CrawlParamsPreview400ErrorCrawlParamsPreview` [400] · `CrawlParamsPreview401ErrorCrawlParamsPreview` [401] · `CrawlParamsPreview500ErrorCrawlParamsPreview` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CrawlParamsPreviewRequest` | `firecrawl_api/models/crawl_params_preview_request.py` |
| `CrawlParamsPreviewRequestDict` | `firecrawl_api/models/crawl_params_preview_request.py` |
| `CrawlParamsPreviewResponse` | `firecrawl_api/models/crawl_params_preview_response.py` |
| `CrawlParamsPreviewErrorBody` | `firecrawl_api/errors/crawl_params_preview_error.py` |
| `CrawlParamsPreview400ErrorCrawlParamsPreview` | `firecrawl_api/models/crawl_params_preview400_error_crawl_params_preview.py` |
| `CrawlParamsPreview401ErrorCrawlParamsPreview` | `firecrawl_api/models/crawl_params_preview401_error_crawl_params_preview.py` |
| `CrawlParamsPreview500ErrorCrawlParamsPreview` | `firecrawl_api/models/crawl_params_preview500_error_crawl_params_preview.py` |

### client.crawling.crawl_urls

- **Route**: `POST /crawl`
- **Auth**: `bearer_auth`
- **Signature**: `def crawl_urls(body: CrawlRequest | CrawlRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CrawlResponse`
- **Returns (raw)**: `ApiResult[CrawlResponse, CrawlUrlsErrorBody]`
- **Error**: `CrawlUrlsErrorBody` — **Case A (typed)**
- **Error arms**: `Crawl402ErrorModel` [402] · `Crawl429ErrorModel` [429] · `Crawl500ErrorModel` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CrawlRequest` | `firecrawl_api/models/crawl_request.py` |
| `CrawlRequestDict` | `firecrawl_api/models/crawl_request.py` |
| `CrawlResponse` | `firecrawl_api/models/crawl_response.py` |
| `CrawlUrlsErrorBody` | `firecrawl_api/errors/crawl_urls_error.py` |
| `Crawl402ErrorModel` | `firecrawl_api/models/crawl402_error_model.py` |
| `Crawl429ErrorModel` | `firecrawl_api/models/crawl429_error_model.py` |
| `Crawl500ErrorModel` | `firecrawl_api/models/crawl500_error_model.py` |

### client.crawling.get_active_crawls

- **Route**: `GET /crawl/active`
- **Auth**: `bearer_auth`
- **Signature**: `def get_active_crawls(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `CrawlActiveResponse`
- **Returns (raw)**: `ApiResult[CrawlActiveResponse, GetActiveCrawlsErrorBody]`
- **Error**: `GetActiveCrawlsErrorBody` — **Case A (typed)**
- **Error arms**: `CrawlActive402ErrorGetActiveCrawls` [402] · `CrawlActive429ErrorGetActiveCrawls` [429] · `CrawlActive500ErrorGetActiveCrawls` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CrawlActiveResponse` | `firecrawl_api/models/crawl_active_response.py` |
| `GetActiveCrawlsErrorBody` | `firecrawl_api/errors/get_active_crawls_error.py` |
| `CrawlActive402ErrorGetActiveCrawls` | `firecrawl_api/models/crawl_active402_error_get_active_crawls.py` |
| `CrawlActive429ErrorGetActiveCrawls` | `firecrawl_api/models/crawl_active429_error_get_active_crawls.py` |
| `CrawlActive500ErrorGetActiveCrawls` | `firecrawl_api/models/crawl_active500_error_get_active_crawls.py` |

### client.crawling.get_crawl_errors

- **Route**: `GET /crawl/{id}/errors`
- **Auth**: `bearer_auth`
- **Signature**: `def get_crawl_errors(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `CrawlErrorsResponseObj`
- **Returns (raw)**: `ApiResult[CrawlErrorsResponseObj, GetCrawlErrorsErrorBody]`
- **Error**: `GetCrawlErrorsErrorBody` — **Case A (typed)**
- **Error arms**: `CrawlErrors402ErrorGetCrawlErrors` [402] · `CrawlErrors429ErrorGetCrawlErrors` [429] · `CrawlErrors500ErrorGetCrawlErrors` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CrawlErrorsResponseObj` | `firecrawl_api/models/crawl_errors_response_obj.py` |
| `GetCrawlErrorsErrorBody` | `firecrawl_api/errors/get_crawl_errors_error.py` |
| `CrawlErrors402ErrorGetCrawlErrors` | `firecrawl_api/models/crawl_errors402_error_get_crawl_errors.py` |
| `CrawlErrors429ErrorGetCrawlErrors` | `firecrawl_api/models/crawl_errors429_error_get_crawl_errors.py` |
| `CrawlErrors500ErrorGetCrawlErrors` | `firecrawl_api/models/crawl_errors500_error_get_crawl_errors.py` |

### client.crawling.get_crawl_status

- **Route**: `GET /crawl/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_crawl_status(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `CrawlStatusResponseObj`
- **Returns (raw)**: `ApiResult[CrawlStatusResponseObj, GetCrawlStatusErrorBody]`
- **Error**: `GetCrawlStatusErrorBody` — **Case A (typed)**
- **Error arms**: `Crawl402ErrorModel` [402] · `Crawl429ErrorModel` [429] · `Crawl500ErrorModel` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CrawlStatusResponseObj` | `firecrawl_api/models/crawl_status_response_obj.py` |
| `GetCrawlStatusErrorBody` | `firecrawl_api/errors/get_crawl_status_error.py` |
| `Crawl402ErrorModel` | `firecrawl_api/models/crawl402_error_model.py` |
| `Crawl429ErrorModel` | `firecrawl_api/models/crawl429_error_model.py` |
| `Crawl500ErrorModel` | `firecrawl_api/models/crawl500_error_model.py` |

