from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.bad_request_response import BadRequestResponse
from ...models.internal_server_error_response import \
    InternalServerErrorResponse
from ...models.not_found_response import NotFoundResponse
from ...models.unauthenticated_response import UnauthenticatedResponse
from ...models.validation_error_response import ValidationErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    db_id: None | str | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_db_id: None | str | Unset
    if isinstance(db_id, Unset):
        json_db_id = UNSET
    else:
        json_db_id = db_id
    params["db_id"] = json_db_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/memory_topics",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | list[str]
    | None
):
    if response.status_code == 200:
        response_200 = cast(list[str], response.json())

        return response_200

    if response.status_code == 400:
        response_400 = BadRequestResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = UnauthenticatedResponse.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = NotFoundResponse.from_dict(response.json())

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
    BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | list[str]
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
    db_id: None | str | Unset = UNSET,
) -> Response[
    BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | list[str]
]:
    """Get Memory Topics

     Retrieve all unique topics associated with memories in the system. Useful for filtering and
    categorizing memories by topic.

    Args:
        db_id (None | str | Unset): Database ID to query topics from

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse | list[str]]
    """

    kwargs = _get_kwargs(
        db_id=db_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    db_id: None | str | Unset = UNSET,
) -> (
    BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | list[str]
    | None
):
    """Get Memory Topics

     Retrieve all unique topics associated with memories in the system. Useful for filtering and
    categorizing memories by topic.

    Args:
        db_id (None | str | Unset): Database ID to query topics from

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse | list[str]
    """

    return sync_detailed(
        client=client,
        db_id=db_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    db_id: None | str | Unset = UNSET,
) -> Response[
    BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | list[str]
]:
    """Get Memory Topics

     Retrieve all unique topics associated with memories in the system. Useful for filtering and
    categorizing memories by topic.

    Args:
        db_id (None | str | Unset): Database ID to query topics from

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse | list[str]]
    """

    kwargs = _get_kwargs(
        db_id=db_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    db_id: None | str | Unset = UNSET,
) -> (
    BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | list[str]
    | None
):
    """Get Memory Topics

     Retrieve all unique topics associated with memories in the system. Useful for filtering and
    categorizing memories by topic.

    Args:
        db_id (None | str | Unset): Database ID to query topics from

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse | list[str]
    """

    return (
        await asyncio_detailed(
            client=client,
            db_id=db_id,
        )
    ).parsed
