from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.map_urls_error import MapUrlsErrorBody, map_urls_error_mapper
from ..models.map_request import MapRequest, MapRequestDict
from ..models.map_response import MapResponse
from ..server.server import Server


class MappingApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MappingApiWithRawResponse(client, server, auth)

    def map_urls(
        self, body: MapRequest | MapRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> MapResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Payment required Too many requests Server error ``error`` is ``Map402ErrorMapUrls |
                Map429ErrorMapUrls | Map500ErrorMapUrls | RawError``."""
        return unwrap(self._with_raw_response.map_urls(body, request_options=request_options))

    @property
    def with_raw_response(self) -> MappingApiWithRawResponse:
        return self._with_raw_response


class AsyncMappingApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMappingApiWithRawResponse(client, server, auth)

    async def map_urls(
        self, body: MapRequest | MapRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> MapResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Payment required Too many requests Server error ``error`` is ``Map402ErrorMapUrls |
                Map429ErrorMapUrls | Map500ErrorMapUrls | RawError``."""
        return unwrap(await self._with_raw_response.map_urls(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncMappingApiWithRawResponse:
        return self._with_raw_response


class MappingApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def map_urls(
        self, body: MapRequest | MapRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[MapResponse, MapUrlsErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/map"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MapRequest | MapRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[MapResponse],
            error_mapper=map_urls_error_mapper,
            request_options=request_options,
        )


class AsyncMappingApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def map_urls(
        self, body: MapRequest | MapRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[MapResponse, MapUrlsErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/map"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MapRequest | MapRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[MapResponse],
            error_mapper=map_urls_error_mapper,
            request_options=request_options,
        )
