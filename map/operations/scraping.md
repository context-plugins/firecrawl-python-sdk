<!-- Generated file — do not edit; regenerated with the SDK. -->

# Scraping — operations

Accessor: `client.scraping` · Source: `firecrawl_api/apis/scraping.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.scraping.cancel_batch_scrape

- **Route**: `DELETE /batch/scrape/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def cancel_batch_scrape(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `BatchScrapeResponse`
- **Returns (raw)**: `ApiResult[BatchScrapeResponse, CancelBatchScrapeErrorBody]`
- **Error**: `CancelBatchScrapeErrorBody` — **Case A (typed)**
- **Error arms**: `BatchScrape404ErrorCancelBatchScrape` [404] · `BatchScrape500ErrorModel` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchScrapeResponse` | `firecrawl_api/models/batch_scrape_response.py` |
| `CancelBatchScrapeErrorBody` | `firecrawl_api/errors/cancel_batch_scrape_error.py` |
| `BatchScrape404ErrorCancelBatchScrape` | `firecrawl_api/models/batch_scrape404_error_cancel_batch_scrape.py` |
| `BatchScrape500ErrorModel` | `firecrawl_api/models/batch_scrape500_error_model.py` |

### client.scraping.get_batch_scrape_errors

- **Route**: `GET /batch/scrape/{id}/errors`
- **Auth**: `bearer_auth`
- **Signature**: `def get_batch_scrape_errors(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `CrawlErrorsResponseObj`
- **Returns (raw)**: `ApiResult[CrawlErrorsResponseObj, GetBatchScrapeErrorsErrorBody]`
- **Error**: `GetBatchScrapeErrorsErrorBody` — **Case A (typed)**
- **Error arms**: `BatchScrapeErrors402ErrorGetBatchScrapeErrors` [402] · `BatchScrapeErrors429ErrorGetBatchScrapeErrors` [429] · `BatchScrapeErrors500ErrorGetBatchScrapeErrors` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CrawlErrorsResponseObj` | `firecrawl_api/models/crawl_errors_response_obj.py` |
| `GetBatchScrapeErrorsErrorBody` | `firecrawl_api/errors/get_batch_scrape_errors_error.py` |
| `BatchScrapeErrors402ErrorGetBatchScrapeErrors` | `firecrawl_api/models/batch_scrape_errors402_error_get_batch_scrape_errors.py` |
| `BatchScrapeErrors429ErrorGetBatchScrapeErrors` | `firecrawl_api/models/batch_scrape_errors429_error_get_batch_scrape_errors.py` |
| `BatchScrapeErrors500ErrorGetBatchScrapeErrors` | `firecrawl_api/models/batch_scrape_errors500_error_get_batch_scrape_errors.py` |

### client.scraping.get_batch_scrape_status

- **Route**: `GET /batch/scrape/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_batch_scrape_status(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `BatchScrapeStatusResponseObj`
- **Returns (raw)**: `ApiResult[BatchScrapeStatusResponseObj, GetBatchScrapeStatusErrorBody]`
- **Error**: `GetBatchScrapeStatusErrorBody` — **Case A (typed)**
- **Error arms**: `BatchScrape402ErrorModel` [402] · `BatchScrape429ErrorModel` [429] · `BatchScrape500ErrorModel` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchScrapeStatusResponseObj` | `firecrawl_api/models/batch_scrape_status_response_obj.py` |
| `GetBatchScrapeStatusErrorBody` | `firecrawl_api/errors/get_batch_scrape_status_error.py` |
| `BatchScrape402ErrorModel` | `firecrawl_api/models/batch_scrape402_error_model.py` |
| `BatchScrape429ErrorModel` | `firecrawl_api/models/batch_scrape429_error_model.py` |
| `BatchScrape500ErrorModel` | `firecrawl_api/models/batch_scrape500_error_model.py` |

### client.scraping.get_scrape_status

- **Route**: `GET /scrape/{jobId}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_scrape_status(job_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `jobId`
- **Returns (parsed)**: `ScrapeResponse`
- **Returns (raw)**: `ApiResult[ScrapeResponse, GetScrapeStatusErrorBody]`
- **Error**: `GetScrapeStatusErrorBody` — **Case A (typed)**
- **Error arms**: `Scrape402ErrorGetScrapeStatusModel` [402] · `Scrape429ErrorGetScrapeStatusModel` [429] · `Scrape500ErrorGetScrapeStatusModel` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ScrapeResponse` | `firecrawl_api/models/scrape_response.py` |
| `GetScrapeStatusErrorBody` | `firecrawl_api/errors/get_scrape_status_error.py` |
| `Scrape402ErrorGetScrapeStatusModel` | `firecrawl_api/models/scrape402_error_get_scrape_status_model.py` |
| `Scrape429ErrorGetScrapeStatusModel` | `firecrawl_api/models/scrape429_error_get_scrape_status_model.py` |
| `Scrape500ErrorGetScrapeStatusModel` | `firecrawl_api/models/scrape500_error_get_scrape_status_model.py` |

### client.scraping.interact_with_scrape_browser_session

- **Route**: `POST /scrape/{jobId}/interact`
- **Auth**: `bearer_auth`
- **Signature**: `def interact_with_scrape_browser_session(job_id: UUID, body: ScrapeInteractRequest | ScrapeInteractRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`, `body`
- **Params**: `job_id` — path `jobId` · `body` — JSON body
- **Returns (parsed)**: `ScrapeInteractResponse`
- **Returns (raw)**: `ApiResult[ScrapeInteractResponse, InteractWithScrapeBrowserSessionErrorBody]`
- **Error**: `InteractWithScrapeBrowserSessionErrorBody` — **Case A (typed)**
- **Error arms**: `ScrapeInteract400ErrorInteractWithScrapeBrowserSession` [400] · `ScrapeInteract402ErrorInteractWithScrapeBrowserSession` [402] · `ScrapeInteract403ErrorModel` [403] · `ScrapeInteract404ErrorModel` [404] · `ScrapeInteract409ErrorInteractWithScrapeBrowserSession` [409] · `ScrapeInteract410ErrorInteractWithScrapeBrowserSession` [410] · `ScrapeInteract429ErrorInteractWithScrapeBrowserSession` [429] · `ScrapeInteract502ErrorInteractWithScrapeBrowserSession` [502] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ScrapeInteractRequest` | `firecrawl_api/models/scrape_interact_request.py` |
| `ScrapeInteractRequestDict` | `firecrawl_api/models/scrape_interact_request.py` |
| `ScrapeInteractResponse` | `firecrawl_api/models/scrape_interact_response.py` |
| `InteractWithScrapeBrowserSessionErrorBody` | `firecrawl_api/errors/interact_with_scrape_browser_session_error.py` |
| `ScrapeInteract400ErrorInteractWithScrapeBrowserSession` | `firecrawl_api/models/scrape_interact400_error_interact_with_scrape_browser_session.py` |
| `ScrapeInteract402ErrorInteractWithScrapeBrowserSession` | `firecrawl_api/models/scrape_interact402_error_interact_with_scrape_browser_session.py` |
| `ScrapeInteract403ErrorModel` | `firecrawl_api/models/scrape_interact403_error_model.py` |
| `ScrapeInteract404ErrorModel` | `firecrawl_api/models/scrape_interact404_error_model.py` |
| `ScrapeInteract409ErrorInteractWithScrapeBrowserSession` | `firecrawl_api/models/scrape_interact409_error_interact_with_scrape_browser_session.py` |
| `ScrapeInteract410ErrorInteractWithScrapeBrowserSession` | `firecrawl_api/models/scrape_interact410_error_interact_with_scrape_browser_session.py` |
| `ScrapeInteract429ErrorInteractWithScrapeBrowserSession` | `firecrawl_api/models/scrape_interact429_error_interact_with_scrape_browser_session.py` |
| `ScrapeInteract502ErrorInteractWithScrapeBrowserSession` | `firecrawl_api/models/scrape_interact502_error_interact_with_scrape_browser_session.py` |

### client.scraping.parse_file

- **Route**: `POST /parse`
- **Auth**: `bearer_auth`
- **Signature**: `def parse_file(file: FileInput, *, options: ParseOptions | ParseOptionsDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `file`
- **Params**: `file` — multipart file · `options` — multipart JSON part
- **Returns (parsed)**: `ScrapeResponse`
- **Returns (raw)**: `ApiResult[ScrapeResponse, ParseFileErrorBody]`
- **Error**: `ParseFileErrorBody` — **Case A (typed)**
- **Error arms**: `Parse400ErrorParseFile` [400] · `Parse402ErrorParseFile` [402] · `Parse429ErrorParseFile` [429] · `Parse500ErrorParseFile` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ParseOptions` | `firecrawl_api/models/parse_options.py` |
| `ParseOptionsDict` | `firecrawl_api/models/parse_options.py` |
| `ScrapeResponse` | `firecrawl_api/models/scrape_response.py` |
| `ParseFileErrorBody` | `firecrawl_api/errors/parse_file_error.py` |
| `Parse400ErrorParseFile` | `firecrawl_api/models/parse400_error_parse_file.py` |
| `Parse402ErrorParseFile` | `firecrawl_api/models/parse402_error_parse_file.py` |
| `Parse429ErrorParseFile` | `firecrawl_api/models/parse429_error_parse_file.py` |
| `Parse500ErrorParseFile` | `firecrawl_api/models/parse500_error_parse_file.py` |

### client.scraping.scrape_and_extract_from_url

- **Route**: `POST /scrape`
- **Auth**: `bearer_auth`
- **Signature**: `def scrape_and_extract_from_url(body: ScrapeRequest | ScrapeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ScrapeResponse`
- **Returns (raw)**: `ApiResult[ScrapeResponse, ScrapeAndExtractFromUrlErrorBody]`
- **Error**: `ScrapeAndExtractFromUrlErrorBody` — **Case A (typed)**
- **Error arms**: `Scrape402ErrorScrapeAndExtractFromUrl` [402] · `Scrape429ErrorScrapeAndExtractFromUrl` [429] · `Scrape500ErrorScrapeAndExtractFromUrl` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ScrapeRequest` | `firecrawl_api/models/scrape_request.py` |
| `ScrapeRequestDict` | `firecrawl_api/models/scrape_request.py` |
| `ScrapeResponse` | `firecrawl_api/models/scrape_response.py` |
| `ScrapeAndExtractFromUrlErrorBody` | `firecrawl_api/errors/scrape_and_extract_from_url_error.py` |
| `Scrape402ErrorScrapeAndExtractFromUrl` | `firecrawl_api/models/scrape402_error_scrape_and_extract_from_url.py` |
| `Scrape429ErrorScrapeAndExtractFromUrl` | `firecrawl_api/models/scrape429_error_scrape_and_extract_from_url.py` |
| `Scrape500ErrorScrapeAndExtractFromUrl` | `firecrawl_api/models/scrape500_error_scrape_and_extract_from_url.py` |

### client.scraping.scrape_and_extract_from_urls

- **Route**: `POST /batch/scrape`
- **Auth**: `bearer_auth`
- **Signature**: `def scrape_and_extract_from_urls(body: BatchScrapeRequest | BatchScrapeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchScrapeResponseObj`
- **Returns (raw)**: `ApiResult[BatchScrapeResponseObj, ScrapeAndExtractFromUrlsErrorBody]`
- **Error**: `ScrapeAndExtractFromUrlsErrorBody` — **Case A (typed)**
- **Error arms**: `BatchScrape402ErrorModel` [402] · `BatchScrape429ErrorModel` [429] · `BatchScrape500ErrorModel` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchScrapeRequest` | `firecrawl_api/models/batch_scrape_request.py` |
| `BatchScrapeRequestDict` | `firecrawl_api/models/batch_scrape_request.py` |
| `BatchScrapeResponseObj` | `firecrawl_api/models/batch_scrape_response_obj.py` |
| `ScrapeAndExtractFromUrlsErrorBody` | `firecrawl_api/errors/scrape_and_extract_from_urls_error.py` |
| `BatchScrape402ErrorModel` | `firecrawl_api/models/batch_scrape402_error_model.py` |
| `BatchScrape429ErrorModel` | `firecrawl_api/models/batch_scrape429_error_model.py` |
| `BatchScrape500ErrorModel` | `firecrawl_api/models/batch_scrape500_error_model.py` |

### client.scraping.stop_interactive_scrape_browser_session

- **Route**: `DELETE /scrape/{jobId}/interact`
- **Auth**: `bearer_auth`
- **Signature**: `def stop_interactive_scrape_browser_session(job_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `jobId`
- **Returns (parsed)**: `SuccessResponse`
- **Returns (raw)**: `ApiResult[SuccessResponse, StopInteractiveScrapeBrowserSessionErrorBody]`
- **Error**: `StopInteractiveScrapeBrowserSessionErrorBody` — **Case A (typed)**
- **Error arms**: `ScrapeInteract403ErrorModel` [403] · `ScrapeInteract404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SuccessResponse` | `firecrawl_api/models/success_response.py` |
| `StopInteractiveScrapeBrowserSessionErrorBody` | `firecrawl_api/errors/stop_interactive_scrape_browser_session_error.py` |
| `ScrapeInteract403ErrorModel` | `firecrawl_api/models/scrape_interact403_error_model.py` |
| `ScrapeInteract404ErrorModel` | `firecrawl_api/models/scrape_interact404_error_model.py` |

