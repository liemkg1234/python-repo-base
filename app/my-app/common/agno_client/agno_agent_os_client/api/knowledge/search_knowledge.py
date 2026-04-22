from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.internal_server_error_response import \
    InternalServerErrorResponse
from ...models.paginated_response_vector_search_result import \
    PaginatedResponseVectorSearchResult
from ...models.unauthenticated_response import UnauthenticatedResponse
from ...models.validation_error_response import ValidationErrorResponse
from ...models.vector_search_request_schema import VectorSearchRequestSchema
from ...types import Response


def _get_kwargs(
    *,
    body: VectorSearchRequestSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/knowledge/search",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    Any
    | InternalServerErrorResponse
    | PaginatedResponseVectorSearchResult
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | None
):
    if response.status_code == 200:
        response_200 = PaginatedResponseVectorSearchResult.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = UnauthenticatedResponse.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 422:
        response_422 = ValidationErrorResponse.from_dict(response.json())

        return response_422

    if response.status_code == 500:
        response_500 = InternalServerErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any
    | InternalServerErrorResponse
    | PaginatedResponseVectorSearchResult
    | UnauthenticatedResponse
    | ValidationErrorResponse
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: VectorSearchRequestSchema,
) -> Response[
    Any
    | InternalServerErrorResponse
    | PaginatedResponseVectorSearchResult
    | UnauthenticatedResponse
    | ValidationErrorResponse
]:
    """Search Knowledge

     Search the knowledge base for relevant documents using query, filters and search type.

    Args:
        body (VectorSearchRequestSchema): Schema for vector search request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InternalServerErrorResponse | PaginatedResponseVectorSearchResult | UnauthenticatedResponse | ValidationErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: VectorSearchRequestSchema,
) -> (
    Any
    | InternalServerErrorResponse
    | PaginatedResponseVectorSearchResult
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | None
):
    """Search Knowledge

     Search the knowledge base for relevant documents using query, filters and search type.

    Args:
        body (VectorSearchRequestSchema): Schema for vector search request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InternalServerErrorResponse | PaginatedResponseVectorSearchResult | UnauthenticatedResponse | ValidationErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: VectorSearchRequestSchema,
) -> Response[
    Any
    | InternalServerErrorResponse
    | PaginatedResponseVectorSearchResult
    | UnauthenticatedResponse
    | ValidationErrorResponse
]:
    """Search Knowledge

     Search the knowledge base for relevant documents using query, filters and search type.

    Args:
        body (VectorSearchRequestSchema): Schema for vector search request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InternalServerErrorResponse | PaginatedResponseVectorSearchResult | UnauthenticatedResponse | ValidationErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: VectorSearchRequestSchema,
) -> (
    Any
    | InternalServerErrorResponse
    | PaginatedResponseVectorSearchResult
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | None
):
    """Search Knowledge

     Search the knowledge base for relevant documents using query, filters and search type.

    Args:
        body (VectorSearchRequestSchema): Schema for vector search request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InternalServerErrorResponse | PaginatedResponseVectorSearchResult | UnauthenticatedResponse | ValidationErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
