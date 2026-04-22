from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.workflow_session_detail_schema_metadata_type_0 import \
        WorkflowSessionDetailSchemaMetadataType0
    from ..models.workflow_session_detail_schema_session_data_type_0 import \
        WorkflowSessionDetailSchemaSessionDataType0
    from ..models.workflow_session_detail_schema_session_state_type_0 import \
        WorkflowSessionDetailSchemaSessionStateType0
    from ..models.workflow_session_detail_schema_workflow_data_type_0 import \
        WorkflowSessionDetailSchemaWorkflowDataType0


T = TypeVar("T", bound="WorkflowSessionDetailSchema")


@_attrs_define
class WorkflowSessionDetailSchema:
    """
    Attributes:
        session_id (str): Unique session identifier
        session_name (str): Human-readable session name
        user_id (None | str | Unset): User ID associated with the session
        workflow_id (None | str | Unset): Workflow ID used in this session
        workflow_name (None | str | Unset): Name of the workflow
        session_data (None | Unset | WorkflowSessionDetailSchemaSessionDataType0): Complete session data
        session_state (None | Unset | WorkflowSessionDetailSchemaSessionStateType0): Current workflow state
        workflow_data (None | Unset | WorkflowSessionDetailSchemaWorkflowDataType0): Workflow-specific data
        metadata (None | Unset | WorkflowSessionDetailSchemaMetadataType0): Additional metadata
        created_at (int | None | Unset): Unix timestamp of session creation
        updated_at (int | None | Unset): Unix timestamp of last update
    """

    session_id: str
    session_name: str
    user_id: None | str | Unset = UNSET
    workflow_id: None | str | Unset = UNSET
    workflow_name: None | str | Unset = UNSET
    session_data: None | Unset | WorkflowSessionDetailSchemaSessionDataType0 = UNSET
    session_state: None | Unset | WorkflowSessionDetailSchemaSessionStateType0 = UNSET
    workflow_data: None | Unset | WorkflowSessionDetailSchemaWorkflowDataType0 = UNSET
    metadata: None | Unset | WorkflowSessionDetailSchemaMetadataType0 = UNSET
    created_at: int | None | Unset = UNSET
    updated_at: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.workflow_session_detail_schema_metadata_type_0 import \
            WorkflowSessionDetailSchemaMetadataType0
        from ..models.workflow_session_detail_schema_session_data_type_0 import \
            WorkflowSessionDetailSchemaSessionDataType0
        from ..models.workflow_session_detail_schema_session_state_type_0 import \
            WorkflowSessionDetailSchemaSessionStateType0
        from ..models.workflow_session_detail_schema_workflow_data_type_0 import \
            WorkflowSessionDetailSchemaWorkflowDataType0

        session_id = self.session_id

        session_name = self.session_name

        user_id: None | str | Unset
        if isinstance(self.user_id, Unset):
            user_id = UNSET
        else:
            user_id = self.user_id

        workflow_id: None | str | Unset
        if isinstance(self.workflow_id, Unset):
            workflow_id = UNSET
        else:
            workflow_id = self.workflow_id

        workflow_name: None | str | Unset
        if isinstance(self.workflow_name, Unset):
            workflow_name = UNSET
        else:
            workflow_name = self.workflow_name

        session_data: dict[str, Any] | None | Unset
        if isinstance(self.session_data, Unset):
            session_data = UNSET
        elif isinstance(self.session_data, WorkflowSessionDetailSchemaSessionDataType0):
            session_data = self.session_data.to_dict()
        else:
            session_data = self.session_data

        session_state: dict[str, Any] | None | Unset
        if isinstance(self.session_state, Unset):
            session_state = UNSET
        elif isinstance(self.session_state, WorkflowSessionDetailSchemaSessionStateType0):
            session_state = self.session_state.to_dict()
        else:
            session_state = self.session_state

        workflow_data: dict[str, Any] | None | Unset
        if isinstance(self.workflow_data, Unset):
            workflow_data = UNSET
        elif isinstance(self.workflow_data, WorkflowSessionDetailSchemaWorkflowDataType0):
            workflow_data = self.workflow_data.to_dict()
        else:
            workflow_data = self.workflow_data

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, WorkflowSessionDetailSchemaMetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        created_at: int | None | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        else:
            created_at = self.created_at

        updated_at: int | None | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = self.updated_at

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
        if workflow_id is not UNSET:
            field_dict["workflow_id"] = workflow_id
        if workflow_name is not UNSET:
            field_dict["workflow_name"] = workflow_name
        if session_data is not UNSET:
            field_dict["session_data"] = session_data
        if session_state is not UNSET:
            field_dict["session_state"] = session_state
        if workflow_data is not UNSET:
            field_dict["workflow_data"] = workflow_data
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.workflow_session_detail_schema_metadata_type_0 import \
            WorkflowSessionDetailSchemaMetadataType0
        from ..models.workflow_session_detail_schema_session_data_type_0 import \
            WorkflowSessionDetailSchemaSessionDataType0
        from ..models.workflow_session_detail_schema_session_state_type_0 import \
            WorkflowSessionDetailSchemaSessionStateType0
        from ..models.workflow_session_detail_schema_workflow_data_type_0 import \
            WorkflowSessionDetailSchemaWorkflowDataType0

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

        def _parse_workflow_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        workflow_id = _parse_workflow_id(d.pop("workflow_id", UNSET))

        def _parse_workflow_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        workflow_name = _parse_workflow_name(d.pop("workflow_name", UNSET))

        def _parse_session_data(data: object) -> None | Unset | WorkflowSessionDetailSchemaSessionDataType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                session_data_type_0 = WorkflowSessionDetailSchemaSessionDataType0.from_dict(data)

                return session_data_type_0
            except:  # noqa: E722
                pass
            return cast(None | Unset | WorkflowSessionDetailSchemaSessionDataType0, data)

        session_data = _parse_session_data(d.pop("session_data", UNSET))

        def _parse_session_state(data: object) -> None | Unset | WorkflowSessionDetailSchemaSessionStateType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                session_state_type_0 = WorkflowSessionDetailSchemaSessionStateType0.from_dict(data)

                return session_state_type_0
            except:  # noqa: E722
                pass
            return cast(None | Unset | WorkflowSessionDetailSchemaSessionStateType0, data)

        session_state = _parse_session_state(d.pop("session_state", UNSET))

        def _parse_workflow_data(data: object) -> None | Unset | WorkflowSessionDetailSchemaWorkflowDataType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                workflow_data_type_0 = WorkflowSessionDetailSchemaWorkflowDataType0.from_dict(data)

                return workflow_data_type_0
            except:  # noqa: E722
                pass
            return cast(None | Unset | WorkflowSessionDetailSchemaWorkflowDataType0, data)

        workflow_data = _parse_workflow_data(d.pop("workflow_data", UNSET))

        def _parse_metadata(data: object) -> None | Unset | WorkflowSessionDetailSchemaMetadataType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = WorkflowSessionDetailSchemaMetadataType0.from_dict(data)

                return metadata_type_0
            except:  # noqa: E722
                pass
            return cast(None | Unset | WorkflowSessionDetailSchemaMetadataType0, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        def _parse_created_at(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        def _parse_updated_at(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updated_at", UNSET))

        workflow_session_detail_schema = cls(
            session_id=session_id,
            session_name=session_name,
            user_id=user_id,
            workflow_id=workflow_id,
            workflow_name=workflow_name,
            session_data=session_data,
            session_state=session_state,
            workflow_data=workflow_data,
            metadata=metadata,
            created_at=created_at,
            updated_at=updated_at,
        )

        workflow_session_detail_schema.additional_properties = d
        return workflow_session_detail_schema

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
