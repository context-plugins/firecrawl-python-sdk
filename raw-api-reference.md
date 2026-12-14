# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [FirecrawlApiClient](firecrawl_api/client.py)

## Account

> Source: [Account](firecrawl_api/apis/account.py)

<details>
<summary><code>def get_activity(*, endpoint: EndpointGetActivityOrStr | None = None, limit: int | None = 50, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TeamActivityResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists your team's recent API activity from the last 24 hours. Returns metadata about each job including the job ID, which can be used with the corresponding GET endpoint (e.g. GET /crawl/{id}) to retrieve full results. Supports cursor-based pagination and filtering by endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account.with_raw_response.get_activity()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TeamActivityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.account.with_raw_response.get_activity()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TeamActivityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>endpoint</code> | <code>[EndpointGetActivityOrStr](firecrawl_api/models/enums/endpoint_get_activity.py) \| None</code> | Filter by endpoint<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results per page<br>**Default**: <code>50</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination. Use the cursor value from the previous response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[TeamActivityResponse](firecrawl_api/models/team_activity_response.py), [RawError](firecrawl_api/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[TeamActivityResponse](firecrawl_api/models/team_activity_response.py)</code> -- Successful response

**On `Failure`**: `error` is <code>[RawError](firecrawl_api/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Agent

> Source: [Agent](firecrawl_api/apis/agent.py)

<details>
<summary><code>def cancel_agent(job_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SuccessResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.agent.with_raw_response.cancel_agent(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.agent.with_raw_response.cancel_agent(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>UUID</code> | The ID of the agent job |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[SuccessResponse](firecrawl_api/models/success_response.py), [RawError](firecrawl_api/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[SuccessResponse](firecrawl_api/models/success_response.py)</code> -- Agent job cancelled successfully

**On `Failure`**: `error` is <code>[RawError](firecrawl_api/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_agent_status(job_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AgentResponseGetAgentStatus, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.agent.with_raw_response.get_agent_status(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AgentResponseGetAgentStatus
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.agent.with_raw_response.get_agent_status(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AgentResponseGetAgentStatus
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>UUID</code> | The ID of the agent job |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[AgentResponseGetAgentStatus](firecrawl_api/models/agent_response_get_agent_status.py), [RawError](firecrawl_api/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[AgentResponseGetAgentStatus](firecrawl_api/models/agent_response_get_agent_status.py)</code> -- Successful response

**On `Failure`**: `error` is <code>[RawError](firecrawl_api/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_agent(body: AgentRequest | AgentRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AgentResponse, StartAgentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.agent.with_raw_response.start_agent(AgentRequest(prompt="some example string"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AgentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartAgentErrorBody
```

**Async**

```python
result = await async_client.agent.with_raw_response.start_agent(AgentRequest(prompt="some example string"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AgentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartAgentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AgentRequest](firecrawl_api/models/agent_request.py) \| [AgentRequestDict](firecrawl_api/models/agent_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[AgentResponse](firecrawl_api/models/agent_response.py), [StartAgentErrorBody](firecrawl_api/errors/start_agent_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AgentResponse](firecrawl_api/models/agent_response.py)</code> -- Agent task started successfully

**On `Failure`**: `error` is <code>[StartAgentErrorBody](firecrawl_api/errors/start_agent_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[Agent402ErrorStartAgent](firecrawl_api/models/agent402_error_start_agent.py)</code> |
| 429 | <code>[Agent429ErrorStartAgent](firecrawl_api/models/agent429_error_start_agent.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Billing

> Source: [Billing](firecrawl_api/apis/billing.py)

<details>
<summary><code>def get_credit_usage(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TeamCreditUsageResponse, GetCreditUsageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.billing.with_raw_response.get_credit_usage()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TeamCreditUsageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCreditUsageErrorBody
```

**Async**

```python
result = await async_client.billing.with_raw_response.get_credit_usage()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TeamCreditUsageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCreditUsageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[TeamCreditUsageResponse](firecrawl_api/models/team_credit_usage_response.py), [GetCreditUsageErrorBody](firecrawl_api/errors/get_credit_usage_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TeamCreditUsageResponse](firecrawl_api/models/team_credit_usage_response.py)</code> -- Successful response

**On `Failure`**: `error` is <code>[GetCreditUsageErrorBody](firecrawl_api/errors/get_credit_usage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[TeamCreditUsage404ErrorGetCreditUsage](firecrawl_api/models/team_credit_usage404_error_get_credit_usage.py)</code> |
| 500 | <code>[TeamCreditUsage500ErrorGetCreditUsage](firecrawl_api/models/team_credit_usage500_error_get_credit_usage.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_historical_credit_usage(*, by_api_key: bool | None = False, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TeamCreditUsageHistoricalResponse, GetHistoricalCreditUsageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.billing.with_raw_response.get_historical_credit_usage()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TeamCreditUsageHistoricalResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetHistoricalCreditUsageErrorBody
```

**Async**

```python
result = await async_client.billing.with_raw_response.get_historical_credit_usage()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TeamCreditUsageHistoricalResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetHistoricalCreditUsageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>by_api_key</code> | <code>bool \| None</code> | Get historical credit usage by API key<br>**Default**: <code>False</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[TeamCreditUsageHistoricalResponse](firecrawl_api/models/team_credit_usage_historical_response.py), [GetHistoricalCreditUsageErrorBody](firecrawl_api/errors/get_historical_credit_usage_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TeamCreditUsageHistoricalResponse](firecrawl_api/models/team_credit_usage_historical_response.py)</code> -- Successful response

**On `Failure`**: `error` is <code>[GetHistoricalCreditUsageErrorBody](firecrawl_api/errors/get_historical_credit_usage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[TeamCreditUsageHistorical500ErrorGetHistoricalCreditUsage](firecrawl_api/models/team_credit_usage_historical500_error_get_historical_credit_usage.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_historical_token_usage(*, by_api_key: bool | None = False, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TeamTokenUsageHistoricalResponse, GetHistoricalTokenUsageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.billing.with_raw_response.get_historical_token_usage()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TeamTokenUsageHistoricalResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetHistoricalTokenUsageErrorBody
```

**Async**

```python
result = await async_client.billing.with_raw_response.get_historical_token_usage()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TeamTokenUsageHistoricalResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetHistoricalTokenUsageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>by_api_key</code> | <code>bool \| None</code> | Get historical token usage by API key<br>**Default**: <code>False</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[TeamTokenUsageHistoricalResponse](firecrawl_api/models/team_token_usage_historical_response.py), [GetHistoricalTokenUsageErrorBody](firecrawl_api/errors/get_historical_token_usage_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TeamTokenUsageHistoricalResponse](firecrawl_api/models/team_token_usage_historical_response.py)</code> -- Successful response

**On `Failure`**: `error` is <code>[GetHistoricalTokenUsageErrorBody](firecrawl_api/errors/get_historical_token_usage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[TeamTokenUsageHistorical500ErrorGetHistoricalTokenUsage](firecrawl_api/models/team_token_usage_historical500_error_get_historical_token_usage.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_token_usage(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TeamTokenUsageResponse, GetTokenUsageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.billing.with_raw_response.get_token_usage()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TeamTokenUsageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTokenUsageErrorBody
```

**Async**

```python
result = await async_client.billing.with_raw_response.get_token_usage()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TeamTokenUsageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTokenUsageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[TeamTokenUsageResponse](firecrawl_api/models/team_token_usage_response.py), [GetTokenUsageErrorBody](firecrawl_api/errors/get_token_usage_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TeamTokenUsageResponse](firecrawl_api/models/team_token_usage_response.py)</code> -- Successful response

**On `Failure`**: `error` is <code>[GetTokenUsageErrorBody](firecrawl_api/errors/get_token_usage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[TeamTokenUsage404ErrorGetTokenUsage](firecrawl_api/models/team_token_usage404_error_get_token_usage.py)</code> |
| 500 | <code>[TeamTokenUsage500ErrorGetTokenUsage](firecrawl_api/models/team_token_usage500_error_get_token_usage.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Crawling

> Source: [Crawling](firecrawl_api/apis/crawling.py)

<details>
<summary><code>def cancel_crawl(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CrawlResponseCancelCrawl, CancelCrawlErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.crawling.with_raw_response.cancel_crawl(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrawlResponseCancelCrawl
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelCrawlErrorBody
```

**Async**

```python
result = await async_client.crawling.with_raw_response.cancel_crawl(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrawlResponseCancelCrawl
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelCrawlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | The ID of the crawl job |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[CrawlResponseCancelCrawl](firecrawl_api/models/crawl_response_cancel_crawl.py), [CancelCrawlErrorBody](firecrawl_api/errors/cancel_crawl_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CrawlResponseCancelCrawl](firecrawl_api/models/crawl_response_cancel_crawl.py)</code> -- Successful cancellation

**On `Failure`**: `error` is <code>[CancelCrawlErrorBody](firecrawl_api/errors/cancel_crawl_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[Crawl404ErrorCancelCrawl](firecrawl_api/models/crawl404_error_cancel_crawl.py)</code> |
| 500 | <code>[Crawl500ErrorModel](firecrawl_api/models/crawl500_error_model.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def crawl_params_preview(body: CrawlParamsPreviewRequest | CrawlParamsPreviewRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CrawlParamsPreviewResponse, CrawlParamsPreviewErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.crawling.with_raw_response.crawl_params_preview(
    CrawlParamsPreviewRequest(url="https://example.com", prompt="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrawlParamsPreviewResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CrawlParamsPreviewErrorBody
```

**Async**

```python
result = await async_client.crawling.with_raw_response.crawl_params_preview(
    CrawlParamsPreviewRequest(url="https://example.com", prompt="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrawlParamsPreviewResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CrawlParamsPreviewErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CrawlParamsPreviewRequest](firecrawl_api/models/crawl_params_preview_request.py) \| [CrawlParamsPreviewRequestDict](firecrawl_api/models/crawl_params_preview_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[CrawlParamsPreviewResponse](firecrawl_api/models/crawl_params_preview_response.py), [CrawlParamsPreviewErrorBody](firecrawl_api/errors/crawl_params_preview_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CrawlParamsPreviewResponse](firecrawl_api/models/crawl_params_preview_response.py)</code> -- Successful response with generated crawl parameters

**On `Failure`**: `error` is <code>[CrawlParamsPreviewErrorBody](firecrawl_api/errors/crawl_params_preview_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CrawlParamsPreview400ErrorCrawlParamsPreview](firecrawl_api/models/crawl_params_preview400_error_crawl_params_preview.py)</code> |
| 401 | <code>[CrawlParamsPreview401ErrorCrawlParamsPreview](firecrawl_api/models/crawl_params_preview401_error_crawl_params_preview.py)</code> |
| 500 | <code>[CrawlParamsPreview500ErrorCrawlParamsPreview](firecrawl_api/models/crawl_params_preview500_error_crawl_params_preview.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def crawl_urls(body: CrawlRequest | CrawlRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CrawlResponse, CrawlUrlsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.crawling.with_raw_response.crawl_urls(CrawlRequest(url="https://example.com"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrawlResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CrawlUrlsErrorBody
```

**Async**

```python
result = await async_client.crawling.with_raw_response.crawl_urls(CrawlRequest(url="https://example.com"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrawlResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CrawlUrlsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CrawlRequest](firecrawl_api/models/crawl_request.py) \| [CrawlRequestDict](firecrawl_api/models/crawl_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[CrawlResponse](firecrawl_api/models/crawl_response.py), [CrawlUrlsErrorBody](firecrawl_api/errors/crawl_urls_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CrawlResponse](firecrawl_api/models/crawl_response.py)</code> -- Successful response

**On `Failure`**: `error` is <code>[CrawlUrlsErrorBody](firecrawl_api/errors/crawl_urls_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[Crawl402ErrorModel](firecrawl_api/models/crawl402_error_model.py)</code> |
| 429 | <code>[Crawl429ErrorModel](firecrawl_api/models/crawl429_error_model.py)</code> |
| 500 | <code>[Crawl500ErrorModel](firecrawl_api/models/crawl500_error_model.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_active_crawls(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CrawlActiveResponse, GetActiveCrawlsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.crawling.with_raw_response.get_active_crawls()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrawlActiveResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetActiveCrawlsErrorBody
```

**Async**

```python
result = await async_client.crawling.with_raw_response.get_active_crawls()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrawlActiveResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetActiveCrawlsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[CrawlActiveResponse](firecrawl_api/models/crawl_active_response.py), [GetActiveCrawlsErrorBody](firecrawl_api/errors/get_active_crawls_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CrawlActiveResponse](firecrawl_api/models/crawl_active_response.py)</code> -- Successful response

**On `Failure`**: `error` is <code>[GetActiveCrawlsErrorBody](firecrawl_api/errors/get_active_crawls_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[CrawlActive402ErrorGetActiveCrawls](firecrawl_api/models/crawl_active402_error_get_active_crawls.py)</code> |
| 429 | <code>[CrawlActive429ErrorGetActiveCrawls](firecrawl_api/models/crawl_active429_error_get_active_crawls.py)</code> |
| 500 | <code>[CrawlActive500ErrorGetActiveCrawls](firecrawl_api/models/crawl_active500_error_get_active_crawls.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_crawl_errors(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CrawlErrorsResponseObj, GetCrawlErrorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.crawling.with_raw_response.get_crawl_errors(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrawlErrorsResponseObj
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCrawlErrorsErrorBody
```

**Async**

```python
result = await async_client.crawling.with_raw_response.get_crawl_errors(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrawlErrorsResponseObj
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCrawlErrorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | The ID of the crawl job |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[CrawlErrorsResponseObj](firecrawl_api/models/crawl_errors_response_obj.py), [GetCrawlErrorsErrorBody](firecrawl_api/errors/get_crawl_errors_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CrawlErrorsResponseObj](firecrawl_api/models/crawl_errors_response_obj.py)</code> -- Successful response

**On `Failure`**: `error` is <code>[GetCrawlErrorsErrorBody](firecrawl_api/errors/get_crawl_errors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[CrawlErrors402ErrorGetCrawlErrors](firecrawl_api/models/crawl_errors402_error_get_crawl_errors.py)</code> |
| 429 | <code>[CrawlErrors429ErrorGetCrawlErrors](firecrawl_api/models/crawl_errors429_error_get_crawl_errors.py)</code> |
| 500 | <code>[CrawlErrors500ErrorGetCrawlErrors](firecrawl_api/models/crawl_errors500_error_get_crawl_errors.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_crawl_status(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CrawlStatusResponseObj, GetCrawlStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.crawling.with_raw_response.get_crawl_status(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrawlStatusResponseObj
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCrawlStatusErrorBody
```

**Async**

```python
result = await async_client.crawling.with_raw_response.get_crawl_status(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrawlStatusResponseObj
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCrawlStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | The ID of the crawl job |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[CrawlStatusResponseObj](firecrawl_api/models/crawl_status_response_obj.py), [GetCrawlStatusErrorBody](firecrawl_api/errors/get_crawl_status_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CrawlStatusResponseObj](firecrawl_api/models/crawl_status_response_obj.py)</code> -- Successful response

**On `Failure`**: `error` is <code>[GetCrawlStatusErrorBody](firecrawl_api/errors/get_crawl_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[Crawl402ErrorModel](firecrawl_api/models/crawl402_error_model.py)</code> |
| 429 | <code>[Crawl429ErrorModel](firecrawl_api/models/crawl429_error_model.py)</code> |
| 500 | <code>[Crawl500ErrorModel](firecrawl_api/models/crawl500_error_model.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Developer

> Source: [Developer](firecrawl_api/apis/developer.py)

<details>
<summary><code>def developer_search(query: str, *, k: int | None = 10, types: list[TypesDocOrStr] | None = None, repos: list[str] | None = None, sources: list[str] | None = None, skills: SkillsOrStr | None = None, passages: int | None = 1, language: str | None = None, topic: str | None = None, license_: str | None = None, min_stars: int | None = None, max_stars: int | None = None, archived: bool | None = None, fork: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeveloperSearchResponse, DeveloperSearchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.developer.with_raw_response.developer_search(
    "some example string", language="Rust", topic="async", license_="MIT"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeveloperSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeveloperSearchErrorBody
```

**Async**

```python
result = await async_client.developer.with_raw_response.developer_search(
    "some example string", language="Rust", topic="async", license_="MIT"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeveloperSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeveloperSearchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>query</code> | <code>str</code> | Natural-language question or search phrase. |
| <code>k</code> | <code>int \| None</code> | Number of ranked results to return.<br>**Default**: <code>10</code> |
| <code>types</code> | <code>list&#91;[TypesDocOrStr](firecrawl_api/models/enums/types_doc.py)&#93; \| None</code> | Result kinds to search. Defaults to all four. Accepts a repeated parameter (`types=issue&types=pull_request`) or one comma-separated value (`types=issue,pull_request`).<br>**Default**: <code>None</code> |
| <code>repos</code> | <code>list&#91;str&#93; \| None</code> | Repository slugs to scope the repository half of the index to, such as `firecrawl/firecrawl`. Applies to the `issue`, `pull_request`, and `readme` types only. Sent together with `sources`, the two halves are combined rather than intersected, so matching results come back from either. Returns 400 when no repository type is in `types`, reporting that `repos` cannot match any requested type and that you should add repository types or drop `repos`.<br>**Default**: <code>None</code> |
| <code>sources</code> | <code>list&#91;str&#93; \| None</code> | Documentation source ids to scope the documentation half to, at most 20. Applies to the `doc` type only. Not a fixed enum: ids reflect the documentation sites in the index and the set grows over time, so confirm an id resolves by sending it and reading the `sources` array on the response. Returns 400 with `sources cannot match any requested type; add doc or drop sources` when `doc` is not in `types`.<br>**Default**: <code>None</code> |
| <code>skills</code> | <code>[SkillsOrStr](firecrawl_api/models/enums/skills.py) \| None</code> | Set to `only` to limit the search to indexed agent-skill files.<br>**Default**: <code>None</code> |
| <code>passages</code> | <code>int \| None</code> | Matched passages to return per result.<br>**Default**: <code>1</code> |
| <code>language</code> | <code>str \| None</code> | Repository primary language, such as `Rust`. Applies to repository results only; sending it with no `sources` scope returns no `doc` results. See [how the repository filters scope a search](/api-reference/endpoint/developer-search#how-the-repository-filters-scope-a-search).<br>**Default**: <code>None</code> |
| <code>topic</code> | <code>str \| None</code> | Repository topic, such as `async`. Applies to repository results only; sending it with no `sources` scope returns no `doc` results.<br>**Default**: <code>None</code> |
| <code>license_</code> | <code>str \| None</code> | Repository license, such as `MIT`. Applies to repository results only; sending it with no `sources` scope returns no `doc` results.<br>**Default**: <code>None</code> |
| <code>min_stars</code> | <code>int \| None</code> | Lower bound on repository stars. Applies to repository results only; sending it with no `sources` scope returns no `doc` results.<br>**Default**: <code>None</code> |
| <code>max_stars</code> | <code>int \| None</code> | Upper bound on repository stars. Applies to repository results only; sending it with no `sources` scope returns no `doc` results.<br>**Default**: <code>None</code> |
| <code>archived</code> | <code>bool \| None</code> | Include or exclude archived repositories. Applies to repository results only; sending it with no `sources` scope returns no `doc` results.<br>**Default**: <code>None</code> |
| <code>fork</code> | <code>bool \| None</code> | Include or exclude forks. Applies to repository results only; sending it with no `sources` scope returns no `doc` results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[DeveloperSearchResponse](firecrawl_api/models/developer_search_response.py), [DeveloperSearchErrorBody](firecrawl_api/errors/developer_search_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeveloperSearchResponse](firecrawl_api/models/developer_search_response.py)</code> -- Ranked developer results with matched passages.

**On `Failure`**: `error` is <code>[DeveloperSearchErrorBody](firecrawl_api/errors/developer_search_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429, 500 | <code>[RawError](firecrawl_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def developer_search_post(body: SearchDeveloperRequest | SearchDeveloperRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeveloperSearchResponse, DeveloperSearchPostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.developer.with_raw_response.developer_search_post(
    SearchDeveloperRequest(query="how do I configure retries", k=10, types=[TypesDoc.ISSUE, TypesDoc.PULL_REQUEST])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeveloperSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeveloperSearchPostErrorBody
```

**Async**

```python
result = await async_client.developer.with_raw_response.developer_search_post(
    SearchDeveloperRequest(query="how do I configure retries", k=10, types=[TypesDoc.ISSUE, TypesDoc.PULL_REQUEST])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeveloperSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeveloperSearchPostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SearchDeveloperRequest](firecrawl_api/models/search_developer_request.py) \| [SearchDeveloperRequestDict](firecrawl_api/models/search_developer_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[DeveloperSearchResponse](firecrawl_api/models/developer_search_response.py), [DeveloperSearchPostErrorBody](firecrawl_api/errors/developer_search_post_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeveloperSearchResponse](firecrawl_api/models/developer_search_response.py)</code> -- Ranked developer results with matched passages.

**On `Failure`**: `error` is <code>[DeveloperSearchPostErrorBody](firecrawl_api/errors/developer_search_post_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429, 500 | <code>[RawError](firecrawl_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Extraction

> Source: [Extraction](firecrawl_api/apis/extraction.py)

<details>
<summary><code>def extract_data(body: ExtractRequest | ExtractRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ExtractResponse, ExtractDataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.extraction.with_raw_response.extract_data(ExtractRequest(urls=["https://example.com"]))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ExtractResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExtractDataErrorBody
```

**Async**

```python
result = await async_client.extraction.with_raw_response.extract_data(ExtractRequest(urls=["https://example.com"]))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ExtractResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExtractDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ExtractRequest](firecrawl_api/models/extract_request.py) \| [ExtractRequestDict](firecrawl_api/models/extract_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[ExtractResponse](firecrawl_api/models/extract_response.py), [ExtractDataErrorBody](firecrawl_api/errors/extract_data_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ExtractResponse](firecrawl_api/models/extract_response.py)</code> -- Successful extraction

**On `Failure`**: `error` is <code>[ExtractDataErrorBody](firecrawl_api/errors/extract_data_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[Extract400ErrorExtractData](firecrawl_api/models/extract400_error_extract_data.py)</code> |
| 500 | <code>[Extract500ErrorExtractData](firecrawl_api/models/extract500_error_extract_data.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_extract_status(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ExtractStatusResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.extraction.with_raw_response.get_extract_status(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ExtractStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.extraction.with_raw_response.get_extract_status(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ExtractStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | The ID of the extract job |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[ExtractStatusResponse](firecrawl_api/models/extract_status_response.py), [RawError](firecrawl_api/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[ExtractStatusResponse](firecrawl_api/models/extract_status_response.py)</code> -- Successful response

**On `Failure`**: `error` is <code>[RawError](firecrawl_api/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Feedback

> Source: [Feedback](firecrawl_api/apis/feedback.py)

<details>
<summary><code>def submit_endpoint_feedback(body: EndpointFeedbackRequest | EndpointFeedbackRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[FeedbackResponse, SubmitEndpointFeedbackErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.feedback.with_raw_response.submit_endpoint_feedback(
    EndpointFeedbackRequest(
        rating=Rating.GOOD, endpoint=Endpoint.SEARCH, job_id=UUID("00000000-0000-0000-0000-000000000000")
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FeedbackResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitEndpointFeedbackErrorBody
```

**Async**

```python
result = await async_client.feedback.with_raw_response.submit_endpoint_feedback(
    EndpointFeedbackRequest(
        rating=Rating.GOOD, endpoint=Endpoint.SEARCH, job_id=UUID("00000000-0000-0000-0000-000000000000")
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FeedbackResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitEndpointFeedbackErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EndpointFeedbackRequest](firecrawl_api/models/endpoint_feedback_request.py) \| [EndpointFeedbackRequestDict](firecrawl_api/models/endpoint_feedback_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[FeedbackResponse](firecrawl_api/models/feedback_response.py), [SubmitEndpointFeedbackErrorBody](firecrawl_api/errors/submit_endpoint_feedback_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[FeedbackResponse](firecrawl_api/models/feedback_response.py)</code> -- Feedback recorded

**On `Failure`**: `error` is <code>[SubmitEndpointFeedbackErrorBody](firecrawl_api/errors/submit_endpoint_feedback_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 500 | <code>[FeedbackErrorResponse](firecrawl_api/models/feedback_error_response.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def submit_search_feedback(job_id: UUID, body: SearchFeedbackRequest | SearchFeedbackRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[FeedbackResponse, SubmitSearchFeedbackErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.feedback.with_raw_response.submit_search_feedback(
    UUID("00000000-0000-0000-0000-000000000000"), SearchFeedbackRequest(rating=Rating.GOOD)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FeedbackResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitSearchFeedbackErrorBody
```

**Async**

```python
result = await async_client.feedback.with_raw_response.submit_search_feedback(
    UUID("00000000-0000-0000-0000-000000000000"), SearchFeedbackRequest(rating=Rating.GOOD)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FeedbackResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitSearchFeedbackErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>UUID</code> | Search job id returned by /search. |
| <code>body</code> | <code>[SearchFeedbackRequest](firecrawl_api/models/search_feedback_request.py) \| [SearchFeedbackRequestDict](firecrawl_api/models/search_feedback_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[FeedbackResponse](firecrawl_api/models/feedback_response.py), [SubmitSearchFeedbackErrorBody](firecrawl_api/errors/submit_search_feedback_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[FeedbackResponse](firecrawl_api/models/feedback_response.py)</code> -- Feedback recorded

**On `Failure`**: `error` is <code>[SubmitSearchFeedbackErrorBody](firecrawl_api/errors/submit_search_feedback_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 500 | <code>[FeedbackErrorResponse](firecrawl_api/models/feedback_error_response.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Interact

> Source: [Interact](firecrawl_api/apis/interact.py)

<details>
<summary><code>def create_browser_session(body: InteractRequest | InteractRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[InteractResponse, CreateBrowserSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.interact.with_raw_response.create_browser_session(InteractRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InteractResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBrowserSessionErrorBody
```

**Async**

```python
result = await async_client.interact.with_raw_response.create_browser_session(InteractRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InteractResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBrowserSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[InteractRequest](firecrawl_api/models/interact_request.py) \| [InteractRequestDict](firecrawl_api/models/interact_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[InteractResponse](firecrawl_api/models/interact_response.py), [CreateBrowserSessionErrorBody](firecrawl_api/errors/create_browser_session_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[InteractResponse](firecrawl_api/models/interact_response.py)</code> -- Interact session created successfully

**On `Failure`**: `error` is <code>[CreateBrowserSessionErrorBody](firecrawl_api/errors/create_browser_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[Interact402ErrorModel](firecrawl_api/models/interact402_error_model.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_browser_session(session_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[InteractResponseDeleteBrowserSession, DeleteBrowserSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.interact.with_raw_response.delete_browser_session("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InteractResponseDeleteBrowserSession
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBrowserSessionErrorBody
```

**Async**

```python
result = await async_client.interact.with_raw_response.delete_browser_session("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InteractResponseDeleteBrowserSession
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBrowserSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>session_id</code> | <code>str</code> | The interact session ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[InteractResponseDeleteBrowserSession](firecrawl_api/models/interact_response_delete_browser_session.py), [DeleteBrowserSessionErrorBody](firecrawl_api/errors/delete_browser_session_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[InteractResponseDeleteBrowserSession](firecrawl_api/models/interact_response_delete_browser_session.py)</code> -- Interact session deleted successfully

**On `Failure`**: `error` is <code>[DeleteBrowserSessionErrorBody](firecrawl_api/errors/delete_browser_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[Interact402ErrorModel](firecrawl_api/models/interact402_error_model.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def execute_browser_code(session_id: str, body: InteractExecuteRequest | InteractExecuteRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[InteractExecuteResponse, ExecuteBrowserCodeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.interact.with_raw_response.execute_browser_code(
    "some example string", InteractExecuteRequest(code="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InteractExecuteResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteBrowserCodeErrorBody
```

**Async**

```python
result = await async_client.interact.with_raw_response.execute_browser_code(
    "some example string", InteractExecuteRequest(code="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InteractExecuteResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteBrowserCodeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>session_id</code> | <code>str</code> | The interact session ID |
| <code>body</code> | <code>[InteractExecuteRequest](firecrawl_api/models/interact_execute_request.py) \| [InteractExecuteRequestDict](firecrawl_api/models/interact_execute_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[InteractExecuteResponse](firecrawl_api/models/interact_execute_response.py), [ExecuteBrowserCodeErrorBody](firecrawl_api/errors/execute_browser_code_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[InteractExecuteResponse](firecrawl_api/models/interact_execute_response.py)</code> -- Code executed successfully

**On `Failure`**: `error` is <code>[ExecuteBrowserCodeErrorBody](firecrawl_api/errors/execute_browser_code_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[InteractExecute402ErrorExecuteBrowserCode](firecrawl_api/models/interact_execute402_error_execute_browser_code.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_browser_sessions(*, status: StatusDestroyedOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[InteractResponseListBrowserSessions, ListBrowserSessionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.interact.with_raw_response.list_browser_sessions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InteractResponseListBrowserSessions
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBrowserSessionsErrorBody
```

**Async**

```python
result = await async_client.interact.with_raw_response.list_browser_sessions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InteractResponseListBrowserSessions
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBrowserSessionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>[StatusDestroyedOrStr](firecrawl_api/models/enums/status_destroyed.py) \| None</code> | Filter sessions by status<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[InteractResponseListBrowserSessions](firecrawl_api/models/interact_response_list_browser_sessions.py), [ListBrowserSessionsErrorBody](firecrawl_api/errors/list_browser_sessions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[InteractResponseListBrowserSessions](firecrawl_api/models/interact_response_list_browser_sessions.py)</code> -- List of interact sessions

**On `Failure`**: `error` is <code>[ListBrowserSessionsErrorBody](firecrawl_api/errors/list_browser_sessions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[Interact402ErrorModel](firecrawl_api/models/interact402_error_model.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MappingApi

> Source: [MappingApi](firecrawl_api/apis/mapping_api.py)

<details>
<summary><code>def map_urls(body: MapRequest | MapRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[MapResponse, MapUrlsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mapping_api.with_raw_response.map_urls(MapRequest(url="https://example.com"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MapResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MapUrlsErrorBody
```

**Async**

```python
result = await async_client.mapping_api.with_raw_response.map_urls(MapRequest(url="https://example.com"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MapResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MapUrlsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MapRequest](firecrawl_api/models/map_request.py) \| [MapRequestDict](firecrawl_api/models/map_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[MapResponse](firecrawl_api/models/map_response.py), [MapUrlsErrorBody](firecrawl_api/errors/map_urls_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[MapResponse](firecrawl_api/models/map_response.py)</code> -- Successful response

**On `Failure`**: `error` is <code>[MapUrlsErrorBody](firecrawl_api/errors/map_urls_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[Map402ErrorMapUrls](firecrawl_api/models/map402_error_map_urls.py)</code> |
| 429 | <code>[Map429ErrorMapUrls](firecrawl_api/models/map429_error_map_urls.py)</code> |
| 500 | <code>[Map500ErrorMapUrls](firecrawl_api/models/map500_error_map_urls.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Miscellaneous

> Source: [Miscellaneous](firecrawl_api/apis/miscellaneous.py)

<details>
<summary><code>def get_queue_status(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TeamQueueStatusResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.miscellaneous.with_raw_response.get_queue_status()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TeamQueueStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.miscellaneous.with_raw_response.get_queue_status()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TeamQueueStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[TeamQueueStatusResponse](firecrawl_api/models/team_queue_status_response.py), [RawError](firecrawl_api/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[TeamQueueStatusResponse](firecrawl_api/models/team_queue_status_response.py)</code> -- Successful response

**On `Failure`**: `error` is <code>[RawError](firecrawl_api/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Monitoring

> Source: [Monitoring](firecrawl_api/apis/monitoring.py)

<details>
<summary><code>def create_monitor(body: MonitorCreateRequest | MonitorCreateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[MonitorResponse, CreateMonitorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.monitoring.with_raw_response.create_monitor(
    MonitorCreateRequest(
        name="Blog monitor",
        schedule=MonitorSchedule(text="every 30 minutes", timezone="UTC"),
        notification=MonitorNotification(
            email=Email(enabled=True, recipients=["alerts@example.com"], include_diffs=True)
        ),
        targets=[ScrapeTarget(type_=Type.SCRAPE, urls=["https://example.com/blog"])],
        goal="Notify me when a new blog post is published or the headline changes",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MonitorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMonitorErrorBody
```

**Async**

```python
result = await async_client.monitoring.with_raw_response.create_monitor(
    MonitorCreateRequest(
        name="Blog monitor",
        schedule=MonitorSchedule(text="every 30 minutes", timezone="UTC"),
        notification=MonitorNotification(
            email=Email(enabled=True, recipients=["alerts@example.com"], include_diffs=True)
        ),
        targets=[ScrapeTarget(type_=Type.SCRAPE, urls=["https://example.com/blog"])],
        goal="Notify me when a new blog post is published or the headline changes",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MonitorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMonitorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MonitorCreateRequest](firecrawl_api/models/monitor_create_request.py) \| [MonitorCreateRequestDict](firecrawl_api/models/monitor_create_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[MonitorResponse](firecrawl_api/models/monitor_response.py), [CreateMonitorErrorBody](firecrawl_api/errors/create_monitor_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[MonitorResponse](firecrawl_api/models/monitor_response.py)</code> -- Monitor created

**On `Failure`**: `error` is <code>[CreateMonitorErrorBody](firecrawl_api/errors/create_monitor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](firecrawl_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_monitor(monitor_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SuccessResponse, DeleteMonitorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.monitoring.with_raw_response.delete_monitor(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMonitorErrorBody
```

**Async**

```python
result = await async_client.monitoring.with_raw_response.delete_monitor(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMonitorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>monitor_id</code> | <code>UUID</code> | The monitor ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[SuccessResponse](firecrawl_api/models/success_response.py), [DeleteMonitorErrorBody](firecrawl_api/errors/delete_monitor_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SuccessResponse](firecrawl_api/models/success_response.py)</code> -- Monitor deleted

**On `Failure`**: `error` is <code>[DeleteMonitorErrorBody](firecrawl_api/errors/delete_monitor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](firecrawl_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_monitor(monitor_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[MonitorResponse, GetMonitorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.monitoring.with_raw_response.get_monitor(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MonitorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMonitorErrorBody
```

**Async**

```python
result = await async_client.monitoring.with_raw_response.get_monitor(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MonitorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMonitorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>monitor_id</code> | <code>UUID</code> | The monitor ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[MonitorResponse](firecrawl_api/models/monitor_response.py), [GetMonitorErrorBody](firecrawl_api/errors/get_monitor_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[MonitorResponse](firecrawl_api/models/monitor_response.py)</code> -- Monitor details

**On `Failure`**: `error` is <code>[GetMonitorErrorBody](firecrawl_api/errors/get_monitor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](firecrawl_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_monitor_check(monitor_id: UUID, check_id: UUID, *, limit: int | None = 25, skip: int | None = 0, status: StatusSameOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[MonitorCheckDetailResponse, GetMonitorCheckErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.monitoring.with_raw_response.get_monitor_check(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MonitorCheckDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMonitorCheckErrorBody
```

**Async**

```python
result = await async_client.monitoring.with_raw_response.get_monitor_check(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MonitorCheckDetailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMonitorCheckErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>monitor_id</code> | <code>UUID</code> | The monitor ID |
| <code>check_id</code> | <code>UUID</code> | The monitor check ID |
| <code>limit</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>25</code> |
| <code>skip</code> | <code>int \| None</code> | Number of page results to skip. Use the `next` URL from the previous response for pagination.<br>**Default**: <code>0</code> |
| <code>status</code> | <code>[StatusSameOrStr](firecrawl_api/models/enums/status_same.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[MonitorCheckDetailResponse](firecrawl_api/models/monitor_check_detail_response.py), [GetMonitorCheckErrorBody](firecrawl_api/errors/get_monitor_check_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[MonitorCheckDetailResponse](firecrawl_api/models/monitor_check_detail_response.py)</code> -- Monitor check details

**On `Failure`**: `error` is <code>[GetMonitorCheckErrorBody](firecrawl_api/errors/get_monitor_check_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](firecrawl_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_monitor_checks(monitor_id: UUID, *, limit: int | None = 25, offset: int | None = 0, status: StatusQueuedOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[MonitorCheckListResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.monitoring.with_raw_response.list_monitor_checks(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MonitorCheckListResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.monitoring.with_raw_response.list_monitor_checks(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MonitorCheckListResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>monitor_id</code> | <code>UUID</code> | The monitor ID |
| <code>limit</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>25</code> |
| <code>offset</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>0</code> |
| <code>status</code> | <code>[StatusQueuedOrStr](firecrawl_api/models/enums/status_queued.py) \| None</code> | Filter checks by status.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[MonitorCheckListResponse](firecrawl_api/models/monitor_check_list_response.py), [RawError](firecrawl_api/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[MonitorCheckListResponse](firecrawl_api/models/monitor_check_list_response.py)</code> -- Monitor checks

**On `Failure`**: `error` is <code>[RawError](firecrawl_api/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_monitors(*, limit: int | None = 25, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[MonitorListResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.monitoring.with_raw_response.list_monitors()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MonitorListResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.monitoring.with_raw_response.list_monitors()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MonitorListResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>25</code> |
| <code>offset</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[MonitorListResponse](firecrawl_api/models/monitor_list_response.py), [RawError](firecrawl_api/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[MonitorListResponse](firecrawl_api/models/monitor_list_response.py)</code> -- List of monitors

**On `Failure`**: `error` is <code>[RawError](firecrawl_api/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def run_monitor(monitor_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[MonitorRunResponse, RunMonitorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.monitoring.with_raw_response.run_monitor(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MonitorRunResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RunMonitorErrorBody
```

**Async**

```python
result = await async_client.monitoring.with_raw_response.run_monitor(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MonitorRunResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RunMonitorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>monitor_id</code> | <code>UUID</code> | The monitor ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[MonitorRunResponse](firecrawl_api/models/monitor_run_response.py), [RunMonitorErrorBody](firecrawl_api/errors/run_monitor_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[MonitorRunResponse](firecrawl_api/models/monitor_run_response.py)</code> -- Monitor check queued

**On `Failure`**: `error` is <code>[RunMonitorErrorBody](firecrawl_api/errors/run_monitor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 409 | <code>[RawError](firecrawl_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_monitor(monitor_id: UUID, body: MonitorUpdateRequest | MonitorUpdateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[MonitorResponse, UpdateMonitorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PATCH` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.monitoring.with_raw_response.update_monitor(
    UUID("00000000-0000-0000-0000-000000000000"),
    MonitorUpdateRequest(schedule=MonitorSchedule(text="every 15 minutes starting at :07"), status=Status.ACTIVE),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MonitorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMonitorErrorBody
```

**Async**

```python
result = await async_client.monitoring.with_raw_response.update_monitor(
    UUID("00000000-0000-0000-0000-000000000000"),
    MonitorUpdateRequest(schedule=MonitorSchedule(text="every 15 minutes starting at :07"), status=Status.ACTIVE),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MonitorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMonitorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>monitor_id</code> | <code>UUID</code> | The monitor ID |
| <code>body</code> | <code>[MonitorUpdateRequest](firecrawl_api/models/monitor_update_request.py) \| [MonitorUpdateRequestDict](firecrawl_api/models/monitor_update_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[MonitorResponse](firecrawl_api/models/monitor_response.py), [UpdateMonitorErrorBody](firecrawl_api/errors/update_monitor_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[MonitorResponse](firecrawl_api/models/monitor_response.py)</code> -- Monitor updated

**On `Failure`**: `error` is <code>[UpdateMonitorErrorBody](firecrawl_api/errors/update_monitor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](firecrawl_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ResearchApi

> Source: [ResearchApi](firecrawl_api/apis/research_api.py)

<details>
<summary><code>def research_get_paper(id_: str, *, query: str | None = None, k: int | None = 4, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SearchResearchPapersResponse, ResearchGetPaperErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.research_api.with_raw_response.research_get_paper("2014215642691656232")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchResearchPapersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResearchGetPaperErrorBody
```

**Async**

```python
result = await async_client.research_api.with_raw_response.research_get_paper("2014215642691656232")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchResearchPapersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResearchGetPaperErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Paper reference: a canonical paperId or source-specific primaryId. |
| <code>query</code> | <code>str \| None</code> | When present, returns the top matching full-text passages for this question. Omit it to inspect metadata only.<br>**Default**: <code>None</code> |
| <code>k</code> | <code>int \| None</code> | Passage count for read mode. Only valid when query is present.<br>**Default**: <code>4</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[SearchResearchPapersResponse](firecrawl_api/models/unions/search_research_papers_response.py), [ResearchGetPaperErrorBody](firecrawl_api/errors/research_get_paper_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SearchResearchPapersResponse](firecrawl_api/models/unions/search_research_papers_response.py)</code> -- Paper metadata or read-mode passages.

**On `Failure`**: `error` is <code>[ResearchGetPaperErrorBody](firecrawl_api/errors/research_get_paper_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429, 500 | <code>[RawError](firecrawl_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def research_related_papers(id_: str, intent: str, *, mode: ModeResearchRelatedPapersOrStr | None = ModeResearchRelatedPapers.SIMILAR, k: int | None = 40, rerank: bool | None = None, anchor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ResearchSimilarPapersResponse, ResearchRelatedPapersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.research_api.with_raw_response.research_related_papers("2014215642691656232", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ResearchSimilarPapersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResearchRelatedPapersErrorBody
```

**Async**

```python
result = await async_client.research_api.with_raw_response.research_related_papers(
    "2014215642691656232", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ResearchSimilarPapersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResearchRelatedPapersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Primary seed paper reference. |
| <code>intent</code> | <code>str</code> | Natural-language ranking/filtering intent used for semantic ranking. |
| <code>mode</code> | <code>[ModeResearchRelatedPapersOrStr](firecrawl_api/models/enums/mode_research_related_papers.py) \| None</code> | Structural expansion mode.<br>**Default**: <code>ModeResearchRelatedPapers.SIMILAR</code> |
| <code>k</code> | <code>int \| None</code> | Maximum number of related papers to return.<br>**Default**: <code>40</code> |
| <code>rerank</code> | <code>bool \| None</code> | Apply an additional rerank over fused candidates.<br>**Default**: <code>None</code> |
| <code>anchor</code> | <code>str \| None</code> | Additional seed paper reference. Repeat this parameter for multiple anchors.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[ResearchSimilarPapersResponse](firecrawl_api/models/research_similar_papers_response.py), [ResearchRelatedPapersErrorBody](firecrawl_api/errors/research_related_papers_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ResearchSimilarPapersResponse](firecrawl_api/models/research_similar_papers_response.py)</code> -- Ranked related papers.

**On `Failure`**: `error` is <code>[ResearchRelatedPapersErrorBody](firecrawl_api/errors/research_related_papers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429, 500 | <code>[RawError](firecrawl_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def research_search_papers(query: str, *, k: int | None = 40, authors: str | None = None, categories: str | None = None, from_: Date | None = None, to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ResearchSearchPapersResponse, ResearchSearchPapersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.research_api.with_raw_response.research_search_papers("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ResearchSearchPapersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResearchSearchPapersErrorBody
```

**Async**

```python
result = await async_client.research_api.with_raw_response.research_search_papers("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ResearchSearchPapersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResearchSearchPapersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>query</code> | <code>str</code> | Natural-language paper search query. |
| <code>k</code> | <code>int \| None</code> | Maximum number of ranked papers to return.<br>**Default**: <code>40</code> |
| <code>authors</code> | <code>str \| None</code> | Author substring filter. Repeat or pass a comma-separated value; all filters must match.<br>**Default**: <code>None</code> |
| <code>categories</code> | <code>str \| None</code> | Paper category filter. Repeat or pass a comma-separated value; all filters must match.<br>**Default**: <code>None</code> |
| <code>from_</code> | <code>Date \| None</code> | Inclusive lower bound on created/updated date.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>Date \| None</code> | Inclusive upper bound on created/updated date.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[ResearchSearchPapersResponse](firecrawl_api/models/research_search_papers_response.py), [ResearchSearchPapersErrorBody](firecrawl_api/errors/research_search_papers_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ResearchSearchPapersResponse](firecrawl_api/models/research_search_papers_response.py)</code> -- Ranked paper results.

**On `Failure`**: `error` is <code>[ResearchSearchPapersErrorBody](firecrawl_api/errors/research_search_papers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429, 500 | <code>[RawError](firecrawl_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Scraping

> Source: [Scraping](firecrawl_api/apis/scraping.py)

<details>
<summary><code>def cancel_batch_scrape(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchScrapeResponse, CancelBatchScrapeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scraping.with_raw_response.cancel_batch_scrape(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchScrapeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelBatchScrapeErrorBody
```

**Async**

```python
result = await async_client.scraping.with_raw_response.cancel_batch_scrape(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchScrapeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelBatchScrapeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | The ID of the batch scrape job |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[BatchScrapeResponse](firecrawl_api/models/batch_scrape_response.py), [CancelBatchScrapeErrorBody](firecrawl_api/errors/cancel_batch_scrape_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchScrapeResponse](firecrawl_api/models/batch_scrape_response.py)</code> -- Successful cancellation

**On `Failure`**: `error` is <code>[CancelBatchScrapeErrorBody](firecrawl_api/errors/cancel_batch_scrape_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[BatchScrape404ErrorCancelBatchScrape](firecrawl_api/models/batch_scrape404_error_cancel_batch_scrape.py)</code> |
| 500 | <code>[BatchScrape500ErrorModel](firecrawl_api/models/batch_scrape500_error_model.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_batch_scrape_errors(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CrawlErrorsResponseObj, GetBatchScrapeErrorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scraping.with_raw_response.get_batch_scrape_errors(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrawlErrorsResponseObj
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBatchScrapeErrorsErrorBody
```

**Async**

```python
result = await async_client.scraping.with_raw_response.get_batch_scrape_errors(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrawlErrorsResponseObj
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBatchScrapeErrorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | The ID of the batch scrape job |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[CrawlErrorsResponseObj](firecrawl_api/models/crawl_errors_response_obj.py), [GetBatchScrapeErrorsErrorBody](firecrawl_api/errors/get_batch_scrape_errors_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CrawlErrorsResponseObj](firecrawl_api/models/crawl_errors_response_obj.py)</code> -- Successful response

**On `Failure`**: `error` is <code>[GetBatchScrapeErrorsErrorBody](firecrawl_api/errors/get_batch_scrape_errors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[BatchScrapeErrors402ErrorGetBatchScrapeErrors](firecrawl_api/models/batch_scrape_errors402_error_get_batch_scrape_errors.py)</code> |
| 429 | <code>[BatchScrapeErrors429ErrorGetBatchScrapeErrors](firecrawl_api/models/batch_scrape_errors429_error_get_batch_scrape_errors.py)</code> |
| 500 | <code>[BatchScrapeErrors500ErrorGetBatchScrapeErrors](firecrawl_api/models/batch_scrape_errors500_error_get_batch_scrape_errors.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_batch_scrape_status(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchScrapeStatusResponseObj, GetBatchScrapeStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scraping.with_raw_response.get_batch_scrape_status(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchScrapeStatusResponseObj
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBatchScrapeStatusErrorBody
```

**Async**

```python
result = await async_client.scraping.with_raw_response.get_batch_scrape_status(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchScrapeStatusResponseObj
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBatchScrapeStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | The ID of the batch scrape job |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[BatchScrapeStatusResponseObj](firecrawl_api/models/batch_scrape_status_response_obj.py), [GetBatchScrapeStatusErrorBody](firecrawl_api/errors/get_batch_scrape_status_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchScrapeStatusResponseObj](firecrawl_api/models/batch_scrape_status_response_obj.py)</code> -- Successful response

**On `Failure`**: `error` is <code>[GetBatchScrapeStatusErrorBody](firecrawl_api/errors/get_batch_scrape_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[BatchScrape402ErrorModel](firecrawl_api/models/batch_scrape402_error_model.py)</code> |
| 429 | <code>[BatchScrape429ErrorModel](firecrawl_api/models/batch_scrape429_error_model.py)</code> |
| 500 | <code>[BatchScrape500ErrorModel](firecrawl_api/models/batch_scrape500_error_model.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_scrape_status(job_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ScrapeResponse, GetScrapeStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scraping.with_raw_response.get_scrape_status(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScrapeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetScrapeStatusErrorBody
```

**Async**

```python
result = await async_client.scraping.with_raw_response.get_scrape_status(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScrapeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetScrapeStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>UUID</code> | The ID of the job |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[ScrapeResponse](firecrawl_api/models/scrape_response.py), [GetScrapeStatusErrorBody](firecrawl_api/errors/get_scrape_status_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ScrapeResponse](firecrawl_api/models/scrape_response.py)</code> -- Scrape job status

**On `Failure`**: `error` is <code>[GetScrapeStatusErrorBody](firecrawl_api/errors/get_scrape_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[Scrape402ErrorGetScrapeStatusModel](firecrawl_api/models/scrape402_error_get_scrape_status_model.py)</code> |
| 429 | <code>[Scrape429ErrorGetScrapeStatusModel](firecrawl_api/models/scrape429_error_get_scrape_status_model.py)</code> |
| 500 | <code>[Scrape500ErrorGetScrapeStatusModel](firecrawl_api/models/scrape500_error_get_scrape_status_model.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def interact_with_scrape_browser_session(job_id: UUID, body: ScrapeInteractRequest | ScrapeInteractRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ScrapeInteractResponse, InteractWithScrapeBrowserSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scraping.with_raw_response.interact_with_scrape_browser_session(
    UUID("00000000-0000-0000-0000-000000000000"), ScrapeInteractRequest(code="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScrapeInteractResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InteractWithScrapeBrowserSessionErrorBody
```

**Async**

```python
result = await async_client.scraping.with_raw_response.interact_with_scrape_browser_session(
    UUID("00000000-0000-0000-0000-000000000000"), ScrapeInteractRequest(code="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScrapeInteractResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InteractWithScrapeBrowserSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>UUID</code> | The scrape job ID |
| <code>body</code> | <code>[ScrapeInteractRequest](firecrawl_api/models/scrape_interact_request.py) \| [ScrapeInteractRequestDict](firecrawl_api/models/scrape_interact_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[ScrapeInteractResponse](firecrawl_api/models/scrape_interact_response.py), [InteractWithScrapeBrowserSessionErrorBody](firecrawl_api/errors/interact_with_scrape_browser_session_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ScrapeInteractResponse](firecrawl_api/models/scrape_interact_response.py)</code> -- Code executed successfully

**On `Failure`**: `error` is <code>[InteractWithScrapeBrowserSessionErrorBody](firecrawl_api/errors/interact_with_scrape_browser_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ScrapeInteract400ErrorInteractWithScrapeBrowserSession](firecrawl_api/models/scrape_interact400_error_interact_with_scrape_browser_session.py)</code> |
| 402 | <code>[ScrapeInteract402ErrorInteractWithScrapeBrowserSession](firecrawl_api/models/scrape_interact402_error_interact_with_scrape_browser_session.py)</code> |
| 403 | <code>[ScrapeInteract403ErrorModel](firecrawl_api/models/scrape_interact403_error_model.py)</code> |
| 404 | <code>[ScrapeInteract404ErrorModel](firecrawl_api/models/scrape_interact404_error_model.py)</code> |
| 409 | <code>[ScrapeInteract409ErrorInteractWithScrapeBrowserSession](firecrawl_api/models/scrape_interact409_error_interact_with_scrape_browser_session.py)</code> |
| 410 | <code>[ScrapeInteract410ErrorInteractWithScrapeBrowserSession](firecrawl_api/models/scrape_interact410_error_interact_with_scrape_browser_session.py)</code> |
| 429 | <code>[ScrapeInteract429ErrorInteractWithScrapeBrowserSession](firecrawl_api/models/scrape_interact429_error_interact_with_scrape_browser_session.py)</code> |
| 502 | <code>[ScrapeInteract502ErrorInteractWithScrapeBrowserSession](firecrawl_api/models/scrape_interact502_error_interact_with_scrape_browser_session.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def parse_file(file: FileInput, *, options: ParseOptions | ParseOptionsDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ScrapeResponse, ParseFileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scraping.with_raw_response.parse_file(Path("path/to/file.bin"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScrapeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ParseFileErrorBody
```

**Async**

```python
result = await async_client.scraping.with_raw_response.parse_file(Path("path/to/file.bin"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScrapeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ParseFileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>file</code> | <code>FileInput</code> | The file bytes to parse. Supported extensions: .html, .htm, .xhtml, .pdf, .docx, .doc, .docm, .odt, .ods, .odp, .rtf, .xlsx, .xls, .xlsm, .xlsb, .pptx, .ppt, .pptm, .epub, .csv. |
| <code>options</code> | <code>[ParseOptions](firecrawl_api/models/parse_options.py) \| [ParseOptionsDict](firecrawl_api/models/parse_options.py) \| None</code> | Optional parse options sent as JSON in the multipart `options` field.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[ScrapeResponse](firecrawl_api/models/scrape_response.py), [ParseFileErrorBody](firecrawl_api/errors/parse_file_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ScrapeResponse](firecrawl_api/models/scrape_response.py)</code> -- Successful response

**On `Failure`**: `error` is <code>[ParseFileErrorBody](firecrawl_api/errors/parse_file_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[Parse400ErrorParseFile](firecrawl_api/models/parse400_error_parse_file.py)</code> |
| 402 | <code>[Parse402ErrorParseFile](firecrawl_api/models/parse402_error_parse_file.py)</code> |
| 429 | <code>[Parse429ErrorParseFile](firecrawl_api/models/parse429_error_parse_file.py)</code> |
| 500 | <code>[Parse500ErrorParseFile](firecrawl_api/models/parse500_error_parse_file.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def scrape_and_extract_from_url(body: ScrapeRequest | ScrapeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ScrapeResponse, ScrapeAndExtractFromUrlErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scraping.with_raw_response.scrape_and_extract_from_url(ScrapeRequest(url="https://example.com"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScrapeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ScrapeAndExtractFromUrlErrorBody
```

**Async**

```python
result = await async_client.scraping.with_raw_response.scrape_and_extract_from_url(
    ScrapeRequest(url="https://example.com")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScrapeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ScrapeAndExtractFromUrlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ScrapeRequest](firecrawl_api/models/scrape_request.py) \| [ScrapeRequestDict](firecrawl_api/models/scrape_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[ScrapeResponse](firecrawl_api/models/scrape_response.py), [ScrapeAndExtractFromUrlErrorBody](firecrawl_api/errors/scrape_and_extract_from_url_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ScrapeResponse](firecrawl_api/models/scrape_response.py)</code> -- Successful response

**On `Failure`**: `error` is <code>[ScrapeAndExtractFromUrlErrorBody](firecrawl_api/errors/scrape_and_extract_from_url_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[Scrape402ErrorScrapeAndExtractFromUrl](firecrawl_api/models/scrape402_error_scrape_and_extract_from_url.py)</code> |
| 429 | <code>[Scrape429ErrorScrapeAndExtractFromUrl](firecrawl_api/models/scrape429_error_scrape_and_extract_from_url.py)</code> |
| 500 | <code>[Scrape500ErrorScrapeAndExtractFromUrl](firecrawl_api/models/scrape500_error_scrape_and_extract_from_url.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def scrape_and_extract_from_urls(body: BatchScrapeRequest | BatchScrapeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchScrapeResponseObj, ScrapeAndExtractFromUrlsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scraping.with_raw_response.scrape_and_extract_from_urls(
    BatchScrapeRequest(urls=["https://example.com"])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchScrapeResponseObj
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ScrapeAndExtractFromUrlsErrorBody
```

**Async**

```python
result = await async_client.scraping.with_raw_response.scrape_and_extract_from_urls(
    BatchScrapeRequest(urls=["https://example.com"])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchScrapeResponseObj
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ScrapeAndExtractFromUrlsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[BatchScrapeRequest](firecrawl_api/models/batch_scrape_request.py) \| [BatchScrapeRequestDict](firecrawl_api/models/batch_scrape_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[BatchScrapeResponseObj](firecrawl_api/models/batch_scrape_response_obj.py), [ScrapeAndExtractFromUrlsErrorBody](firecrawl_api/errors/scrape_and_extract_from_urls_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchScrapeResponseObj](firecrawl_api/models/batch_scrape_response_obj.py)</code> -- Successful response

**On `Failure`**: `error` is <code>[ScrapeAndExtractFromUrlsErrorBody](firecrawl_api/errors/scrape_and_extract_from_urls_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[BatchScrape402ErrorModel](firecrawl_api/models/batch_scrape402_error_model.py)</code> |
| 429 | <code>[BatchScrape429ErrorModel](firecrawl_api/models/batch_scrape429_error_model.py)</code> |
| 500 | <code>[BatchScrape500ErrorModel](firecrawl_api/models/batch_scrape500_error_model.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_interactive_scrape_browser_session(job_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SuccessResponse, StopInteractiveScrapeBrowserSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scraping.with_raw_response.stop_interactive_scrape_browser_session(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopInteractiveScrapeBrowserSessionErrorBody
```

**Async**

```python
result = await async_client.scraping.with_raw_response.stop_interactive_scrape_browser_session(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuccessResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopInteractiveScrapeBrowserSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>UUID</code> | The scrape job ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[SuccessResponse](firecrawl_api/models/success_response.py), [StopInteractiveScrapeBrowserSessionErrorBody](firecrawl_api/errors/stop_interactive_scrape_browser_session_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SuccessResponse](firecrawl_api/models/success_response.py)</code> -- Interactive scrape browser session stopped successfully

**On `Failure`**: `error` is <code>[StopInteractiveScrapeBrowserSessionErrorBody](firecrawl_api/errors/stop_interactive_scrape_browser_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[ScrapeInteract403ErrorModel](firecrawl_api/models/scrape_interact403_error_model.py)</code> |
| 404 | <code>[ScrapeInteract404ErrorModel](firecrawl_api/models/scrape_interact404_error_model.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Search

> Source: [Search](firecrawl_api/apis/search.py)

<details>
<summary><code>def search_and_scrape(body: SearchRequest | SearchRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SearchResponse, SearchAndScrapeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.search.with_raw_response.search_and_scrape(SearchRequest(query="some example string"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchAndScrapeErrorBody
```

**Async**

```python
result = await async_client.search.with_raw_response.search_and_scrape(SearchRequest(query="some example string"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchAndScrapeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SearchRequest](firecrawl_api/models/search_request.py) \| [SearchRequestDict](firecrawl_api/models/search_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[SearchResponse](firecrawl_api/models/search_response.py), [SearchAndScrapeErrorBody](firecrawl_api/errors/search_and_scrape_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SearchResponse](firecrawl_api/models/search_response.py)</code> -- Successful response

**On `Failure`**: `error` is <code>[SearchAndScrapeErrorBody](firecrawl_api/errors/search_and_scrape_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 408 | <code>[Search408ErrorSearchAndScrape](firecrawl_api/models/search408_error_search_and_scrape.py)</code> |
| 500 | <code>[Search500ErrorSearchAndScrape](firecrawl_api/models/search500_error_search_and_scrape.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def submit_search_feedback(job_id: UUID, body: SearchFeedbackRequest | SearchFeedbackRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[FeedbackResponse, SubmitSearchFeedbackErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.search.with_raw_response.submit_search_feedback(
    UUID("00000000-0000-0000-0000-000000000000"), SearchFeedbackRequest(rating=Rating.GOOD)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FeedbackResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitSearchFeedbackErrorBody
```

**Async**

```python
result = await async_client.search.with_raw_response.submit_search_feedback(
    UUID("00000000-0000-0000-0000-000000000000"), SearchFeedbackRequest(rating=Rating.GOOD)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FeedbackResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitSearchFeedbackErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>UUID</code> | Search job id returned by /search. |
| <code>body</code> | <code>[SearchFeedbackRequest](firecrawl_api/models/search_feedback_request.py) \| [SearchFeedbackRequestDict](firecrawl_api/models/search_feedback_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[FeedbackResponse](firecrawl_api/models/feedback_response.py), [SubmitSearchFeedbackErrorBody](firecrawl_api/errors/submit_search_feedback_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[FeedbackResponse](firecrawl_api/models/feedback_response.py)</code> -- Feedback recorded

**On `Failure`**: `error` is <code>[SubmitSearchFeedbackErrorBody](firecrawl_api/errors/submit_search_feedback_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 500 | <code>[FeedbackErrorResponse](firecrawl_api/models/feedback_error_response.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Support

> Source: [Support](firecrawl_api/apis/support.py)

<details>
<summary><code>def ask_support_agent(body: SupportAskRequest | SupportAskRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SupportAskResponse, AskSupportAgentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Diagnose Firecrawl job, account, and API usage issues with an AI support agent.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.support.with_raw_response.ask_support_agent(SupportAskRequest(question="some example string"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SupportAskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AskSupportAgentErrorBody
```

**Async**

```python
result = await async_client.support.with_raw_response.ask_support_agent(
    SupportAskRequest(question="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SupportAskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AskSupportAgentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SupportAskRequest](firecrawl_api/models/support_ask_request.py) \| [SupportAskRequestDict](firecrawl_api/models/support_ask_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[SupportAskResponse](firecrawl_api/models/support_ask_response.py), [AskSupportAgentErrorBody](firecrawl_api/errors/ask_support_agent_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SupportAskResponse](firecrawl_api/models/support_ask_response.py)</code> -- Support agent answer

**On `Failure`**: `error` is <code>[AskSupportAgentErrorBody](firecrawl_api/errors/ask_support_agent_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 503, 504 | <code>[SupportProxyErrorResponse](firecrawl_api/models/support_proxy_error_response.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_support_docs(body: SupportDocsSearchRequest | SupportDocsSearchRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SupportDocsSearchResponse, SearchSupportDocsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Answer Firecrawl documentation questions using the public docs corpus.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.support.with_raw_response.search_support_docs(SupportDocsSearchRequest(question="some example string"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SupportDocsSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchSupportDocsErrorBody
```

**Async**

```python
result = await async_client.support.with_raw_response.search_support_docs(
    SupportDocsSearchRequest(question="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SupportDocsSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchSupportDocsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SupportDocsSearchRequest](firecrawl_api/models/support_docs_search_request.py) \| [SupportDocsSearchRequestDict](firecrawl_api/models/support_docs_search_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[SupportDocsSearchResponse](firecrawl_api/models/support_docs_search_response.py), [SearchSupportDocsErrorBody](firecrawl_api/errors/search_support_docs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SupportDocsSearchResponse](firecrawl_api/models/support_docs_search_response.py)</code> -- Docs-grounded answer

**On `Failure`**: `error` is <code>[SearchSupportDocsErrorBody](firecrawl_api/errors/search_support_docs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 503, 504 | <code>[SupportProxyErrorResponse](firecrawl_api/models/support_proxy_error_response.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ThreatProtection

> Source: [ThreatProtection](firecrawl_api/apis/threat_protection.py)

<details>
<summary><code>def get_threat_protection(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TeamThreatProtectionResponse, GetThreatProtectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.threat_protection.with_raw_response.get_threat_protection()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TeamThreatProtectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetThreatProtectionErrorBody
```

**Async**

```python
result = await async_client.threat_protection.with_raw_response.get_threat_protection()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TeamThreatProtectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetThreatProtectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[TeamThreatProtectionResponse](firecrawl_api/models/team_threat_protection_response.py), [GetThreatProtectionErrorBody](firecrawl_api/errors/get_threat_protection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TeamThreatProtectionResponse](firecrawl_api/models/team_threat_protection_response.py)</code> -- Effective threat protection policy for the team's organization.

**On `Failure`**: `error` is <code>[GetThreatProtectionErrorBody](firecrawl_api/errors/get_threat_protection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[RawError](firecrawl_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_threat_protection(body: TeamThreatProtectionRequest | TeamThreatProtectionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TeamThreatProtectionResponse, UpdateThreatProtectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Full-document update. Unspecified fields reset to defaults. Enterprise feature, team admins only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.threat_protection.with_raw_response.update_threat_protection(
    TeamThreatProtectionRequest(mode=ModeOff.OFF)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TeamThreatProtectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateThreatProtectionErrorBody
```

**Async**

```python
result = await async_client.threat_protection.with_raw_response.update_threat_protection(
    TeamThreatProtectionRequest(mode=ModeOff.OFF)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TeamThreatProtectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateThreatProtectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TeamThreatProtectionRequest](firecrawl_api/models/team_threat_protection_request.py) \| [TeamThreatProtectionRequestDict](firecrawl_api/models/team_threat_protection_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](firecrawl_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](firecrawl_api/core/results.py)&#91;[TeamThreatProtectionResponse](firecrawl_api/models/team_threat_protection_response.py), [UpdateThreatProtectionErrorBody](firecrawl_api/errors/update_threat_protection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TeamThreatProtectionResponse](firecrawl_api/models/team_threat_protection_response.py)</code> -- Effective threat protection policy for the team's organization.

**On `Failure`**: `error` is <code>[UpdateThreatProtectionErrorBody](firecrawl_api/errors/update_threat_protection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403 | <code>[RawError](firecrawl_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](firecrawl_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

