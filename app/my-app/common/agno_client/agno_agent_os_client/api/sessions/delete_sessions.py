from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.bad_request_response import BadRequestResponse
from ...models.delete_session_request import DeleteSessionRequest
from ...models.internal_server_error_response import \
    InternalServerErrorResponse
from ...models.not_found_response import NotFoundResponse
from ...models.session_type import SessionType
from ...models.unauthenticated_response import UnauthenticatedResponse
from ...models.validation_error_response import ValidationErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: DeleteSessionRequest,
    type_: SessionType | Unset = UNSET,
    db_id: None | str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    json_type_: str | Unset = UNSET
    if not isinstance(type_, Unset):
        json_type_ = type_.value

    params["type"] = json_type_

    json_db_id: None | str | Unset
    if isinstance(db_id, Unset):
        json_db_id = UNSET
    else:
        json_db_id = db_id
    params["db_id"] = json_db_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/sessions",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    Any
    | BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | None
):
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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
    Any
    | BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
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
    body: DeleteSessionRequest,
    type_: SessionType | Unset = UNSET,
    db_id: None | str | Unset = UNSET,
) -> Response[
    Any
    | BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
]:
    """Delete Multiple Sessions

     Delete multiple sessions by their IDs in a single operation. This action cannot be undone and will
    permanently remove all specified sessions and their runs.

    Args:
        type_ (SessionType | Unset):
        db_id (None | str | Unset): Database ID to use for deletion
        body (DeleteSessionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        type_=type_,
        db_id=db_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: DeleteSessionRequest,
    type_: SessionType | Unset = UNSET,
    db_id: None | str | Unset = UNSET,
) -> (
    Any
    | BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | None
):
    """Delete Multiple Sessions

     Delete multiple sessions by their IDs in a single operation. This action cannot be undone and will
    permanently remove all specified sessions and their runs.

    Args:
        type_ (SessionType | Unset):
        db_id (None | str | Unset): Database ID to use for deletion
        body (DeleteSessionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        type_=type_,
        db_id=db_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: DeleteSessionRequest,
    type_: SessionType | Unset = UNSET,
    db_id: None | str | Unset = UNSET,
) -> Response[
    Any
    | BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
]:
    """Delete Multiple Sessions

     Delete multiple sessions by their IDs in a single operation. This action cannot be undone and will
    permanently remove all specified sessions and their runs.

    Args:
        type_ (SessionType | Unset):
        db_id (None | str | Unset): Database ID to use for deletion
        body (DeleteSessionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        type_=type_,
        db_id=db_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: DeleteSessionRequest,
    type_: SessionType | Unset = UNSET,
    db_id: None | str | Unset = UNSET,
) -> (
    Any
    | BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | None
):
    """Delete Multiple Sessions

     Delete multiple sessions by their IDs in a single operation. This action cannot be undone and will
    permanently remove all specified sessions and their runs.

    Args:
        type_ (SessionType | Unset):
        db_id (None | str | Unset): Database ID to use for deletion
        body (DeleteSessionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            type_=type_,
            db_id=db_id,
        )
    ).parsed
