from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_session_request_metadata_type_0 import \
        UpdateSessionRequestMetadataType0
    from ..models.update_session_request_session_state_type_0 import \
        UpdateSessionRequestSessionStateType0
    from ..models.update_session_request_summary_type_0 import \
        UpdateSessionRequestSummaryType0


T = TypeVar("T", bound="UpdateSessionRequest")


@_attrs_define
class UpdateSessionRequest:
    """
    Attributes:
        session_name (None | str | Unset): Updated session name
        session_state (None | Unset | UpdateSessionRequestSessionStateType0): Updated session state
        metadata (None | Unset | UpdateSessionRequestMetadataType0): Updated metadata
        summary (None | Unset | UpdateSessionRequestSummaryType0): Session summary
    """

    session_name: None | str | Unset = UNSET
    session_state: None | Unset | UpdateSessionRequestSessionStateType0 = UNSET
    metadata: None | Unset | UpdateSessionRequestMetadataType0 = UNSET
    summary: None | Unset | UpdateSessionRequestSummaryType0 = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.update_session_request_metadata_type_0 import \
            UpdateSessionRequestMetadataType0
        from ..models.update_session_request_session_state_type_0 import \
            UpdateSessionRequestSessionStateType0
        from ..models.update_session_request_summary_type_0 import \
            UpdateSessionRequestSummaryType0

        session_name: None | str | Unset
        if isinstance(self.session_name, Unset):
            session_name = UNSET
        else:
            session_name = self.session_name

        session_state: dict[str, Any] | None | Unset
        if isinstance(self.session_state, Unset):
            session_state = UNSET
        elif isinstance(self.session_state, UpdateSessionRequestSessionStateType0):
            session_state = self.session_state.to_dict()
        else:
            session_state = self.session_state

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, UpdateSessionRequestMetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        summary: dict[str, Any] | None | Unset
        if isinstance(self.summary, Unset):
            summary = UNSET
        elif isinstance(self.summary, UpdateSessionRequestSummaryType0):
            summary = self.summary.to_dict()
        else:
            summary = self.summary

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if session_name is not UNSET:
            field_dict["session_name"] = session_name
        if session_state is not UNSET:
            field_dict["session_state"] = session_state
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if summary is not UNSET:
            field_dict["summary"] = summary

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_session_request_metadata_type_0 import \
            UpdateSessionRequestMetadataType0
        from ..models.update_session_request_session_state_type_0 import \
            UpdateSessionRequestSessionStateType0
        from ..models.update_session_request_summary_type_0 import \
            UpdateSessionRequestSummaryType0

        d = dict(src_dict)

        def _parse_session_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        session_name = _parse_session_name(d.pop("session_name", UNSET))

        def _parse_session_state(data: object) -> None | Unset | UpdateSessionRequestSessionStateType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                session_state_type_0 = UpdateSessionRequestSessionStateType0.from_dict(data)

                return session_state_type_0
            except:  # noqa: E722
                pass
            return cast(None | Unset | UpdateSessionRequestSessionStateType0, data)

        session_state = _parse_session_state(d.pop("session_state", UNSET))

        def _parse_metadata(data: object) -> None | Unset | UpdateSessionRequestMetadataType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = UpdateSessionRequestMetadataType0.from_dict(data)

                return metadata_type_0
            except:  # noqa: E722
                pass
            return cast(None | Unset | UpdateSessionRequestMetadataType0, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        def _parse_summary(data: object) -> None | Unset | UpdateSessionRequestSummaryType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                summary_type_0 = UpdateSessionRequestSummaryType0.from_dict(data)

                return summary_type_0
            except:  # noqa: E722
                pass
            return cast(None | Unset | UpdateSessionRequestSummaryType0, data)

        summary = _parse_summary(d.pop("summary", UNSET))

        update_session_request = cls(
            session_name=session_name,
            session_state=session_state,
            metadata=metadata,
            summary=summary,
        )

        update_session_request.additional_properties = d
        return update_session_request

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
