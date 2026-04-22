from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.bad_request_response import BadRequestResponse
from ...models.body_create_workflow_run import BodyCreateWorkflowRun
from ...models.internal_server_error_response import \
    InternalServerErrorResponse
from ...models.not_found_response import NotFoundResponse
from ...models.unauthenticated_response import UnauthenticatedResponse
from ...models.validation_error_response import ValidationErrorResponse
from ...types import Response


def _get_kwargs(
    workflow_id: str,
    *,
    body: BodyCreateWorkflowRun,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/workflows/{workflow_id}/runs",
    }

    _kwargs["data"] = body.to_dict()

    headers["Content-Type"] = "application/x-www-form-urlencoded"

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
    if response.status_code == 200:
        response_200 = response.json()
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
    workflow_id: str,
    *,
    client: AuthenticatedClient,
    body: BodyCreateWorkflowRun,
) -> Response[
    Any
    | BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
]:
    """Execute Workflow

     Execute a workflow with the provided input data. Workflows can run in streaming or batch mode.

    **Execution Modes:**
    - **Streaming (`stream=true`)**: Real-time step-by-step execution updates via SSE
    - **Non-Streaming (`stream=false`)**: Complete workflow execution with final result

    **Workflow Execution Process:**
    1. Input validation against workflow schema
    2. Sequential or parallel step execution based on workflow design
    3. Data flow between steps with transformation
    4. Error handling and automatic retries where configured
    5. Final result compilation and response

    **Session Management:**
    Workflows support session continuity for stateful execution across multiple runs.

    Args:
        workflow_id (str):
        body (BodyCreateWorkflowRun):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse]
    """

    kwargs = _get_kwargs(
        workflow_id=workflow_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    workflow_id: str,
    *,
    client: AuthenticatedClient,
    body: BodyCreateWorkflowRun,
) -> (
    Any
    | BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | None
):
    """Execute Workflow

     Execute a workflow with the provided input data. Workflows can run in streaming or batch mode.

    **Execution Modes:**
    - **Streaming (`stream=true`)**: Real-time step-by-step execution updates via SSE
    - **Non-Streaming (`stream=false`)**: Complete workflow execution with final result

    **Workflow Execution Process:**
    1. Input validation against workflow schema
    2. Sequential or parallel step execution based on workflow design
    3. Data flow between steps with transformation
    4. Error handling and automatic retries where configured
    5. Final result compilation and response

    **Session Management:**
    Workflows support session continuity for stateful execution across multiple runs.

    Args:
        workflow_id (str):
        body (BodyCreateWorkflowRun):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse
    """

    return sync_detailed(
        workflow_id=workflow_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    workflow_id: str,
    *,
    client: AuthenticatedClient,
    body: BodyCreateWorkflowRun,
) -> Response[
    Any
    | BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
]:
    """Execute Workflow

     Execute a workflow with the provided input data. Workflows can run in streaming or batch mode.

    **Execution Modes:**
    - **Streaming (`stream=true`)**: Real-time step-by-step execution updates via SSE
    - **Non-Streaming (`stream=false`)**: Complete workflow execution with final result

    **Workflow Execution Process:**
    1. Input validation against workflow schema
    2. Sequential or parallel step execution based on workflow design
    3. Data flow between steps with transformation
    4. Error handling and automatic retries where configured
    5. Final result compilation and response

    **Session Management:**
    Workflows support session continuity for stateful execution across multiple runs.

    Args:
        workflow_id (str):
        body (BodyCreateWorkflowRun):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse]
    """

    kwargs = _get_kwargs(
        workflow_id=workflow_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    workflow_id: str,
    *,
    client: AuthenticatedClient,
    body: BodyCreateWorkflowRun,
) -> (
    Any
    | BadRequestResponse
    | InternalServerErrorResponse
    | NotFoundResponse
    | UnauthenticatedResponse
    | ValidationErrorResponse
    | None
):
    """Execute Workflow

     Execute a workflow with the provided input data. Workflows can run in streaming or batch mode.

    **Execution Modes:**
    - **Streaming (`stream=true`)**: Real-time step-by-step execution updates via SSE
    - **Non-Streaming (`stream=false`)**: Complete workflow execution with final result

    **Workflow Execution Process:**
    1. Input validation against workflow schema
    2. Sequential or parallel step execution based on workflow design
    3. Data flow between steps with transformation
    4. Error handling and automatic retries where configured
    5. Final result compilation and response

    **Session Management:**
    Workflows support session continuity for stateful execution across multiple runs.

    Args:
        workflow_id (str):
        body (BodyCreateWorkflowRun):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BadRequestResponse | InternalServerErrorResponse | NotFoundResponse | UnauthenticatedResponse | ValidationErrorResponse
    """

    return (
        await asyncio_detailed(
            workflow_id=workflow_id,
            client=client,
            body=body,
        )
    ).parsed
