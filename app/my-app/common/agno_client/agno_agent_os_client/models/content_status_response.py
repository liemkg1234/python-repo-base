from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.content_status import ContentStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="ContentStatusResponse")


@_attrs_define
class ContentStatusResponse:
    """Response model for content status endpoint.

    Attributes:
        status (ContentStatus): Enumeration of possible content processing statuses.
        status_message (str | Unset): Status message or error details Default: ''.
    """

    status: ContentStatus
    status_message: str | Unset = ""
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        status_message = self.status_message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
            }
        )
        if status_message is not UNSET:
            field_dict["status_message"] = status_message

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = ContentStatus(d.pop("status"))

        status_message = d.pop("status_message", UNSET)

        content_status_response = cls(
            status=status,
            status_message=status_message,
        )

        content_status_response.additional_properties = d
        return content_status_response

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
