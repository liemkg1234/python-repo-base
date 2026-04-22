from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.vector_search_result_meta_data_type_0 import \
        VectorSearchResultMetaDataType0
    from ..models.vector_search_result_usage_type_0 import \
        VectorSearchResultUsageType0


T = TypeVar("T", bound="VectorSearchResult")


@_attrs_define
class VectorSearchResult:
    """Schema for search result documents.

    Attributes:
        id (str): Unique identifier for the search result document
        content (str): Content text of the document
        name (None | str | Unset): Name of the document
        meta_data (None | Unset | VectorSearchResultMetaDataType0): Metadata associated with the document
        usage (None | Unset | VectorSearchResultUsageType0): Usage statistics (e.g., token counts)
        reranking_score (float | None | Unset): Reranking score for relevance
        content_id (None | str | Unset): ID of the source content
        content_origin (None | str | Unset): Origin URL or source of the content
        size (int | None | Unset): Size of the content in bytes
    """

    id: str
    content: str
    name: None | str | Unset = UNSET
    meta_data: None | Unset | VectorSearchResultMetaDataType0 = UNSET
    usage: None | Unset | VectorSearchResultUsageType0 = UNSET
    reranking_score: float | None | Unset = UNSET
    content_id: None | str | Unset = UNSET
    content_origin: None | str | Unset = UNSET
    size: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.vector_search_result_meta_data_type_0 import \
            VectorSearchResultMetaDataType0
        from ..models.vector_search_result_usage_type_0 import \
            VectorSearchResultUsageType0

        id = self.id

        content = self.content

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        meta_data: dict[str, Any] | None | Unset
        if isinstance(self.meta_data, Unset):
            meta_data = UNSET
        elif isinstance(self.meta_data, VectorSearchResultMetaDataType0):
            meta_data = self.meta_data.to_dict()
        else:
            meta_data = self.meta_data

        usage: dict[str, Any] | None | Unset
        if isinstance(self.usage, Unset):
            usage = UNSET
        elif isinstance(self.usage, VectorSearchResultUsageType0):
            usage = self.usage.to_dict()
        else:
            usage = self.usage

        reranking_score: float | None | Unset
        if isinstance(self.reranking_score, Unset):
            reranking_score = UNSET
        else:
            reranking_score = self.reranking_score

        content_id: None | str | Unset
        if isinstance(self.content_id, Unset):
            content_id = UNSET
        else:
            content_id = self.content_id

        content_origin: None | str | Unset
        if isinstance(self.content_origin, Unset):
            content_origin = UNSET
        else:
            content_origin = self.content_origin

        size: int | None | Unset
        if isinstance(self.size, Unset):
            size = UNSET
        else:
            size = self.size

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "content": content,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if meta_data is not UNSET:
            field_dict["meta_data"] = meta_data
        if usage is not UNSET:
            field_dict["usage"] = usage
        if reranking_score is not UNSET:
            field_dict["reranking_score"] = reranking_score
        if content_id is not UNSET:
            field_dict["content_id"] = content_id
        if content_origin is not UNSET:
            field_dict["content_origin"] = content_origin
        if size is not UNSET:
            field_dict["size"] = size

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.vector_search_result_meta_data_type_0 import \
            VectorSearchResultMetaDataType0
        from ..models.vector_search_result_usage_type_0 import \
            VectorSearchResultUsageType0

        d = dict(src_dict)
        id = d.pop("id")

        content = d.pop("content")

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_meta_data(data: object) -> None | Unset | VectorSearchResultMetaDataType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                meta_data_type_0 = VectorSearchResultMetaDataType0.from_dict(data)

                return meta_data_type_0
            except:  # noqa: E722
                pass
            return cast(None | Unset | VectorSearchResultMetaDataType0, data)

        meta_data = _parse_meta_data(d.pop("meta_data", UNSET))

        def _parse_usage(data: object) -> None | Unset | VectorSearchResultUsageType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                usage_type_0 = VectorSearchResultUsageType0.from_dict(data)

                return usage_type_0
            except:  # noqa: E722
                pass
            return cast(None | Unset | VectorSearchResultUsageType0, data)

        usage = _parse_usage(d.pop("usage", UNSET))

        def _parse_reranking_score(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        reranking_score = _parse_reranking_score(d.pop("reranking_score", UNSET))

        def _parse_content_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        content_id = _parse_content_id(d.pop("content_id", UNSET))

        def _parse_content_origin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        content_origin = _parse_content_origin(d.pop("content_origin", UNSET))

        def _parse_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        size = _parse_size(d.pop("size", UNSET))

        vector_search_result = cls(
            id=id,
            content=content,
            name=name,
            meta_data=meta_data,
            usage=usage,
            reranking_score=reranking_score,
            content_id=content_id,
            content_origin=content_origin,
            size=size,
        )

        vector_search_result.additional_properties = d
        return vector_search_result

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
