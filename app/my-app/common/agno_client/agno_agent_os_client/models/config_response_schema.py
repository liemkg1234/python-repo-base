from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.config_response_schema_chunkers_type_0 import \
        ConfigResponseSchemaChunkersType0
    from ..models.config_response_schema_readers_for_type_type_0 import \
        ConfigResponseSchemaReadersForTypeType0
    from ..models.config_response_schema_readers_type_0 import \
        ConfigResponseSchemaReadersType0
    from ..models.vector_db_schema import VectorDbSchema


T = TypeVar("T", bound="ConfigResponseSchema")


@_attrs_define
class ConfigResponseSchema:
    """
    Attributes:
        readers (ConfigResponseSchemaReadersType0 | None | Unset): Available content readers
        readers_for_type (ConfigResponseSchemaReadersForTypeType0 | None | Unset): Mapping of content types to reader
            IDs
        chunkers (ConfigResponseSchemaChunkersType0 | None | Unset): Available chunking strategies
        filters (list[str] | None | Unset): Available filter tags
        vector_dbs (list[VectorDbSchema] | None | Unset): Configured vector databases
    """

    readers: ConfigResponseSchemaReadersType0 | None | Unset = UNSET
    readers_for_type: ConfigResponseSchemaReadersForTypeType0 | None | Unset = UNSET
    chunkers: ConfigResponseSchemaChunkersType0 | None | Unset = UNSET
    filters: list[str] | None | Unset = UNSET
    vector_dbs: list[VectorDbSchema] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.config_response_schema_chunkers_type_0 import \
            ConfigResponseSchemaChunkersType0
        from ..models.config_response_schema_readers_for_type_type_0 import \
            ConfigResponseSchemaReadersForTypeType0
        from ..models.config_response_schema_readers_type_0 import \
            ConfigResponseSchemaReadersType0

        readers: dict[str, Any] | None | Unset
        if isinstance(self.readers, Unset):
            readers = UNSET
        elif isinstance(self.readers, ConfigResponseSchemaReadersType0):
            readers = self.readers.to_dict()
        else:
            readers = self.readers

        readers_for_type: dict[str, Any] | None | Unset
        if isinstance(self.readers_for_type, Unset):
            readers_for_type = UNSET
        elif isinstance(self.readers_for_type, ConfigResponseSchemaReadersForTypeType0):
            readers_for_type = self.readers_for_type.to_dict()
        else:
            readers_for_type = self.readers_for_type

        chunkers: dict[str, Any] | None | Unset
        if isinstance(self.chunkers, Unset):
            chunkers = UNSET
        elif isinstance(self.chunkers, ConfigResponseSchemaChunkersType0):
            chunkers = self.chunkers.to_dict()
        else:
            chunkers = self.chunkers

        filters: list[str] | None | Unset
        if isinstance(self.filters, Unset):
            filters = UNSET
        elif isinstance(self.filters, list):
            filters = self.filters

        else:
            filters = self.filters

        vector_dbs: list[dict[str, Any]] | None | Unset
        if isinstance(self.vector_dbs, Unset):
            vector_dbs = UNSET
        elif isinstance(self.vector_dbs, list):
            vector_dbs = []
            for vector_dbs_type_0_item_data in self.vector_dbs:
                vector_dbs_type_0_item = vector_dbs_type_0_item_data.to_dict()
                vector_dbs.append(vector_dbs_type_0_item)

        else:
            vector_dbs = self.vector_dbs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if readers is not UNSET:
            field_dict["readers"] = readers
        if readers_for_type is not UNSET:
            field_dict["readersForType"] = readers_for_type
        if chunkers is not UNSET:
            field_dict["chunkers"] = chunkers
        if filters is not UNSET:
            field_dict["filters"] = filters
        if vector_dbs is not UNSET:
            field_dict["vector_dbs"] = vector_dbs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.config_response_schema_chunkers_type_0 import \
            ConfigResponseSchemaChunkersType0
        from ..models.config_response_schema_readers_for_type_type_0 import \
            ConfigResponseSchemaReadersForTypeType0
        from ..models.config_response_schema_readers_type_0 import \
            ConfigResponseSchemaReadersType0
        from ..models.vector_db_schema import VectorDbSchema

        d = dict(src_dict)

        def _parse_readers(data: object) -> ConfigResponseSchemaReadersType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                readers_type_0 = ConfigResponseSchemaReadersType0.from_dict(data)

                return readers_type_0
            except:  # noqa: E722
                pass
            return cast(ConfigResponseSchemaReadersType0 | None | Unset, data)

        readers = _parse_readers(d.pop("readers", UNSET))

        def _parse_readers_for_type(data: object) -> ConfigResponseSchemaReadersForTypeType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                readers_for_type_type_0 = ConfigResponseSchemaReadersForTypeType0.from_dict(data)

                return readers_for_type_type_0
            except:  # noqa: E722
                pass
            return cast(ConfigResponseSchemaReadersForTypeType0 | None | Unset, data)

        readers_for_type = _parse_readers_for_type(d.pop("readersForType", UNSET))

        def _parse_chunkers(data: object) -> ConfigResponseSchemaChunkersType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                chunkers_type_0 = ConfigResponseSchemaChunkersType0.from_dict(data)

                return chunkers_type_0
            except:  # noqa: E722
                pass
            return cast(ConfigResponseSchemaChunkersType0 | None | Unset, data)

        chunkers = _parse_chunkers(d.pop("chunkers", UNSET))

        def _parse_filters(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                filters_type_0 = cast(list[str], data)

                return filters_type_0
            except:  # noqa: E722
                pass
            return cast(list[str] | None | Unset, data)

        filters = _parse_filters(d.pop("filters", UNSET))

        def _parse_vector_dbs(data: object) -> list[VectorDbSchema] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                vector_dbs_type_0 = []
                _vector_dbs_type_0 = data
                for vector_dbs_type_0_item_data in _vector_dbs_type_0:
                    vector_dbs_type_0_item = VectorDbSchema.from_dict(vector_dbs_type_0_item_data)

                    vector_dbs_type_0.append(vector_dbs_type_0_item)

                return vector_dbs_type_0
            except:  # noqa: E722
                pass
            return cast(list[VectorDbSchema] | None | Unset, data)

        vector_dbs = _parse_vector_dbs(d.pop("vector_dbs", UNSET))

        config_response_schema = cls(
            readers=readers,
            readers_for_type=readers_for_type,
            chunkers=chunkers,
            filters=filters,
            vector_dbs=vector_dbs,
        )

        config_response_schema.additional_properties = d
        return config_response_schema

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
