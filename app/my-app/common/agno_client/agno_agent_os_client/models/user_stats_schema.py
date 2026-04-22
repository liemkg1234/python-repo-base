from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="UserStatsSchema")


@_attrs_define
class UserStatsSchema:
    """Schema for user memory statistics

    Attributes:
        user_id (str): User ID
        total_memories (int): Total number of memories for this user
        last_memory_updated_at (datetime.datetime | None | Unset): Timestamp of the most recent memory update
    """

    user_id: str
    total_memories: int
    last_memory_updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        user_id = self.user_id

        total_memories = self.total_memories

        last_memory_updated_at: None | str | Unset
        if isinstance(self.last_memory_updated_at, Unset):
            last_memory_updated_at = UNSET
        elif isinstance(self.last_memory_updated_at, datetime.datetime):
            last_memory_updated_at = self.last_memory_updated_at.isoformat()
        else:
            last_memory_updated_at = self.last_memory_updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "user_id": user_id,
                "total_memories": total_memories,
            }
        )
        if last_memory_updated_at is not UNSET:
            field_dict["last_memory_updated_at"] = last_memory_updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        user_id = d.pop("user_id")

        total_memories = d.pop("total_memories")

        def _parse_last_memory_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_memory_updated_at_type_0 = isoparse(data)

                return last_memory_updated_at_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_memory_updated_at = _parse_last_memory_updated_at(d.pop("last_memory_updated_at", UNSET))

        user_stats_schema = cls(
            user_id=user_id,
            total_memories=total_memories,
            last_memory_updated_at=last_memory_updated_at,
        )

        user_stats_schema.additional_properties = d
        return user_stats_schema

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
