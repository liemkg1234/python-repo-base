from __future__ import annotations

from collections.abc import Mapping
from io import BytesIO
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..types import UNSET, File, FileTypes, Unset

T = TypeVar("T", bound="BodyUploadContent")


@_attrs_define
class BodyUploadContent:
    """
    Attributes:
        name (None | str | Unset): Content name (auto-generated from file/URL if not provided)
        description (None | str | Unset): Content description for context
        url (None | str | Unset): URL to fetch content from (JSON array or single URL string)
        metadata (None | str | Unset): JSON metadata object for additional content properties
        file (File | None | Unset): File to upload for processing
        text_content (None | str | Unset): Raw text content to process
        reader_id (None | str | Unset): ID of the reader to use for content processing
        chunker (None | str | Unset): Chunking strategy to apply during processing
    """

    name: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    url: None | str | Unset = UNSET
    metadata: None | str | Unset = UNSET
    file: File | None | Unset = UNSET
    text_content: None | str | Unset = UNSET
    reader_id: None | str | Unset = UNSET
    chunker: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        metadata: None | str | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        else:
            metadata = self.metadata

        file: FileTypes | None | Unset
        if isinstance(self.file, Unset):
            file = UNSET
        elif isinstance(self.file, File):
            file = self.file.to_tuple()

        else:
            file = self.file

        text_content: None | str | Unset
        if isinstance(self.text_content, Unset):
            text_content = UNSET
        else:
            text_content = self.text_content

        reader_id: None | str | Unset
        if isinstance(self.reader_id, Unset):
            reader_id = UNSET
        else:
            reader_id = self.reader_id

        chunker: None | str | Unset
        if isinstance(self.chunker, Unset):
            chunker = UNSET
        else:
            chunker = self.chunker

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if url is not UNSET:
            field_dict["url"] = url
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if file is not UNSET:
            field_dict["file"] = file
        if text_content is not UNSET:
            field_dict["text_content"] = text_content
        if reader_id is not UNSET:
            field_dict["reader_id"] = reader_id
        if chunker is not UNSET:
            field_dict["chunker"] = chunker

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.name, Unset):
            if isinstance(self.name, str):
                files.append(("name", (None, str(self.name).encode(), "text/plain")))
            else:
                files.append(("name", (None, str(self.name).encode(), "text/plain")))

        if not isinstance(self.description, Unset):
            if isinstance(self.description, str):
                files.append(("description", (None, str(self.description).encode(), "text/plain")))
            else:
                files.append(("description", (None, str(self.description).encode(), "text/plain")))

        if not isinstance(self.url, Unset):
            if isinstance(self.url, str):
                files.append(("url", (None, str(self.url).encode(), "text/plain")))
            else:
                files.append(("url", (None, str(self.url).encode(), "text/plain")))

        if not isinstance(self.metadata, Unset):
            if isinstance(self.metadata, str):
                files.append(("metadata", (None, str(self.metadata).encode(), "text/plain")))
            else:
                files.append(("metadata", (None, str(self.metadata).encode(), "text/plain")))

        if not isinstance(self.file, Unset):
            if isinstance(self.file, File):
                files.append(("file", self.file.to_tuple()))
            else:
                files.append(("file", (None, str(self.file).encode(), "text/plain")))

        if not isinstance(self.text_content, Unset):
            if isinstance(self.text_content, str):
                files.append(("text_content", (None, str(self.text_content).encode(), "text/plain")))
            else:
                files.append(("text_content", (None, str(self.text_content).encode(), "text/plain")))

        if not isinstance(self.reader_id, Unset):
            if isinstance(self.reader_id, str):
                files.append(("reader_id", (None, str(self.reader_id).encode(), "text/plain")))
            else:
                files.append(("reader_id", (None, str(self.reader_id).encode(), "text/plain")))

        if not isinstance(self.chunker, Unset):
            if isinstance(self.chunker, str):
                files.append(("chunker", (None, str(self.chunker).encode(), "text/plain")))
            else:
                files.append(("chunker", (None, str(self.chunker).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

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

        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))

        def _parse_metadata(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        def _parse_file(data: object) -> File | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, bytes):
                    raise TypeError()
                file_type_0 = File(payload=BytesIO(data))

                return file_type_0
            except:  # noqa: E722
                pass
            return cast(File | None | Unset, data)

        file = _parse_file(d.pop("file", UNSET))

        def _parse_text_content(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        text_content = _parse_text_content(d.pop("text_content", UNSET))

        def _parse_reader_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reader_id = _parse_reader_id(d.pop("reader_id", UNSET))

        def _parse_chunker(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        chunker = _parse_chunker(d.pop("chunker", UNSET))

        body_upload_content = cls(
            name=name,
            description=description,
            url=url,
            metadata=metadata,
            file=file,
            text_content=text_content,
            reader_id=reader_id,
            chunker=chunker,
        )

        body_upload_content.additional_properties = d
        return body_upload_content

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
