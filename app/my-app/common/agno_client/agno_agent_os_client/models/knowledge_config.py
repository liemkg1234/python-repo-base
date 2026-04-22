from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.database_config_knowledge_domain_config import \
        DatabaseConfigKnowledgeDomainConfig


T = TypeVar("T", bound="KnowledgeConfig")


@_attrs_define
class KnowledgeConfig:
    """Configuration for the Knowledge domain of the AgentOS

    Attributes:
        display_name (None | str | Unset):
        dbs (list[DatabaseConfigKnowledgeDomainConfig] | None | Unset):
    """

    display_name: None | str | Unset = UNSET
    dbs: list[DatabaseConfigKnowledgeDomainConfig] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        dbs: list[dict[str, Any]] | None | Unset
        if isinstance(self.dbs, Unset):
            dbs = UNSET
        elif isinstance(self.dbs, list):
            dbs = []
            for dbs_type_0_item_data in self.dbs:
                dbs_type_0_item = dbs_type_0_item_data.to_dict()
                dbs.append(dbs_type_0_item)

        else:
            dbs = self.dbs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if dbs is not UNSET:
            field_dict["dbs"] = dbs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.database_config_knowledge_domain_config import \
            DatabaseConfigKnowledgeDomainConfig

        d = dict(src_dict)

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("display_name", UNSET))

        def _parse_dbs(data: object) -> list[DatabaseConfigKnowledgeDomainConfig] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                dbs_type_0 = []
                _dbs_type_0 = data
                for dbs_type_0_item_data in _dbs_type_0:
                    dbs_type_0_item = DatabaseConfigKnowledgeDomainConfig.from_dict(dbs_type_0_item_data)

                    dbs_type_0.append(dbs_type_0_item)

                return dbs_type_0
            except:  # noqa: E722
                pass
            return cast(list[DatabaseConfigKnowledgeDomainConfig] | None | Unset, data)

        dbs = _parse_dbs(d.pop("dbs", UNSET))

        knowledge_config = cls(
            display_name=display_name,
            dbs=dbs,
        )

        knowledge_config.additional_properties = d
        return knowledge_config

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
