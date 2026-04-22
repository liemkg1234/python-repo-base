from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_response import AgentResponse
    from ..models.team_response import TeamResponse
    from ..models.workflow_response_input_schema_type_0 import \
        WorkflowResponseInputSchemaType0
    from ..models.workflow_response_metadata_type_0 import \
        WorkflowResponseMetadataType0
    from ..models.workflow_response_steps_type_0_item import \
        WorkflowResponseStepsType0Item


T = TypeVar("T", bound="WorkflowResponse")


@_attrs_define
class WorkflowResponse:
    """
    Attributes:
        id (None | str | Unset): Unique identifier for the workflow
        name (None | str | Unset): Name of the workflow
        db_id (None | str | Unset): Database identifier
        description (None | str | Unset): Description of the workflow
        input_schema (None | Unset | WorkflowResponseInputSchemaType0): Input schema for the workflow
        steps (list[WorkflowResponseStepsType0Item] | None | Unset): List of workflow steps
        agent (AgentResponse | None | Unset): Agent configuration if used
        team (None | TeamResponse | Unset): Team configuration if used
        metadata (None | Unset | WorkflowResponseMetadataType0): Additional metadata
    """

    id: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    db_id: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    input_schema: None | Unset | WorkflowResponseInputSchemaType0 = UNSET
    steps: list[WorkflowResponseStepsType0Item] | None | Unset = UNSET
    agent: AgentResponse | None | Unset = UNSET
    team: None | TeamResponse | Unset = UNSET
    metadata: None | Unset | WorkflowResponseMetadataType0 = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_response import AgentResponse
        from ..models.team_response import TeamResponse
        from ..models.workflow_response_input_schema_type_0 import \
            WorkflowResponseInputSchemaType0
        from ..models.workflow_response_metadata_type_0 import \
            WorkflowResponseMetadataType0

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        db_id: None | str | Unset
        if isinstance(self.db_id, Unset):
            db_id = UNSET
        else:
            db_id = self.db_id

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        input_schema: dict[str, Any] | None | Unset
        if isinstance(self.input_schema, Unset):
            input_schema = UNSET
        elif isinstance(self.input_schema, WorkflowResponseInputSchemaType0):
            input_schema = self.input_schema.to_dict()
        else:
            input_schema = self.input_schema

        steps: list[dict[str, Any]] | None | Unset
        if isinstance(self.steps, Unset):
            steps = UNSET
        elif isinstance(self.steps, list):
            steps = []
            for steps_type_0_item_data in self.steps:
                steps_type_0_item = steps_type_0_item_data.to_dict()
                steps.append(steps_type_0_item)

        else:
            steps = self.steps

        agent: dict[str, Any] | None | Unset
        if isinstance(self.agent, Unset):
            agent = UNSET
        elif isinstance(self.agent, AgentResponse):
            agent = self.agent.to_dict()
        else:
            agent = self.agent

        team: dict[str, Any] | None | Unset
        if isinstance(self.team, Unset):
            team = UNSET
        elif isinstance(self.team, TeamResponse):
            team = self.team.to_dict()
        else:
            team = self.team

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, WorkflowResponseMetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if db_id is not UNSET:
            field_dict["db_id"] = db_id
        if description is not UNSET:
            field_dict["description"] = description
        if input_schema is not UNSET:
            field_dict["input_schema"] = input_schema
        if steps is not UNSET:
            field_dict["steps"] = steps
        if agent is not UNSET:
            field_dict["agent"] = agent
        if team is not UNSET:
            field_dict["team"] = team
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_response import AgentResponse
        from ..models.team_response import TeamResponse
        from ..models.workflow_response_input_schema_type_0 import \
            WorkflowResponseInputSchemaType0
        from ..models.workflow_response_metadata_type_0 import \
            WorkflowResponseMetadataType0
        from ..models.workflow_response_steps_type_0_item import \
            WorkflowResponseStepsType0Item

        d = dict(src_dict)

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_db_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        db_id = _parse_db_id(d.pop("db_id", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_input_schema(data: object) -> None | Unset | WorkflowResponseInputSchemaType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                input_schema_type_0 = WorkflowResponseInputSchemaType0.from_dict(data)

                return input_schema_type_0
            except:  # noqa: E722
                pass
            return cast(None | Unset | WorkflowResponseInputSchemaType0, data)

        input_schema = _parse_input_schema(d.pop("input_schema", UNSET))

        def _parse_steps(data: object) -> list[WorkflowResponseStepsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                steps_type_0 = []
                _steps_type_0 = data
                for steps_type_0_item_data in _steps_type_0:
                    steps_type_0_item = WorkflowResponseStepsType0Item.from_dict(steps_type_0_item_data)

                    steps_type_0.append(steps_type_0_item)

                return steps_type_0
            except:  # noqa: E722
                pass
            return cast(list[WorkflowResponseStepsType0Item] | None | Unset, data)

        steps = _parse_steps(d.pop("steps", UNSET))

        def _parse_agent(data: object) -> AgentResponse | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                agent_type_0 = AgentResponse.from_dict(data)

                return agent_type_0
            except:  # noqa: E722
                pass
            return cast(AgentResponse | None | Unset, data)

        agent = _parse_agent(d.pop("agent", UNSET))

        def _parse_team(data: object) -> None | TeamResponse | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                team_type_0 = TeamResponse.from_dict(data)

                return team_type_0
            except:  # noqa: E722
                pass
            return cast(None | TeamResponse | Unset, data)

        team = _parse_team(d.pop("team", UNSET))

        def _parse_metadata(data: object) -> None | Unset | WorkflowResponseMetadataType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = WorkflowResponseMetadataType0.from_dict(data)

                return metadata_type_0
            except:  # noqa: E722
                pass
            return cast(None | Unset | WorkflowResponseMetadataType0, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        workflow_response = cls(
            id=id,
            name=name,
            db_id=db_id,
            description=description,
            input_schema=input_schema,
            steps=steps,
            agent=agent,
            team=team,
            metadata=metadata,
        )

        workflow_response.additional_properties = d
        return workflow_response

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
