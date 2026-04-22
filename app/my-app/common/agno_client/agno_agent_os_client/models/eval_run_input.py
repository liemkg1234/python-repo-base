from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.eval_type import EvalType
from ..types import UNSET, Unset

T = TypeVar("T", bound="EvalRunInput")


@_attrs_define
class EvalRunInput:
    """
    Attributes:
        eval_type (EvalType):
        input_ (str): Input text/query for the evaluation
        agent_id (None | str | Unset): Agent ID to evaluate
        team_id (None | str | Unset): Team ID to evaluate
        model_id (None | str | Unset): Model ID to use for evaluation
        model_provider (None | str | Unset): Model provider name
        additional_guidelines (None | str | Unset): Additional guidelines for the evaluation
        additional_context (None | str | Unset): Additional context for the evaluation
        num_iterations (int | Unset): Number of times to run the evaluation Default: 1.
        name (None | str | Unset): Name for this evaluation run
        expected_output (None | str | Unset): Expected output for accuracy evaluation
        warmup_runs (int | Unset): Number of warmup runs before measuring performance Default: 0.
        expected_tool_calls (list[str] | None | Unset): Expected tool calls for reliability evaluation
    """

    eval_type: EvalType
    input_: str
    agent_id: None | str | Unset = UNSET
    team_id: None | str | Unset = UNSET
    model_id: None | str | Unset = UNSET
    model_provider: None | str | Unset = UNSET
    additional_guidelines: None | str | Unset = UNSET
    additional_context: None | str | Unset = UNSET
    num_iterations: int | Unset = 1
    name: None | str | Unset = UNSET
    expected_output: None | str | Unset = UNSET
    warmup_runs: int | Unset = 0
    expected_tool_calls: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        eval_type = self.eval_type.value

        input_ = self.input_

        agent_id: None | str | Unset
        if isinstance(self.agent_id, Unset):
            agent_id = UNSET
        else:
            agent_id = self.agent_id

        team_id: None | str | Unset
        if isinstance(self.team_id, Unset):
            team_id = UNSET
        else:
            team_id = self.team_id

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

        additional_guidelines: None | str | Unset
        if isinstance(self.additional_guidelines, Unset):
            additional_guidelines = UNSET
        else:
            additional_guidelines = self.additional_guidelines

        additional_context: None | str | Unset
        if isinstance(self.additional_context, Unset):
            additional_context = UNSET
        else:
            additional_context = self.additional_context

        num_iterations = self.num_iterations

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        expected_output: None | str | Unset
        if isinstance(self.expected_output, Unset):
            expected_output = UNSET
        else:
            expected_output = self.expected_output

        warmup_runs = self.warmup_runs

        expected_tool_calls: list[str] | None | Unset
        if isinstance(self.expected_tool_calls, Unset):
            expected_tool_calls = UNSET
        elif isinstance(self.expected_tool_calls, list):
            expected_tool_calls = self.expected_tool_calls

        else:
            expected_tool_calls = self.expected_tool_calls

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "eval_type": eval_type,
                "input": input_,
            }
        )
        if agent_id is not UNSET:
            field_dict["agent_id"] = agent_id
        if team_id is not UNSET:
            field_dict["team_id"] = team_id
        if model_id is not UNSET:
            field_dict["model_id"] = model_id
        if model_provider is not UNSET:
            field_dict["model_provider"] = model_provider
        if additional_guidelines is not UNSET:
            field_dict["additional_guidelines"] = additional_guidelines
        if additional_context is not UNSET:
            field_dict["additional_context"] = additional_context
        if num_iterations is not UNSET:
            field_dict["num_iterations"] = num_iterations
        if name is not UNSET:
            field_dict["name"] = name
        if expected_output is not UNSET:
            field_dict["expected_output"] = expected_output
        if warmup_runs is not UNSET:
            field_dict["warmup_runs"] = warmup_runs
        if expected_tool_calls is not UNSET:
            field_dict["expected_tool_calls"] = expected_tool_calls

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        eval_type = EvalType(d.pop("eval_type"))

        input_ = d.pop("input")

        def _parse_agent_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        agent_id = _parse_agent_id(d.pop("agent_id", UNSET))

        def _parse_team_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_id = _parse_team_id(d.pop("team_id", UNSET))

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

        def _parse_additional_guidelines(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        additional_guidelines = _parse_additional_guidelines(d.pop("additional_guidelines", UNSET))

        def _parse_additional_context(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        additional_context = _parse_additional_context(d.pop("additional_context", UNSET))

        num_iterations = d.pop("num_iterations", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_expected_output(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expected_output = _parse_expected_output(d.pop("expected_output", UNSET))

        warmup_runs = d.pop("warmup_runs", UNSET)

        def _parse_expected_tool_calls(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                expected_tool_calls_type_0 = cast(list[str], data)

                return expected_tool_calls_type_0
            except:  # noqa: E722
                pass
            return cast(list[str] | None | Unset, data)

        expected_tool_calls = _parse_expected_tool_calls(d.pop("expected_tool_calls", UNSET))

        eval_run_input = cls(
            eval_type=eval_type,
            input_=input_,
            agent_id=agent_id,
            team_id=team_id,
            model_id=model_id,
            model_provider=model_provider,
            additional_guidelines=additional_guidelines,
            additional_context=additional_context,
            num_iterations=num_iterations,
            name=name,
            expected_output=expected_output,
            warmup_runs=warmup_runs,
            expected_tool_calls=expected_tool_calls,
        )

        eval_run_input.additional_properties = d
        return eval_run_input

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
