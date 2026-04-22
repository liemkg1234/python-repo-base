from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReaderSchema")


@_attrs_define
class ReaderSchema:
    """
    Attributes:
        id (str): Unique identifier for the reader
        name (None | str | Unset): Name of the reader
        description (None | str | Unset): Description of the reader's capabilities
        chunkers (list[str] | None | Unset): List of supported chunking strategies
    """

    id: str
    name: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    chunkers: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        chunkers: list[str] | None | Unset
        if isinstance(self.chunkers, Unset):
            chunkers = UNSET
        elif isinstance(self.chunkers, list):
            chunkers = self.chunkers

        else:
            chunkers = self.chunkers

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if chunkers is not UNSET:
            field_dict["chunkers"] = chunkers

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_chunkers(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                chunkers_type_0 = cast(list[str], data)

                return chunkers_type_0
            except:  # noqa: E722
                pass
            return cast(list[str] | None | Unset, data)

        chunkers = _parse_chunkers(d.pop("chunkers", UNSET))

        reader_schema = cls(
            id=id,
            name=name,
            description=description,
            chunkers=chunkers,
        )

        reader_schema.additional_properties = d
        return reader_schema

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
