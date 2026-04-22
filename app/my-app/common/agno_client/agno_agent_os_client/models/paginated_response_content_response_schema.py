from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.content_response_schema import ContentResponseSchema
    from ..models.pagination_info import PaginationInfo


T = TypeVar("T", bound="PaginatedResponseContentResponseSchema")


@_attrs_define
class PaginatedResponseContentResponseSchema:
    """
    Attributes:
        data (list[ContentResponseSchema]): List of items for the current page
        meta (PaginationInfo):
    """

    data: list[ContentResponseSchema]
    meta: PaginationInfo
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        meta = self.meta.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "data": data,
                "meta": meta,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.content_response_schema import ContentResponseSchema
        from ..models.pagination_info import PaginationInfo

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = ContentResponseSchema.from_dict(data_item_data)

            data.append(data_item)

        meta = PaginationInfo.from_dict(d.pop("meta"))

        paginated_response_content_response_schema = cls(
            data=data,
            meta=meta,
        )

        paginated_response_content_response_schema.additional_properties = d
        return paginated_response_content_response_schema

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
