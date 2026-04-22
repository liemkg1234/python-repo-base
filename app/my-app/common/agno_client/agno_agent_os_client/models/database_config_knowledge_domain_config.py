from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.knowledge_domain_config import KnowledgeDomainConfig


T = TypeVar("T", bound="DatabaseConfigKnowledgeDomainConfig")


@_attrs_define
class DatabaseConfigKnowledgeDomainConfig:
    """
    Attributes:
        db_id (str):
        domain_config (KnowledgeDomainConfig | None | Unset):
    """

    db_id: str
    domain_config: KnowledgeDomainConfig | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.knowledge_domain_config import KnowledgeDomainConfig

        db_id = self.db_id

        domain_config: dict[str, Any] | None | Unset
        if isinstance(self.domain_config, Unset):
            domain_config = UNSET
        elif isinstance(self.domain_config, KnowledgeDomainConfig):
            domain_config = self.domain_config.to_dict()
        else:
            domain_config = self.domain_config

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "db_id": db_id,
            }
        )
        if domain_config is not UNSET:
            field_dict["domain_config"] = domain_config

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.knowledge_domain_config import KnowledgeDomainConfig

        d = dict(src_dict)
        db_id = d.pop("db_id")

        def _parse_domain_config(data: object) -> KnowledgeDomainConfig | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                domain_config_type_0 = KnowledgeDomainConfig.from_dict(data)

                return domain_config_type_0
            except:  # noqa: E722
                pass
            return cast(KnowledgeDomainConfig | None | Unset, data)

        domain_config = _parse_domain_config(d.pop("domain_config", UNSET))

        database_config_knowledge_domain_config = cls(
            db_id=db_id,
            domain_config=domain_config,
        )

        database_config_knowledge_domain_config.additional_properties = d
        return database_config_knowledge_domain_config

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
