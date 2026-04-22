from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.meta import Meta
    from ..models.vector_search_request_schema_filters_type_0 import \
        VectorSearchRequestSchemaFiltersType0


T = TypeVar("T", bound="VectorSearchRequestSchema")


@_attrs_define
class VectorSearchRequestSchema:
    """Schema for vector search request.

    Attributes:
        query (str): The search query text
        db_id (None | str | Unset): The content database ID to search in
        vector_db_ids (list[str] | None | Unset): List of vector database IDs to search in
        search_type (None | str | Unset): The type of search to perform (vector, keyword, hybrid)
        max_results (int | None | Unset): The maximum number of results to return
        filters (None | Unset | VectorSearchRequestSchemaFiltersType0): Filters to apply to the search results
        meta (Meta | None | Unset): Pagination metadata. Limit and page number to return a subset of results.
    """

    query: str
    db_id: None | str | Unset = UNSET
    vector_db_ids: list[str] | None | Unset = UNSET
    search_type: None | str | Unset = UNSET
    max_results: int | None | Unset = UNSET
    filters: None | Unset | VectorSearchRequestSchemaFiltersType0 = UNSET
    meta: Meta | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.meta import Meta
        from ..models.vector_search_request_schema_filters_type_0 import \
            VectorSearchRequestSchemaFiltersType0

        query = self.query

        db_id: None | str | Unset
        if isinstance(self.db_id, Unset):
            db_id = UNSET
        else:
            db_id = self.db_id

        vector_db_ids: list[str] | None | Unset
        if isinstance(self.vector_db_ids, Unset):
            vector_db_ids = UNSET
        elif isinstance(self.vector_db_ids, list):
            vector_db_ids = self.vector_db_ids

        else:
            vector_db_ids = self.vector_db_ids

        search_type: None | str | Unset
        if isinstance(self.search_type, Unset):
            search_type = UNSET
        else:
            search_type = self.search_type

        max_results: int | None | Unset
        if isinstance(self.max_results, Unset):
            max_results = UNSET
        else:
            max_results = self.max_results

        filters: dict[str, Any] | None | Unset
        if isinstance(self.filters, Unset):
            filters = UNSET
        elif isinstance(self.filters, VectorSearchRequestSchemaFiltersType0):
            filters = self.filters.to_dict()
        else:
            filters = self.filters

        meta: dict[str, Any] | None | Unset
        if isinstance(self.meta, Unset):
            meta = UNSET
        elif isinstance(self.meta, Meta):
            meta = self.meta.to_dict()
        else:
            meta = self.meta

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "query": query,
            }
        )
        if db_id is not UNSET:
            field_dict["db_id"] = db_id
        if vector_db_ids is not UNSET:
            field_dict["vector_db_ids"] = vector_db_ids
        if search_type is not UNSET:
            field_dict["search_type"] = search_type
        if max_results is not UNSET:
            field_dict["max_results"] = max_results
        if filters is not UNSET:
            field_dict["filters"] = filters
        if meta is not UNSET:
            field_dict["meta"] = meta

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.meta import Meta
        from ..models.vector_search_request_schema_filters_type_0 import \
            VectorSearchRequestSchemaFiltersType0

        d = dict(src_dict)
        query = d.pop("query")

        def _parse_db_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        db_id = _parse_db_id(d.pop("db_id", UNSET))

        def _parse_vector_db_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                vector_db_ids_type_0 = cast(list[str], data)

                return vector_db_ids_type_0
            except:  # noqa: E722
                pass
            return cast(list[str] | None | Unset, data)

        vector_db_ids = _parse_vector_db_ids(d.pop("vector_db_ids", UNSET))

        def _parse_search_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        search_type = _parse_search_type(d.pop("search_type", UNSET))

        def _parse_max_results(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_results = _parse_max_results(d.pop("max_results", UNSET))

        def _parse_filters(data: object) -> None | Unset | VectorSearchRequestSchemaFiltersType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                filters_type_0 = VectorSearchRequestSchemaFiltersType0.from_dict(data)

                return filters_type_0
            except:  # noqa: E722
                pass
            return cast(None | Unset | VectorSearchRequestSchemaFiltersType0, data)

        filters = _parse_filters(d.pop("filters", UNSET))

        def _parse_meta(data: object) -> Meta | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                meta_type_0 = Meta.from_dict(data)

                return meta_type_0
            except:  # noqa: E722
                pass
            return cast(Meta | None | Unset, data)

        meta = _parse_meta(d.pop("meta", UNSET))

        vector_search_request_schema = cls(
            query=query,
            db_id=db_id,
            vector_db_ids=vector_db_ids,
            search_type=search_type,
            max_results=max_results,
            filters=filters,
            meta=meta,
        )

        vector_search_request_schema.additional_properties = d
        return vector_search_request_schema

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
