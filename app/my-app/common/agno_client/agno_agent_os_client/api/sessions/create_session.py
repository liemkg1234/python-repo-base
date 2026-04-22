from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.agent_session_detail_schema import AgentSessionDetailSchema
from ...models.bad_request_response import BadRequestResponse
from ...models.create_session_request import CreateSessionRequest
from ...models.internal_server_error_response import \
    InternalServerErrorResponse
from ...models.not_found_response import NotFoundResponse
from ...models.session_type import SessionType
from ...models.team_session_detail_schema import TeamSessionDetailSchema
from ...models.unauthenticated_response import UnauthenticatedResponse
from ...models.validation_error_response import ValidationErrorResponse
from ...models.workflow_session_detail_schema import \
    WorkflowSessionDetailSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateSessionRequest,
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
        "method": "post",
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
    AgentSessionDetailSchema
    | TeamSessionDetailSchema
    | WorkflowSessionDetailSchema
    | BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | None
):
    if response.status_code == 201:

        def _parse_response_201(
            data: object,
        ) -> AgentSessionDetailSchema | TeamSessionDetailSchema | WorkflowSessionDetailSchema:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_201_type_0 = AgentSessionDetailSchema.from_dict(data)

                return response_201_type_0
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_201_type_1 = TeamSessionDetailSchema.from_dict(data)

                return response_201_type_1
            except:  # noqa: E722
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_201_type_2 = WorkflowSessionDetailSchema.from_dict(data)

            return response_201_type_2

        response_201 = _parse_response_201(response.json())

        return response_201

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
    AgentSessionDetailSchema
    | TeamSessionDetailSchema
    | WorkflowSessionDetailSchema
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
    body: CreateSessionRequest,
    type_: SessionType | Unset = UNSET,
    db_id: None | str | Unset = UNSET,
) -> Response[
    AgentSessionDetailSchema
    | TeamSessionDetailSchema
    | WorkflowSessionDetailSchema
    | BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
]:
    """Create New Session

     Create a new empty session with optional configuration. Useful for pre-creating sessions with
    specific session_state, metadata, or other properties before running any agent/team/workflow
    interactions. The session can later be used by providing its session_id in run requests.

    Args:
        type_ (SessionType | Unset):
        db_id (None | str | Unset): Database ID to create session in
        body (CreateSessionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentSessionDetailSchema | TeamSessionDetailSchema | WorkflowSessionDetailSchema | BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse]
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
    body: CreateSessionRequest,
    type_: SessionType | Unset = UNSET,
    db_id: None | str | Unset = UNSET,
) -> (
    AgentSessionDetailSchema
    | TeamSessionDetailSchema
    | WorkflowSessionDetailSchema
    | BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | None
):
    """Create New Session

     Create a new empty session with optional configuration. Useful for pre-creating sessions with
    specific session_state, metadata, or other properties before running any agent/team/workflow
    interactions. The session can later be used by providing its session_id in run requests.

    Args:
        type_ (SessionType | Unset):
        db_id (None | str | Unset): Database ID to create session in
        body (CreateSessionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentSessionDetailSchema | TeamSessionDetailSchema | WorkflowSessionDetailSchema | BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse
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
    body: CreateSessionRequest,
    type_: SessionType | Unset = UNSET,
    db_id: None | str | Unset = UNSET,
) -> Response[
    AgentSessionDetailSchema
    | TeamSessionDetailSchema
    | WorkflowSessionDetailSchema
    | BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
]:
    """Create New Session

     Create a new empty session with optional configuration. Useful for pre-creating sessions with
    specific session_state, metadata, or other properties before running any agent/team/workflow
    interactions. The session can later be used by providing its session_id in run requests.

    Args:
        type_ (SessionType | Unset):
        db_id (None | str | Unset): Database ID to create session in
        body (CreateSessionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentSessionDetailSchema | TeamSessionDetailSchema | WorkflowSessionDetailSchema | BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse]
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
    body: CreateSessionRequest,
    type_: SessionType | Unset = UNSET,
    db_id: None | str | Unset = UNSET,
) -> (
    AgentSessionDetailSchema
    | TeamSessionDetailSchema
    | WorkflowSessionDetailSchema
    | BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | None
):
    """Create New Session

     Create a new empty session with optional configuration. Useful for pre-creating sessions with
    specific session_state, metadata, or other properties before running any agent/team/workflow
    interactions. The session can later be used by providing its session_id in run requests.

    Args:
        type_ (SessionType | Unset):
        db_id (None | str | Unset): Database ID to create session in
        body (CreateSessionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentSessionDetailSchema | TeamSessionDetailSchema | WorkflowSessionDetailSchema | BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            type_=type_,
            db_id=db_id,
        )
    ).parsed
