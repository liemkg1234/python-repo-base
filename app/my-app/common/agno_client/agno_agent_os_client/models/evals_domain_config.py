from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EvalsDomainConfig")


@_attrs_define
class EvalsDomainConfig:
    """Configuration for the Evals domain of the AgentOS

    Attributes:
        display_name (None | str | Unset):
        available_models (list[str] | None | Unset):
    """

    display_name: None | str | Unset = UNSET
    available_models: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        available_models: list[str] | None | Unset
        if isinstance(self.available_models, Unset):
            available_models = UNSET
        elif isinstance(self.available_models, list):
            available_models = self.available_models

        else:
            available_models = self.available_models

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if available_models is not UNSET:
            field_dict["available_models"] = available_models

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("display_name", UNSET))

        def _parse_available_models(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                available_models_type_0 = cast(list[str], data)

                return available_models_type_0
            except:  # noqa: E722
                pass
            return cast(list[str] | None | Unset, data)

        available_models = _parse_available_models(d.pop("available_models", UNSET))

        evals_domain_config = cls(
            display_name=display_name,
            available_models=available_models,
        )

        evals_domain_config.additional_properties = d
        return evals_domain_config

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
