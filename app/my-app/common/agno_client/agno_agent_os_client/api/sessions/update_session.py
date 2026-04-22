from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.agent_session_detail_schema import AgentSessionDetailSchema
from ...models.bad_request_response import BadRequestResponse
from ...models.internal_server_error_response import \
    InternalServerErrorResponse
from ...models.not_found_response import NotFoundResponse
from ...models.session_type import SessionType
from ...models.team_session_detail_schema import TeamSessionDetailSchema
from ...models.unauthenticated_response import UnauthenticatedResponse
from ...models.update_session_request import UpdateSessionRequest
from ...models.validation_error_response import ValidationErrorResponse
from ...models.workflow_session_detail_schema import \
    WorkflowSessionDetailSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    session_id: str,
    *,
    body: UpdateSessionRequest,
    type_: SessionType | Unset = UNSET,
    user_id: None | str | Unset = UNSET,
    db_id: None | str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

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

    json_db_id: None | str | Unset
    if isinstance(db_id, Unset):
        json_db_id = UNSET
    else:
        json_db_id = db_id
    params["db_id"] = json_db_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": f"/sessions/{session_id}",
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
    if response.status_code == 200:

        def _parse_response_200(
            data: object,
        ) -> AgentSessionDetailSchema | TeamSessionDetailSchema | WorkflowSessionDetailSchema:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_200_type_0 = AgentSessionDetailSchema.from_dict(data)

                return response_200_type_0
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_200_type_1 = TeamSessionDetailSchema.from_dict(data)

                return response_200_type_1
            except:  # noqa: E722
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_200_type_2 = WorkflowSessionDetailSchema.from_dict(data)

            return response_200_type_2

        response_200 = _parse_response_200(response.json())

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
    session_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateSessionRequest,
    type_: SessionType | Unset = UNSET,
    user_id: None | str | Unset = UNSET,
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
    """Update Session

     Update session properties such as session_name, session_state, metadata, or summary. Use this
    endpoint to modify the session name, update state, add metadata, or update the session summary.

    Args:
        session_id (str): Session ID to update
        type_ (SessionType | Unset):
        user_id (None | str | Unset): User ID
        db_id (None | str | Unset): Database ID to use for update operation
        body (UpdateSessionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentSessionDetailSchema | TeamSessionDetailSchema | WorkflowSessionDetailSchema | BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse]
    """

    kwargs = _get_kwargs(
        session_id=session_id,
        body=body,
        type_=type_,
        user_id=user_id,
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
    body: UpdateSessionRequest,
    type_: SessionType | Unset = UNSET,
    user_id: None | str | Unset = UNSET,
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
    """Update Session

     Update session properties such as session_name, session_state, metadata, or summary. Use this
    endpoint to modify the session name, update state, add metadata, or update the session summary.

    Args:
        session_id (str): Session ID to update
        type_ (SessionType | Unset):
        user_id (None | str | Unset): User ID
        db_id (None | str | Unset): Database ID to use for update operation
        body (UpdateSessionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentSessionDetailSchema | TeamSessionDetailSchema | WorkflowSessionDetailSchema | BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse
    """

    return sync_detailed(
        session_id=session_id,
        client=client,
        body=body,
        type_=type_,
        user_id=user_id,
        db_id=db_id,
    ).parsed


async def asyncio_detailed(
    session_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateSessionRequest,
    type_: SessionType | Unset = UNSET,
    user_id: None | str | Unset = UNSET,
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
    """Update Session

     Update session properties such as session_name, session_state, metadata, or summary. Use this
    endpoint to modify the session name, update state, add metadata, or update the session summary.

    Args:
        session_id (str): Session ID to update
        type_ (SessionType | Unset):
        user_id (None | str | Unset): User ID
        db_id (None | str | Unset): Database ID to use for update operation
        body (UpdateSessionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentSessionDetailSchema | TeamSessionDetailSchema | WorkflowSessionDetailSchema | BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse]
    """

    kwargs = _get_kwargs(
        session_id=session_id,
        body=body,
        type_=type_,
        user_id=user_id,
        db_id=db_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    session_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateSessionRequest,
    type_: SessionType | Unset = UNSET,
    user_id: None | str | Unset = UNSET,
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
    """Update Session

     Update session properties such as session_name, session_state, metadata, or summary. Use this
    endpoint to modify the session name, update state, add metadata, or update the session summary.

    Args:
        session_id (str): Session ID to update
        type_ (SessionType | Unset):
        user_id (None | str | Unset): User ID
        db_id (None | str | Unset): Database ID to use for update operation
        body (UpdateSessionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentSessionDetailSchema | TeamSessionDetailSchema | WorkflowSessionDetailSchema | BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse
    """

    return (
        await asyncio_detailed(
            session_id=session_id,
            client=client,
            body=body,
            type_=type_,
            user_id=user_id,
            db_id=db_id,
        )
    ).parsed
