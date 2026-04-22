from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.eval_type import EvalType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.eval_schema_eval_data import EvalSchemaEvalData
    from ..models.eval_schema_eval_input_type_0 import EvalSchemaEvalInputType0


T = TypeVar("T", bound="EvalSchema")


@_attrs_define
class EvalSchema:
    """
    Attributes:
        id (str): Unique identifier for the evaluation run
        eval_type (EvalType):
        eval_data (EvalSchemaEvalData): Evaluation results and metrics
        agent_id (None | str | Unset): Agent ID that was evaluated
        model_id (None | str | Unset): Model ID used in evaluation
        model_provider (None | str | Unset): Model provider name
        team_id (None | str | Unset): Team ID that was evaluated
        workflow_id (None | str | Unset): Workflow ID that was evaluated
        name (None | str | Unset): Name of the evaluation run
        evaluated_component_name (None | str | Unset): Name of the evaluated component
        eval_input (EvalSchemaEvalInputType0 | None | Unset): Input parameters used for the evaluation
        created_at (datetime.datetime | None | Unset): Timestamp when evaluation was created
        updated_at (datetime.datetime | None | Unset): Timestamp when evaluation was last updated
    """

    id: str
    eval_type: EvalType
    eval_data: EvalSchemaEvalData
    agent_id: None | str | Unset = UNSET
    model_id: None | str | Unset = UNSET
    model_provider: None | str | Unset = UNSET
    team_id: None | str | Unset = UNSET
    workflow_id: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    evaluated_component_name: None | str | Unset = UNSET
    eval_input: EvalSchemaEvalInputType0 | None | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.eval_schema_eval_input_type_0 import \
            EvalSchemaEvalInputType0

        id = self.id

        eval_type = self.eval_type.value

        eval_data = self.eval_data.to_dict()

        agent_id: None | str | Unset
        if isinstance(self.agent_id, Unset):
            agent_id = UNSET
        else:
            agent_id = self.agent_id

        model_id: None | str | Unset
        if isinstance(self.model_id, Unset):
            model_id = UNSET
        else:
            model_id = self.model_id

        model_provider: None | str | Unset
        if isinstance(self.model_provider, Unset):
            model_provider = UNSET
        else:
            model_provider = self.model_provider

        team_id: None | str | Unset
        if isinstance(self.team_id, Unset):
            team_id = UNSET
        else:
            team_id = self.team_id

        workflow_id: None | str | Unset
        if isinstance(self.workflow_id, Unset):
            workflow_id = UNSET
        else:
            workflow_id = self.workflow_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        evaluated_component_name: None | str | Unset
        if isinstance(self.evaluated_component_name, Unset):
            evaluated_component_name = UNSET
        else:
            evaluated_component_name = self.evaluated_component_name

        eval_input: dict[str, Any] | None | Unset
        if isinstance(self.eval_input, Unset):
            eval_input = UNSET
        elif isinstance(self.eval_input, EvalSchemaEvalInputType0):
            eval_input = self.eval_input.to_dict()
        else:
            eval_input = self.eval_input

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "eval_type": eval_type,
                "eval_data": eval_data,
            }
        )
        if agent_id is not UNSET:
            field_dict["agent_id"] = agent_id
        if model_id is not UNSET:
            field_dict["model_id"] = model_id
        if model_provider is not UNSET:
            field_dict["model_provider"] = model_provider
        if team_id is not UNSET:
            field_dict["team_id"] = team_id
        if workflow_id is not UNSET:
            field_dict["workflow_id"] = workflow_id
        if name is not UNSET:
            field_dict["name"] = name
        if evaluated_component_name is not UNSET:
            field_dict["evaluated_component_name"] = evaluated_component_name
        if eval_input is not UNSET:
            field_dict["eval_input"] = eval_input
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.eval_schema_eval_data import EvalSchemaEvalData
        from ..models.eval_schema_eval_input_type_0 import \
            EvalSchemaEvalInputType0

        d = dict(src_dict)
        id = d.pop("id")

        eval_type = EvalType(d.pop("eval_type"))

        eval_data = EvalSchemaEvalData.from_dict(d.pop("eval_data"))

        def _parse_agent_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        agent_id = _parse_agent_id(d.pop("agent_id", UNSET))

        def _parse_model_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model_id = _parse_model_id(d.pop("model_id", UNSET))

        def _parse_model_provider(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model_provider = _parse_model_provider(d.pop("model_provider", UNSET))

        def _parse_team_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_id = _parse_team_id(d.pop("team_id", UNSET))

        def _parse_workflow_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        workflow_id = _parse_workflow_id(d.pop("workflow_id", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_evaluated_component_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        evaluated_component_name = _parse_evaluated_component_name(d.pop("evaluated_component_name", UNSET))

        def _parse_eval_input(data: object) -> EvalSchemaEvalInputType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                eval_input_type_0 = EvalSchemaEvalInputType0.from_dict(data)

                return eval_input_type_0
            except:  # noqa: E722
                pass
            return cast(EvalSchemaEvalInputType0 | None | Unset, data)

        eval_input = _parse_eval_input(d.pop("eval_input", UNSET))

        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = isoparse(data)

                return created_at_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = isoparse(data)

                return updated_at_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updated_at", UNSET))

        eval_schema = cls(
            id=id,
            eval_type=eval_type,
            eval_data=eval_data,
            agent_id=agent_id,
            model_id=model_id,
            model_provider=model_provider,
            team_id=team_id,
            workflow_id=workflow_id,
            name=name,
            evaluated_component_name=evaluated_component_name,
            eval_input=eval_input,
            created_at=created_at,
            updated_at=updated_at,
        )

        eval_schema.additional_properties = d
        return eval_schema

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
