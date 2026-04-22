from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.bad_request_response import BadRequestResponse
from ...models.eval_filter_type import EvalFilterType
from ...models.internal_server_error_response import \
    InternalServerErrorResponse
from ...models.not_found_response import NotFoundResponse
from ...models.paginated_response_eval_schema import \
    PaginatedResponseEvalSchema
from ...models.sort_order import SortOrder
from ...models.unauthenticated_response import UnauthenticatedResponse
from ...models.validation_error_response import ValidationErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    agent_id: None | str | Unset = UNSET,
    team_id: None | str | Unset = UNSET,
    workflow_id: None | str | Unset = UNSET,
    model_id: None | str | Unset = UNSET,
    type_: EvalFilterType | None | Unset = UNSET,
    limit: int | None | Unset = 20,
    page: int | None | Unset = 1,
    sort_by: None | str | Unset = "created_at",
    sort_order: None | SortOrder | Unset = SortOrder.DESC,
    db_id: None | str | Unset = UNSET,
    eval_types: None | str | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_agent_id: None | str | Unset
    if isinstance(agent_id, Unset):
        json_agent_id = UNSET
    else:
        json_agent_id = agent_id
    params["agent_id"] = json_agent_id

    json_team_id: None | str | Unset
    if isinstance(team_id, Unset):
        json_team_id = UNSET
    else:
        json_team_id = team_id
    params["team_id"] = json_team_id

    json_workflow_id: None | str | Unset
    if isinstance(workflow_id, Unset):
        json_workflow_id = UNSET
    else:
        json_workflow_id = workflow_id
    params["workflow_id"] = json_workflow_id

    json_model_id: None | str | Unset
    if isinstance(model_id, Unset):
        json_model_id = UNSET
    else:
        json_model_id = model_id
    params["model_id"] = json_model_id

    json_type_: None | str | Unset
    if isinstance(type_, Unset):
        json_type_ = UNSET
    elif isinstance(type_, EvalFilterType):
        json_type_ = type_.value
    else:
        json_type_ = type_
    params["type"] = json_type_

    json_limit: int | None | Unset
    if isinstance(limit, Unset):
        json_limit = UNSET
    else:
        json_limit = limit
    params["limit"] = json_limit

    json_page: int | None | Unset
    if isinstance(page, Unset):
        json_page = UNSET
    else:
        json_page = page
    params["page"] = json_page

    json_sort_by: None | str | Unset
    if isinstance(sort_by, Unset):
        json_sort_by = UNSET
    else:
        json_sort_by = sort_by
    params["sort_by"] = json_sort_by

    json_sort_order: None | str | Unset
    if isinstance(sort_order, Unset):
        json_sort_order = UNSET
    elif isinstance(sort_order, SortOrder):
        json_sort_order = sort_order.value
    else:
        json_sort_order = sort_order
    params["sort_order"] = json_sort_order

    json_db_id: None | str | Unset
    if isinstance(db_id, Unset):
        json_db_id = UNSET
    else:
        json_db_id = db_id
    params["db_id"] = json_db_id

    json_eval_types: None | str | Unset
    if isinstance(eval_types, Unset):
        json_eval_types = UNSET
    else:
        json_eval_types = eval_types
    params["eval_types"] = json_eval_types

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/eval-runs",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | PaginatedResponseEvalSchema
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | None
):
    if response.status_code == 200:
        response_200 = PaginatedResponseEvalSchema.from_dict(response.json())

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
    | PaginatedResponseEvalSchema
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
    agent_id: None | str | Unset = UNSET,
    team_id: None | str | Unset = UNSET,
    workflow_id: None | str | Unset = UNSET,
    model_id: None | str | Unset = UNSET,
    type_: EvalFilterType | None | Unset = UNSET,
    limit: int | None | Unset = 20,
    page: int | None | Unset = 1,
    sort_by: None | str | Unset = "created_at",
    sort_order: None | SortOrder | Unset = SortOrder.DESC,
    db_id: None | str | Unset = UNSET,
    eval_types: None | str | Unset = UNSET,
) -> Response[
    BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | PaginatedResponseEvalSchema
    | UnauthenticatedResponse
    | ValidationErrorResponse
]:
    """List Evaluation Runs

     Retrieve paginated evaluation runs with filtering and sorting options. Filter by agent, team,
    workflow, model, or evaluation type.

    Args:
        agent_id (None | str | Unset): Agent ID
        team_id (None | str | Unset): Team ID
        workflow_id (None | str | Unset): Workflow ID
        model_id (None | str | Unset): Model ID
        type_ (EvalFilterType | None | Unset): Filter type
        limit (int | None | Unset): Number of eval runs to return Default: 20.
        page (int | None | Unset): Page number Default: 1.
        sort_by (None | str | Unset): Field to sort by Default: 'created_at'.
        sort_order (None | SortOrder | Unset): Sort order (asc or desc) Default: SortOrder.DESC.
        db_id (None | str | Unset): The ID of the database to use
        eval_types (None | str | Unset): Comma-separated eval types
            (accuracy,performance,reliability)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | PaginatedResponseEvalSchema | UnauthenticatedResponse | ValidationErrorResponse]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        team_id=team_id,
        workflow_id=workflow_id,
        model_id=model_id,
        type_=type_,
        limit=limit,
        page=page,
        sort_by=sort_by,
        sort_order=sort_order,
        db_id=db_id,
        eval_types=eval_types,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    agent_id: None | str | Unset = UNSET,
    team_id: None | str | Unset = UNSET,
    workflow_id: None | str | Unset = UNSET,
    model_id: None | str | Unset = UNSET,
    type_: EvalFilterType | None | Unset = UNSET,
    limit: int | None | Unset = 20,
    page: int | None | Unset = 1,
    sort_by: None | str | Unset = "created_at",
    sort_order: None | SortOrder | Unset = SortOrder.DESC,
    db_id: None | str | Unset = UNSET,
    eval_types: None | str | Unset = UNSET,
) -> (
    BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | PaginatedResponseEvalSchema
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | None
):
    """List Evaluation Runs

     Retrieve paginated evaluation runs with filtering and sorting options. Filter by agent, team,
    workflow, model, or evaluation type.

    Args:
        agent_id (None | str | Unset): Agent ID
        team_id (None | str | Unset): Team ID
        workflow_id (None | str | Unset): Workflow ID
        model_id (None | str | Unset): Model ID
        type_ (EvalFilterType | None | Unset): Filter type
        limit (int | None | Unset): Number of eval runs to return Default: 20.
        page (int | None | Unset): Page number Default: 1.
        sort_by (None | str | Unset): Field to sort by Default: 'created_at'.
        sort_order (None | SortOrder | Unset): Sort order (asc or desc) Default: SortOrder.DESC.
        db_id (None | str | Unset): The ID of the database to use
        eval_types (None | str | Unset): Comma-separated eval types
            (accuracy,performance,reliability)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | PaginatedResponseEvalSchema | UnauthenticatedResponse | ValidationErrorResponse
    """

    return sync_detailed(
        client=client,
        agent_id=agent_id,
        team_id=team_id,
        workflow_id=workflow_id,
        model_id=model_id,
        type_=type_,
        limit=limit,
        page=page,
        sort_by=sort_by,
        sort_order=sort_order,
        db_id=db_id,
        eval_types=eval_types,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    agent_id: None | str | Unset = UNSET,
    team_id: None | str | Unset = UNSET,
    workflow_id: None | str | Unset = UNSET,
    model_id: None | str | Unset = UNSET,
    type_: EvalFilterType | None | Unset = UNSET,
    limit: int | None | Unset = 20,
    page: int | None | Unset = 1,
    sort_by: None | str | Unset = "created_at",
    sort_order: None | SortOrder | Unset = SortOrder.DESC,
    db_id: None | str | Unset = UNSET,
    eval_types: None | str | Unset = UNSET,
) -> Response[
    BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | PaginatedResponseEvalSchema
    | UnauthenticatedResponse
    | ValidationErrorResponse
]:
    """List Evaluation Runs

     Retrieve paginated evaluation runs with filtering and sorting options. Filter by agent, team,
    workflow, model, or evaluation type.

    Args:
        agent_id (None | str | Unset): Agent ID
        team_id (None | str | Unset): Team ID
        workflow_id (None | str | Unset): Workflow ID
        model_id (None | str | Unset): Model ID
        type_ (EvalFilterType | None | Unset): Filter type
        limit (int | None | Unset): Number of eval runs to return Default: 20.
        page (int | None | Unset): Page number Default: 1.
        sort_by (None | str | Unset): Field to sort by Default: 'created_at'.
        sort_order (None | SortOrder | Unset): Sort order (asc or desc) Default: SortOrder.DESC.
        db_id (None | str | Unset): The ID of the database to use
        eval_types (None | str | Unset): Comma-separated eval types
            (accuracy,performance,reliability)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | PaginatedResponseEvalSchema | UnauthenticatedResponse | ValidationErrorResponse]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        team_id=team_id,
        workflow_id=workflow_id,
        model_id=model_id,
        type_=type_,
        limit=limit,
        page=page,
        sort_by=sort_by,
        sort_order=sort_order,
        db_id=db_id,
        eval_types=eval_types,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    agent_id: None | str | Unset = UNSET,
    team_id: None | str | Unset = UNSET,
    workflow_id: None | str | Unset = UNSET,
    model_id: None | str | Unset = UNSET,
    type_: EvalFilterType | None | Unset = UNSET,
    limit: int | None | Unset = 20,
    page: int | None | Unset = 1,
    sort_by: None | str | Unset = "created_at",
    sort_order: None | SortOrder | Unset = SortOrder.DESC,
    db_id: None | str | Unset = UNSET,
    eval_types: None | str | Unset = UNSET,
) -> (
    BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | PaginatedResponseEvalSchema
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | None
):
    """List Evaluation Runs

     Retrieve paginated evaluation runs with filtering and sorting options. Filter by agent, team,
    workflow, model, or evaluation type.

    Args:
        agent_id (None | str | Unset): Agent ID
        team_id (None | str | Unset): Team ID
        workflow_id (None | str | Unset): Workflow ID
        model_id (None | str | Unset): Model ID
        type_ (EvalFilterType | None | Unset): Filter type
        limit (int | None | Unset): Number of eval runs to return Default: 20.
        page (int | None | Unset): Page number Default: 1.
        sort_by (None | str | Unset): Field to sort by Default: 'created_at'.
        sort_order (None | SortOrder | Unset): Sort order (asc or desc) Default: SortOrder.DESC.
        db_id (None | str | Unset): The ID of the database to use
        eval_types (None | str | Unset): Comma-separated eval types
            (accuracy,performance,reliability)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | PaginatedResponseEvalSchema | UnauthenticatedResponse | ValidationErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            agent_id=agent_id,
            team_id=team_id,
            workflow_id=workflow_id,
            model_id=model_id,
            type_=type_,
            limit=limit,
            page=page,
            sort_by=sort_by,
            sort_order=sort_order,
            db_id=db_id,
            eval_types=eval_types,
        )
    ).parsed
