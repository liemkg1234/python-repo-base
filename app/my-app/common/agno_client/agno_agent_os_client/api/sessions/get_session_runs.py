from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.bad_request_response import BadRequestResponse
from ...models.internal_server_error_response import \
    InternalServerErrorResponse
from ...models.not_found_response import NotFoundResponse
from ...models.run_schema import RunSchema
from ...models.session_type import SessionType
from ...models.team_run_schema import TeamRunSchema
from ...models.unauthenticated_response import UnauthenticatedResponse
from ...models.validation_error_response import ValidationErrorResponse
from ...models.workflow_run_schema import WorkflowRunSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    session_id: str,
    *,
    type_: SessionType | Unset = UNSET,
    user_id: None | str | Unset = UNSET,
    created_after: int | None | Unset = UNSET,
    created_before: int | None | Unset = UNSET,
    db_id: None | str | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_type_: str | Unset = UNSET
    if not isinstance(type_, Unset):
        json_type_ = type_.value

    params["type"] = json_type_

    json_user_id: None | str | Unset
    if isinstance(user_id, Unset):
        json_user_id = UNSET
    else:
        json_user_id = user_id
    params["user_id"] = json_user_id

    json_created_after: int | None | Unset
    if isinstance(created_after, Unset):
        json_created_after = UNSET
    else:
        json_created_after = created_after
    params["created_after"] = json_created_after

    json_created_before: int | None | Unset
    if isinstance(created_before, Unset):
        json_created_before = UNSET
    else:
        json_created_before = created_before
    params["created_before"] = json_created_before

    json_db_id: None | str | Unset
    if isinstance(db_id, Unset):
        json_db_id = UNSET
    else:
        json_db_id = db_id
    params["db_id"] = json_db_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/sessions/{session_id}/runs",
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
    | list[RunSchema | TeamRunSchema | WorkflowRunSchema]
    | None
):
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:

            def _parse_response_200_item(data: object) -> RunSchema | TeamRunSchema | WorkflowRunSchema:
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    response_200_item_type_0 = RunSchema.from_dict(data)

                    return response_200_item_type_0
                except:  # noqa: E722
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    response_200_item_type_1 = TeamRunSchema.from_dict(data)

                    return response_200_item_type_1
                except:  # noqa: E722
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                response_200_item_type_2 = WorkflowRunSchema.from_dict(data)

                return response_200_item_type_2

            response_200_item = _parse_response_200_item(response_200_item_data)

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
    | list[RunSchema | TeamRunSchema | WorkflowRunSchema]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    session_id: str,
    *,
    client: AuthenticatedClient,
    type_: SessionType | Unset = UNSET,
    user_id: None | str | Unset = UNSET,
    created_after: int | None | Unset = UNSET,
    created_before: int | None | Unset = UNSET,
    db_id: None | str | Unset = UNSET,
) -> Response[
    BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | list[RunSchema | TeamRunSchema | WorkflowRunSchema]
]:
    """Get Session Runs

     Retrieve all runs (executions) for a specific session with optional timestamp filtering. Runs
    represent individual interactions or executions within a session. Response schema varies based on
    session type.

    Args:
        session_id (str): Session ID to get runs from
        type_ (SessionType | Unset):
        user_id (None | str | Unset): User ID to query runs from
        created_after (int | None | Unset): Filter runs created after this Unix timestamp (epoch
            time in seconds)
        created_before (int | None | Unset): Filter runs created before this Unix timestamp (epoch
            time in seconds)
        db_id (None | str | Unset): Database ID to query runs from

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse | list[RunSchema | TeamRunSchema | WorkflowRunSchema]]
    """

    kwargs = _get_kwargs(
        session_id=session_id,
        type_=type_,
        user_id=user_id,
        created_after=created_after,
        created_before=created_before,
        db_id=db_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    session_id: str,
    *,
    client: AuthenticatedClient,
    type_: SessionType | Unset = UNSET,
    user_id: None | str | Unset = UNSET,
    created_after: int | None | Unset = UNSET,
    created_before: int | None | Unset = UNSET,
    db_id: None | str | Unset = UNSET,
) -> (
    BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | list[RunSchema | TeamRunSchema | WorkflowRunSchema]
    | None
):
    """Get Session Runs

     Retrieve all runs (executions) for a specific session with optional timestamp filtering. Runs
    represent individual interactions or executions within a session. Response schema varies based on
    session type.

    Args:
        session_id (str): Session ID to get runs from
        type_ (SessionType | Unset):
        user_id (None | str | Unset): User ID to query runs from
        created_after (int | None | Unset): Filter runs created after this Unix timestamp (epoch
            time in seconds)
        created_before (int | None | Unset): Filter runs created before this Unix timestamp (epoch
            time in seconds)
        db_id (None | str | Unset): Database ID to query runs from

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse | list[RunSchema | TeamRunSchema | WorkflowRunSchema]
    """

    return sync_detailed(
        session_id=session_id,
        client=client,
        type_=type_,
        user_id=user_id,
        created_after=created_after,
        created_before=created_before,
        db_id=db_id,
    ).parsed


async def asyncio_detailed(
    session_id: str,
    *,
    client: AuthenticatedClient,
    type_: SessionType | Unset = UNSET,
    user_id: None | str | Unset = UNSET,
    created_after: int | None | Unset = UNSET,
    created_before: int | None | Unset = UNSET,
    db_id: None | str | Unset = UNSET,
) -> Response[
    BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | list[RunSchema | TeamRunSchema | WorkflowRunSchema]
]:
    """Get Session Runs

     Retrieve all runs (executions) for a specific session with optional timestamp filtering. Runs
    represent individual interactions or executions within a session. Response schema varies based on
    session type.

    Args:
        session_id (str): Session ID to get runs from
        type_ (SessionType | Unset):
        user_id (None | str | Unset): User ID to query runs from
        created_after (int | None | Unset): Filter runs created after this Unix timestamp (epoch
            time in seconds)
        created_before (int | None | Unset): Filter runs created before this Unix timestamp (epoch
            time in seconds)
        db_id (None | str | Unset): Database ID to query runs from

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse | list[RunSchema | TeamRunSchema | WorkflowRunSchema]]
    """

    kwargs = _get_kwargs(
        session_id=session_id,
        type_=type_,
        user_id=user_id,
        created_after=created_after,
        created_before=created_before,
        db_id=db_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    session_id: str,
    *,
    client: AuthenticatedClient,
    type_: SessionType | Unset = UNSET,
    user_id: None | str | Unset = UNSET,
    created_after: int | None | Unset = UNSET,
    created_before: int | None | Unset = UNSET,
    db_id: None | str | Unset = UNSET,
) -> (
    BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | list[RunSchema | TeamRunSchema | WorkflowRunSchema]
    | None
):
    """Get Session Runs

     Retrieve all runs (executions) for a specific session with optional timestamp filtering. Runs
    represent individual interactions or executions within a session. Response schema varies based on
    session type.

    Args:
        session_id (str): Session ID to get runs from
        type_ (SessionType | Unset):
        user_id (None | str | Unset): User ID to query runs from
        created_after (int | None | Unset): Filter runs created after this Unix timestamp (epoch
            time in seconds)
        created_before (int | None | Unset): Filter runs created before this Unix timestamp (epoch
            time in seconds)
        db_id (None | str | Unset): Database ID to query runs from

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse | list[RunSchema | TeamRunSchema | WorkflowRunSchema]
    """

    return (
        await asyncio_detailed(
            session_id=session_id,
            client=client,
            type_=type_,
            user_id=user_id,
            created_after=created_after,
            created_before=created_before,
            db_id=db_id,
        )
    ).parsed
