import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.bad_request_response import BadRequestResponse
from ...models.internal_server_error_response import \
    InternalServerErrorResponse
from ...models.metrics_response import MetricsResponse
from ...models.not_found_response import NotFoundResponse
from ...models.unauthenticated_response import UnauthenticatedResponse
from ...models.validation_error_response import ValidationErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    starting_date: datetime.date | None | Unset = UNSET,
    ending_date: datetime.date | None | Unset = UNSET,
    db_id: None | str | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_starting_date: None | str | Unset
    if isinstance(starting_date, Unset):
        json_starting_date = UNSET
    elif isinstance(starting_date, datetime.date):
        json_starting_date = starting_date.isoformat()
    else:
        json_starting_date = starting_date
    params["starting_date"] = json_starting_date

    json_ending_date: None | str | Unset
    if isinstance(ending_date, Unset):
        json_ending_date = UNSET
    elif isinstance(ending_date, datetime.date):
        json_ending_date = ending_date.isoformat()
    else:
        json_ending_date = ending_date
    params["ending_date"] = json_ending_date

    json_db_id: None | str | Unset
    if isinstance(db_id, Unset):
        json_db_id = UNSET
    else:
        json_db_id = db_id
    params["db_id"] = json_db_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/metrics",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    BadRequestResponse
    | InternalServerErrorResponse
    | MetricsResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | None
):
    if response.status_code == 200:
        response_200 = MetricsResponse.from_dict(response.json())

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
    | MetricsResponse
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
    starting_date: datetime.date | None | Unset = UNSET,
    ending_date: datetime.date | None | Unset = UNSET,
    db_id: None | str | Unset = UNSET,
) -> Response[
    BadRequestResponse
    | InternalServerErrorResponse
    | MetricsResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
]:
    """Get AgentOS Metrics

     Retrieve AgentOS metrics and analytics data for a specified date range. If no date range is
    specified, returns all available metrics.

    Args:
        starting_date (datetime.date | None | Unset): Starting date for metrics range (YYYY-MM-DD
            format)
        ending_date (datetime.date | None | Unset): Ending date for metrics range (YYYY-MM-DD
            format)
        db_id (None | str | Unset): Database ID to query metrics from

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BadRequestResponse | InternalServerErrorResponse | MetricsResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse]
    """

    kwargs = _get_kwargs(
        starting_date=starting_date,
        ending_date=ending_date,
        db_id=db_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    starting_date: datetime.date | None | Unset = UNSET,
    ending_date: datetime.date | None | Unset = UNSET,
    db_id: None | str | Unset = UNSET,
) -> (
    BadRequestResponse
    | InternalServerErrorResponse
    | MetricsResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | None
):
    """Get AgentOS Metrics

     Retrieve AgentOS metrics and analytics data for a specified date range. If no date range is
    specified, returns all available metrics.

    Args:
        starting_date (datetime.date | None | Unset): Starting date for metrics range (YYYY-MM-DD
            format)
        ending_date (datetime.date | None | Unset): Ending date for metrics range (YYYY-MM-DD
            format)
        db_id (None | str | Unset): Database ID to query metrics from

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BadRequestResponse | InternalServerErrorResponse | MetricsResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse
    """

    return sync_detailed(
        client=client,
        starting_date=starting_date,
        ending_date=ending_date,
        db_id=db_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    starting_date: datetime.date | None | Unset = UNSET,
    ending_date: datetime.date | None | Unset = UNSET,
    db_id: None | str | Unset = UNSET,
) -> Response[
    BadRequestResponse
    | InternalServerErrorResponse
    | MetricsResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
]:
    """Get AgentOS Metrics

     Retrieve AgentOS metrics and analytics data for a specified date range. If no date range is
    specified, returns all available metrics.

    Args:
        starting_date (datetime.date | None | Unset): Starting date for metrics range (YYYY-MM-DD
            format)
        ending_date (datetime.date | None | Unset): Ending date for metrics range (YYYY-MM-DD
            format)
        db_id (None | str | Unset): Database ID to query metrics from

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BadRequestResponse | InternalServerErrorResponse | MetricsResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse]
    """

    kwargs = _get_kwargs(
        starting_date=starting_date,
        ending_date=ending_date,
        db_id=db_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    starting_date: datetime.date | None | Unset = UNSET,
    ending_date: datetime.date | None | Unset = UNSET,
    db_id: None | str | Unset = UNSET,
) -> (
    BadRequestResponse
    | InternalServerErrorResponse
    | MetricsResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | None
):
    """Get AgentOS Metrics

     Retrieve AgentOS metrics and analytics data for a specified date range. If no date range is
    specified, returns all available metrics.

    Args:
        starting_date (datetime.date | None | Unset): Starting date for metrics range (YYYY-MM-DD
            format)
        ending_date (datetime.date | None | Unset): Ending date for metrics range (YYYY-MM-DD
            format)
        db_id (None | str | Unset): Database ID to query metrics from

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BadRequestResponse | InternalServerErrorResponse | MetricsResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            starting_date=starting_date,
            ending_date=ending_date,
            db_id=db_id,
        )
    ).parsed
