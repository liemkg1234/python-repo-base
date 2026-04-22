from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.team_session_detail_schema_chat_history_type_0_item import \
        TeamSessionDetailSchemaChatHistoryType0Item
    from ..models.team_session_detail_schema_metadata_type_0 import \
        TeamSessionDetailSchemaMetadataType0
    from ..models.team_session_detail_schema_metrics_type_0 import \
        TeamSessionDetailSchemaMetricsType0
    from ..models.team_session_detail_schema_session_state_type_0 import \
        TeamSessionDetailSchemaSessionStateType0
    from ..models.team_session_detail_schema_session_summary_type_0 import \
        TeamSessionDetailSchemaSessionSummaryType0
    from ..models.team_session_detail_schema_team_data_type_0 import \
        TeamSessionDetailSchemaTeamDataType0


T = TypeVar("T", bound="TeamSessionDetailSchema")


@_attrs_define
class TeamSessionDetailSchema:
    """
    Attributes:
        session_id (str): Unique session identifier
        session_name (str): Human-readable session name
        user_id (None | str | Unset): User ID associated with the session
        team_id (None | str | Unset): Team ID used in this session
        session_summary (None | TeamSessionDetailSchemaSessionSummaryType0 | Unset): Summary of team interactions
        session_state (None | TeamSessionDetailSchemaSessionStateType0 | Unset): Current state of the session
        metrics (None | TeamSessionDetailSchemaMetricsType0 | Unset): Session metrics
        team_data (None | TeamSessionDetailSchemaTeamDataType0 | Unset): Team-specific data
        metadata (None | TeamSessionDetailSchemaMetadataType0 | Unset): Additional metadata
        chat_history (list[TeamSessionDetailSchemaChatHistoryType0Item] | None | Unset): Complete chat history
        created_at (datetime.datetime | None | Unset): Session creation timestamp
        updated_at (datetime.datetime | None | Unset): Last update timestamp
        total_tokens (int | None | Unset): Total tokens used in this session
    """

    session_id: str
    session_name: str
    user_id: None | str | Unset = UNSET
    team_id: None | str | Unset = UNSET
    session_summary: None | TeamSessionDetailSchemaSessionSummaryType0 | Unset = UNSET
    session_state: None | TeamSessionDetailSchemaSessionStateType0 | Unset = UNSET
    metrics: None | TeamSessionDetailSchemaMetricsType0 | Unset = UNSET
    team_data: None | TeamSessionDetailSchemaTeamDataType0 | Unset = UNSET
    metadata: None | TeamSessionDetailSchemaMetadataType0 | Unset = UNSET
    chat_history: list[TeamSessionDetailSchemaChatHistoryType0Item] | None | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    total_tokens: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.team_session_detail_schema_metadata_type_0 import \
            TeamSessionDetailSchemaMetadataType0
        from ..models.team_session_detail_schema_metrics_type_0 import \
            TeamSessionDetailSchemaMetricsType0
        from ..models.team_session_detail_schema_session_state_type_0 import \
            TeamSessionDetailSchemaSessionStateType0
        from ..models.team_session_detail_schema_session_summary_type_0 import \
            TeamSessionDetailSchemaSessionSummaryType0
        from ..models.team_session_detail_schema_team_data_type_0 import \
            TeamSessionDetailSchemaTeamDataType0

        session_id = self.session_id

        session_name = self.session_name

        user_id: None | str | Unset
        if isinstance(self.user_id, Unset):
            user_id = UNSET
        else:
            user_id = self.user_id

        team_id: None | str | Unset
        if isinstance(self.team_id, Unset):
            team_id = UNSET
        else:
            team_id = self.team_id

        session_summary: dict[str, Any] | None | Unset
        if isinstance(self.session_summary, Unset):
            session_summary = UNSET
        elif isinstance(self.session_summary, TeamSessionDetailSchemaSessionSummaryType0):
            session_summary = self.session_summary.to_dict()
        else:
            session_summary = self.session_summary

        session_state: dict[str, Any] | None | Unset
        if isinstance(self.session_state, Unset):
            session_state = UNSET
        elif isinstance(self.session_state, TeamSessionDetailSchemaSessionStateType0):
            session_state = self.session_state.to_dict()
        else:
            session_state = self.session_state

        metrics: dict[str, Any] | None | Unset
        if isinstance(self.metrics, Unset):
            metrics = UNSET
        elif isinstance(self.metrics, TeamSessionDetailSchemaMetricsType0):
            metrics = self.metrics.to_dict()
        else:
            metrics = self.metrics

        team_data: dict[str, Any] | None | Unset
        if isinstance(self.team_data, Unset):
            team_data = UNSET
        elif isinstance(self.team_data, TeamSessionDetailSchemaTeamDataType0):
            team_data = self.team_data.to_dict()
        else:
            team_data = self.team_data

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, TeamSessionDetailSchemaMetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        chat_history: list[dict[str, Any]] | None | Unset
        if isinstance(self.chat_history, Unset):
            chat_history = UNSET
        elif isinstance(self.chat_history, list):
            chat_history = []
            for chat_history_type_0_item_data in self.chat_history:
                chat_history_type_0_item = chat_history_type_0_item_data.to_dict()
                chat_history.append(chat_history_type_0_item)

        else:
            chat_history = self.chat_history

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        total_tokens: int | None | Unset
        if isinstance(self.total_tokens, Unset):
            total_tokens = UNSET
        else:
            total_tokens = self.total_tokens

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "session_id": session_id,
                "session_name": session_name,
            }
        )
        if user_id is not UNSET:
            field_dict["user_id"] = user_id
        if team_id is not UNSET:
            field_dict["team_id"] = team_id
        if session_summary is not UNSET:
            field_dict["session_summary"] = session_summary
        if session_state is not UNSET:
            field_dict["session_state"] = session_state
        if metrics is not UNSET:
            field_dict["metrics"] = metrics
        if team_data is not UNSET:
            field_dict["team_data"] = team_data
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if chat_history is not UNSET:
            field_dict["chat_history"] = chat_history
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if total_tokens is not UNSET:
            field_dict["total_tokens"] = total_tokens

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.team_session_detail_schema_chat_history_type_0_item import \
            TeamSessionDetailSchemaChatHistoryType0Item
        from ..models.team_session_detail_schema_metadata_type_0 import \
            TeamSessionDetailSchemaMetadataType0
        from ..models.team_session_detail_schema_metrics_type_0 import \
            TeamSessionDetailSchemaMetricsType0
        from ..models.team_session_detail_schema_session_state_type_0 import \
            TeamSessionDetailSchemaSessionStateType0
        from ..models.team_session_detail_schema_session_summary_type_0 import \
            TeamSessionDetailSchemaSessionSummaryType0
        from ..models.team_session_detail_schema_team_data_type_0 import \
            TeamSessionDetailSchemaTeamDataType0

        d = dict(src_dict)
        session_id = d.pop("session_id")

        session_name = d.pop("session_name")

        def _parse_user_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        user_id = _parse_user_id(d.pop("user_id", UNSET))

        def _parse_team_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_id = _parse_team_id(d.pop("team_id", UNSET))

        def _parse_session_summary(data: object) -> None | TeamSessionDetailSchemaSessionSummaryType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                session_summary_type_0 = TeamSessionDetailSchemaSessionSummaryType0.from_dict(data)

                return session_summary_type_0
            except:  # noqa: E722
                pass
            return cast(None | TeamSessionDetailSchemaSessionSummaryType0 | Unset, data)

        session_summary = _parse_session_summary(d.pop("session_summary", UNSET))

        def _parse_session_state(data: object) -> None | TeamSessionDetailSchemaSessionStateType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                session_state_type_0 = TeamSessionDetailSchemaSessionStateType0.from_dict(data)

                return session_state_type_0
            except:  # noqa: E722
                pass
            return cast(None | TeamSessionDetailSchemaSessionStateType0 | Unset, data)

        session_state = _parse_session_state(d.pop("session_state", UNSET))

        def _parse_metrics(data: object) -> None | TeamSessionDetailSchemaMetricsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metrics_type_0 = TeamSessionDetailSchemaMetricsType0.from_dict(data)

                return metrics_type_0
            except:  # noqa: E722
                pass
            return cast(None | TeamSessionDetailSchemaMetricsType0 | Unset, data)

        metrics = _parse_metrics(d.pop("metrics", UNSET))

        def _parse_team_data(data: object) -> None | TeamSessionDetailSchemaTeamDataType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                team_data_type_0 = TeamSessionDetailSchemaTeamDataType0.from_dict(data)

                return team_data_type_0
            except:  # noqa: E722
                pass
            return cast(None | TeamSessionDetailSchemaTeamDataType0 | Unset, data)

        team_data = _parse_team_data(d.pop("team_data", UNSET))

        def _parse_metadata(data: object) -> None | TeamSessionDetailSchemaMetadataType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = TeamSessionDetailSchemaMetadataType0.from_dict(data)

                return metadata_type_0
            except:  # noqa: E722
                pass
            return cast(None | TeamSessionDetailSchemaMetadataType0 | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        def _parse_chat_history(data: object) -> list[TeamSessionDetailSchemaChatHistoryType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                chat_history_type_0 = []
                _chat_history_type_0 = data
                for chat_history_type_0_item_data in _chat_history_type_0:
                    chat_history_type_0_item = TeamSessionDetailSchemaChatHistoryType0Item.from_dict(
                        chat_history_type_0_item_data
                    )

                    chat_history_type_0.append(chat_history_type_0_item)

                return chat_history_type_0
            except:  # noqa: E722
                pass
            return cast(list[TeamSessionDetailSchemaChatHistoryType0Item] | None | Unset, data)

        chat_history = _parse_chat_history(d.pop("chat_history", UNSET))

        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = isoparse(data)

                return created_at_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = isoparse(data)

                return updated_at_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updated_at", UNSET))

        def _parse_total_tokens(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        total_tokens = _parse_total_tokens(d.pop("total_tokens", UNSET))

        team_session_detail_schema = cls(
            session_id=session_id,
            session_name=session_name,
            user_id=user_id,
            team_id=team_id,
            session_summary=session_summary,
            session_state=session_state,
            metrics=metrics,
            team_data=team_data,
            metadata=metadata,
            chat_history=chat_history,
            created_at=created_at,
            updated_at=updated_at,
            total_tokens=total_tokens,
        )

        team_session_detail_schema.additional_properties = d
        return team_session_detail_schema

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
