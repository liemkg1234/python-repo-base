from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.bad_request_response import BadRequestResponse
from ...models.internal_server_error_response import \
    InternalServerErrorResponse
from ...models.not_found_response import NotFoundResponse
from ...models.team_response import TeamResponse
from ...models.unauthenticated_response import UnauthenticatedResponse
from ...models.validation_error_response import ValidationErrorResponse
from ...types import Response


def _get_kwargs() -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/teams",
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
    | list[TeamResponse]
    | None
):
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = TeamResponse.from_dict(response_200_item_data)

            response_200.append(response_200_item)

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
    | list[TeamResponse]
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
) -> Response[
    BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | list[TeamResponse]
]:
    """List All Teams

     Retrieve a comprehensive list of all teams configured in this OS instance.

    **Returns team information including:**
    - Team metadata (ID, name, description, execution mode)
    - Model configuration for team coordination
    - Team member roster with roles and capabilities
    - Knowledge sharing and memory configurations

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse | list[TeamResponse]]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> (
    BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | list[TeamResponse]
    | None
):
    """List All Teams

     Retrieve a comprehensive list of all teams configured in this OS instance.

    **Returns team information including:**
    - Team metadata (ID, name, description, execution mode)
    - Model configuration for team coordination
    - Team member roster with roles and capabilities
    - Knowledge sharing and memory configurations

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse | list[TeamResponse]
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[
    BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | list[TeamResponse]
]:
    """List All Teams

     Retrieve a comprehensive list of all teams configured in this OS instance.

    **Returns team information including:**
    - Team metadata (ID, name, description, execution mode)
    - Model configuration for team coordination
    - Team member roster with roles and capabilities
    - Knowledge sharing and memory configurations

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse | list[TeamResponse]]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> (
    BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | list[TeamResponse]
    | None
):
    """List All Teams

     Retrieve a comprehensive list of all teams configured in this OS instance.

    **Returns team information including:**
    - Team metadata (ID, name, description, execution mode)
    - Model configuration for team coordination
    - Team member roster with roles and capabilities
    - Knowledge sharing and memory configurations

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse | list[TeamResponse]
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
