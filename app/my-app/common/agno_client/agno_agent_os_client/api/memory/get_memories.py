from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.bad_request_response import BadRequestResponse
from ...models.internal_server_error_response import \
    InternalServerErrorResponse
from ...models.not_found_response import NotFoundResponse
from ...models.paginated_response_user_memory_schema import \
    PaginatedResponseUserMemorySchema
from ...models.sort_order import SortOrder
from ...models.unauthenticated_response import UnauthenticatedResponse
from ...models.validation_error_response import ValidationErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    user_id: None | str | Unset = UNSET,
    agent_id: None | str | Unset = UNSET,
    team_id: None | str | Unset = UNSET,
    search_content: None | str | Unset = UNSET,
    limit: int | None | Unset = 20,
    page: int | None | Unset = 1,
    sort_by: None | str | Unset = "updated_at",
    sort_order: None | SortOrder | Unset = SortOrder.DESC,
    db_id: None | str | Unset = UNSET,
    topics: list[str] | None | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_user_id: None | str | Unset
    if isinstance(user_id, Unset):
        json_user_id = UNSET
    else:
        json_user_id = user_id
    params["user_id"] = json_user_id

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

    json_search_content: None | str | Unset
    if isinstance(search_content, Unset):
        json_search_content = UNSET
    else:
        json_search_content = search_content
    params["search_content"] = json_search_content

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

    json_topics: list[str] | None | Unset
    if isinstance(topics, Unset):
        json_topics = UNSET
    elif isinstance(topics, list):
        json_topics = topics

    else:
        json_topics = topics
    params["topics"] = json_topics

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/memories",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | PaginatedResponseUserMemorySchema
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | None
):
    if response.status_code == 200:
        response_200 = PaginatedResponseUserMemorySchema.from_dict(response.json())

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
    | PaginatedResponseUserMemorySchema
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
    user_id: None | str | Unset = UNSET,
    agent_id: None | str | Unset = UNSET,
    team_id: None | str | Unset = UNSET,
    search_content: None | str | Unset = UNSET,
    limit: int | None | Unset = 20,
    page: int | None | Unset = 1,
    sort_by: None | str | Unset = "updated_at",
    sort_order: None | SortOrder | Unset = SortOrder.DESC,
    db_id: None | str | Unset = UNSET,
    topics: list[str] | None | Unset = UNSET,
) -> Response[
    BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | PaginatedResponseUserMemorySchema
    | UnauthenticatedResponse
    | ValidationErrorResponse
]:
    """List Memories

     Retrieve paginated list of user memories with filtering and search capabilities. Filter by user,
    agent, team, topics, or search within memory content.

    Args:
        user_id (None | str | Unset): Filter memories by user ID
        agent_id (None | str | Unset): Filter memories by agent ID
        team_id (None | str | Unset): Filter memories by team ID
        search_content (None | str | Unset): Fuzzy search within memory content
        limit (int | None | Unset): Number of memories to return per page Default: 20.
        page (int | None | Unset): Page number for pagination Default: 1.
        sort_by (None | str | Unset): Field to sort memories by Default: 'updated_at'.
        sort_order (None | SortOrder | Unset): Sort order (asc or desc) Default: SortOrder.DESC.
        db_id (None | str | Unset): Database ID to query memories from
        topics (list[str] | None | Unset): Comma-separated list of topics to filter by

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | PaginatedResponseUserMemorySchema | UnauthenticatedResponse | ValidationErrorResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        agent_id=agent_id,
        team_id=team_id,
        search_content=search_content,
        limit=limit,
        page=page,
        sort_by=sort_by,
        sort_order=sort_order,
        db_id=db_id,
        topics=topics,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    user_id: None | str | Unset = UNSET,
    agent_id: None | str | Unset = UNSET,
    team_id: None | str | Unset = UNSET,
    search_content: None | str | Unset = UNSET,
    limit: int | None | Unset = 20,
    page: int | None | Unset = 1,
    sort_by: None | str | Unset = "updated_at",
    sort_order: None | SortOrder | Unset = SortOrder.DESC,
    db_id: None | str | Unset = UNSET,
    topics: list[str] | None | Unset = UNSET,
) -> (
    BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | PaginatedResponseUserMemorySchema
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | None
):
    """List Memories

     Retrieve paginated list of user memories with filtering and search capabilities. Filter by user,
    agent, team, topics, or search within memory content.

    Args:
        user_id (None | str | Unset): Filter memories by user ID
        agent_id (None | str | Unset): Filter memories by agent ID
        team_id (None | str | Unset): Filter memories by team ID
        search_content (None | str | Unset): Fuzzy search within memory content
        limit (int | None | Unset): Number of memories to return per page Default: 20.
        page (int | None | Unset): Page number for pagination Default: 1.
        sort_by (None | str | Unset): Field to sort memories by Default: 'updated_at'.
        sort_order (None | SortOrder | Unset): Sort order (asc or desc) Default: SortOrder.DESC.
        db_id (None | str | Unset): Database ID to query memories from
        topics (list[str] | None | Unset): Comma-separated list of topics to filter by

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | PaginatedResponseUserMemorySchema | UnauthenticatedResponse | ValidationErrorResponse
    """

    return sync_detailed(
        client=client,
        user_id=user_id,
        agent_id=agent_id,
        team_id=team_id,
        search_content=search_content,
        limit=limit,
        page=page,
        sort_by=sort_by,
        sort_order=sort_order,
        db_id=db_id,
        topics=topics,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    user_id: None | str | Unset = UNSET,
    agent_id: None | str | Unset = UNSET,
    team_id: None | str | Unset = UNSET,
    search_content: None | str | Unset = UNSET,
    limit: int | None | Unset = 20,
    page: int | None | Unset = 1,
    sort_by: None | str | Unset = "updated_at",
    sort_order: None | SortOrder | Unset = SortOrder.DESC,
    db_id: None | str | Unset = UNSET,
    topics: list[str] | None | Unset = UNSET,
) -> Response[
    BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | PaginatedResponseUserMemorySchema
    | UnauthenticatedResponse
    | ValidationErrorResponse
]:
    """List Memories

     Retrieve paginated list of user memories with filtering and search capabilities. Filter by user,
    agent, team, topics, or search within memory content.

    Args:
        user_id (None | str | Unset): Filter memories by user ID
        agent_id (None | str | Unset): Filter memories by agent ID
        team_id (None | str | Unset): Filter memories by team ID
        search_content (None | str | Unset): Fuzzy search within memory content
        limit (int | None | Unset): Number of memories to return per page Default: 20.
        page (int | None | Unset): Page number for pagination Default: 1.
        sort_by (None | str | Unset): Field to sort memories by Default: 'updated_at'.
        sort_order (None | SortOrder | Unset): Sort order (asc or desc) Default: SortOrder.DESC.
        db_id (None | str | Unset): Database ID to query memories from
        topics (list[str] | None | Unset): Comma-separated list of topics to filter by

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | PaginatedResponseUserMemorySchema | UnauthenticatedResponse | ValidationErrorResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        agent_id=agent_id,
        team_id=team_id,
        search_content=search_content,
        limit=limit,
        page=page,
        sort_by=sort_by,
        sort_order=sort_order,
        db_id=db_id,
        topics=topics,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    user_id: None | str | Unset = UNSET,
    agent_id: None | str | Unset = UNSET,
    team_id: None | str | Unset = UNSET,
    search_content: None | str | Unset = UNSET,
    limit: int | None | Unset = 20,
    page: int | None | Unset = 1,
    sort_by: None | str | Unset = "updated_at",
    sort_order: None | SortOrder | Unset = SortOrder.DESC,
    db_id: None | str | Unset = UNSET,
    topics: list[str] | None | Unset = UNSET,
) -> (
    BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | PaginatedResponseUserMemorySchema
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | None
):
    """List Memories

     Retrieve paginated list of user memories with filtering and search capabilities. Filter by user,
    agent, team, topics, or search within memory content.

    Args:
        user_id (None | str | Unset): Filter memories by user ID
        agent_id (None | str | Unset): Filter memories by agent ID
        team_id (None | str | Unset): Filter memories by team ID
        search_content (None | str | Unset): Fuzzy search within memory content
        limit (int | None | Unset): Number of memories to return per page Default: 20.
        page (int | None | Unset): Page number for pagination Default: 1.
        sort_by (None | str | Unset): Field to sort memories by Default: 'updated_at'.
        sort_order (None | SortOrder | Unset): Sort order (asc or desc) Default: SortOrder.DESC.
        db_id (None | str | Unset): Database ID to query memories from
        topics (list[str] | None | Unset): Comma-separated list of topics to filter by

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | PaginatedResponseUserMemorySchema | UnauthenticatedResponse | ValidationErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            user_id=user_id,
            agent_id=agent_id,
            team_id=team_id,
            search_content=search_content,
            limit=limit,
            page=page,
            sort_by=sort_by,
            sort_order=sort_order,
            db_id=db_id,
            topics=topics,
        )
    ).parsed
