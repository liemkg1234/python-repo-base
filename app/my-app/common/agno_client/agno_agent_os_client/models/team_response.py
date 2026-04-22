from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_response import AgentResponse
    from ..models.model_response import ModelResponse
    from ..models.team_response_default_tools_type_0 import \
        TeamResponseDefaultToolsType0
    from ..models.team_response_knowledge_type_0 import \
        TeamResponseKnowledgeType0
    from ..models.team_response_memory_type_0 import TeamResponseMemoryType0
    from ..models.team_response_metadata_type_0 import \
        TeamResponseMetadataType0
    from ..models.team_response_reasoning_type_0 import \
        TeamResponseReasoningType0
    from ..models.team_response_response_settings_type_0 import \
        TeamResponseResponseSettingsType0
    from ..models.team_response_sessions_type_0 import \
        TeamResponseSessionsType0
    from ..models.team_response_streaming_type_0 import \
        TeamResponseStreamingType0
    from ..models.team_response_system_message_type_0 import \
        TeamResponseSystemMessageType0
    from ..models.team_response_tools_type_0 import TeamResponseToolsType0


T = TypeVar("T", bound="TeamResponse")


@_attrs_define
class TeamResponse:
    """
    Attributes:
        id (None | str | Unset): Unique identifier for the team
        name (None | str | Unset): Name of the team
        db_id (None | str | Unset): Database identifier
        description (None | str | Unset): Description of the team
        model (ModelResponse | None | Unset): Model configuration
        tools (None | TeamResponseToolsType0 | Unset): Tool configurations
        sessions (None | TeamResponseSessionsType0 | Unset): Session configurations
        knowledge (None | TeamResponseKnowledgeType0 | Unset): Knowledge base configurations
        memory (None | TeamResponseMemoryType0 | Unset): Memory configurations
        reasoning (None | TeamResponseReasoningType0 | Unset): Reasoning configurations
        default_tools (None | TeamResponseDefaultToolsType0 | Unset): Default tool settings
        system_message (None | TeamResponseSystemMessageType0 | Unset): System message configurations
        response_settings (None | TeamResponseResponseSettingsType0 | Unset): Response settings
        streaming (None | TeamResponseStreamingType0 | Unset): Streaming configurations
        members (list[AgentResponse | TeamResponse] | None | Unset): List of team members (agents or teams)
        metadata (None | TeamResponseMetadataType0 | Unset): Additional metadata
    """

    id: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    db_id: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    model: ModelResponse | None | Unset = UNSET
    tools: None | TeamResponseToolsType0 | Unset = UNSET
    sessions: None | TeamResponseSessionsType0 | Unset = UNSET
    knowledge: None | TeamResponseKnowledgeType0 | Unset = UNSET
    memory: None | TeamResponseMemoryType0 | Unset = UNSET
    reasoning: None | TeamResponseReasoningType0 | Unset = UNSET
    default_tools: None | TeamResponseDefaultToolsType0 | Unset = UNSET
    system_message: None | TeamResponseSystemMessageType0 | Unset = UNSET
    response_settings: None | TeamResponseResponseSettingsType0 | Unset = UNSET
    streaming: None | TeamResponseStreamingType0 | Unset = UNSET
    members: list[AgentResponse | TeamResponse] | None | Unset = UNSET
    metadata: None | TeamResponseMetadataType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_response import AgentResponse
        from ..models.model_response import ModelResponse
        from ..models.team_response_default_tools_type_0 import \
            TeamResponseDefaultToolsType0
        from ..models.team_response_knowledge_type_0 import \
            TeamResponseKnowledgeType0
        from ..models.team_response_memory_type_0 import \
            TeamResponseMemoryType0
        from ..models.team_response_metadata_type_0 import \
            TeamResponseMetadataType0
        from ..models.team_response_reasoning_type_0 import \
            TeamResponseReasoningType0
        from ..models.team_response_response_settings_type_0 import \
            TeamResponseResponseSettingsType0
        from ..models.team_response_sessions_type_0 import \
            TeamResponseSessionsType0
        from ..models.team_response_streaming_type_0 import \
            TeamResponseStreamingType0
        from ..models.team_response_system_message_type_0 import \
            TeamResponseSystemMessageType0
        from ..models.team_response_tools_type_0 import TeamResponseToolsType0

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        db_id: None | str | Unset
        if isinstance(self.db_id, Unset):
            db_id = UNSET
        else:
            db_id = self.db_id

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        model: dict[str, Any] | None | Unset
        if isinstance(self.model, Unset):
            model = UNSET
        elif isinstance(self.model, ModelResponse):
            model = self.model.to_dict()
        else:
            model = self.model

        tools: dict[str, Any] | None | Unset
        if isinstance(self.tools, Unset):
            tools = UNSET
        elif isinstance(self.tools, TeamResponseToolsType0):
            tools = self.tools.to_dict()
        else:
            tools = self.tools

        sessions: dict[str, Any] | None | Unset
        if isinstance(self.sessions, Unset):
            sessions = UNSET
        elif isinstance(self.sessions, TeamResponseSessionsType0):
            sessions = self.sessions.to_dict()
        else:
            sessions = self.sessions

        knowledge: dict[str, Any] | None | Unset
        if isinstance(self.knowledge, Unset):
            knowledge = UNSET
        elif isinstance(self.knowledge, TeamResponseKnowledgeType0):
            knowledge = self.knowledge.to_dict()
        else:
            knowledge = self.knowledge

        memory: dict[str, Any] | None | Unset
        if isinstance(self.memory, Unset):
            memory = UNSET
        elif isinstance(self.memory, TeamResponseMemoryType0):
            memory = self.memory.to_dict()
        else:
            memory = self.memory

        reasoning: dict[str, Any] | None | Unset
        if isinstance(self.reasoning, Unset):
            reasoning = UNSET
        elif isinstance(self.reasoning, TeamResponseReasoningType0):
            reasoning = self.reasoning.to_dict()
        else:
            reasoning = self.reasoning

        default_tools: dict[str, Any] | None | Unset
        if isinstance(self.default_tools, Unset):
            default_tools = UNSET
        elif isinstance(self.default_tools, TeamResponseDefaultToolsType0):
            default_tools = self.default_tools.to_dict()
        else:
            default_tools = self.default_tools

        system_message: dict[str, Any] | None | Unset
        if isinstance(self.system_message, Unset):
            system_message = UNSET
        elif isinstance(self.system_message, TeamResponseSystemMessageType0):
            system_message = self.system_message.to_dict()
        else:
            system_message = self.system_message

        response_settings: dict[str, Any] | None | Unset
        if isinstance(self.response_settings, Unset):
            response_settings = UNSET
        elif isinstance(self.response_settings, TeamResponseResponseSettingsType0):
            response_settings = self.response_settings.to_dict()
        else:
            response_settings = self.response_settings

        streaming: dict[str, Any] | None | Unset
        if isinstance(self.streaming, Unset):
            streaming = UNSET
        elif isinstance(self.streaming, TeamResponseStreamingType0):
            streaming = self.streaming.to_dict()
        else:
            streaming = self.streaming

        members: list[dict[str, Any]] | None | Unset
        if isinstance(self.members, Unset):
            members = UNSET
        elif isinstance(self.members, list):
            members = []
            for members_type_0_item_data in self.members:
                members_type_0_item: dict[str, Any]
                if isinstance(members_type_0_item_data, AgentResponse):
                    members_type_0_item = members_type_0_item_data.to_dict()
                else:
                    members_type_0_item = members_type_0_item_data.to_dict()

                members.append(members_type_0_item)

        else:
            members = self.members

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, TeamResponseMetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if db_id is not UNSET:
            field_dict["db_id"] = db_id
        if description is not UNSET:
            field_dict["description"] = description
        if model is not UNSET:
            field_dict["model"] = model
        if tools is not UNSET:
            field_dict["tools"] = tools
        if sessions is not UNSET:
            field_dict["sessions"] = sessions
        if knowledge is not UNSET:
            field_dict["knowledge"] = knowledge
        if memory is not UNSET:
            field_dict["memory"] = memory
        if reasoning is not UNSET:
            field_dict["reasoning"] = reasoning
        if default_tools is not UNSET:
            field_dict["default_tools"] = default_tools
        if system_message is not UNSET:
            field_dict["system_message"] = system_message
        if response_settings is not UNSET:
            field_dict["response_settings"] = response_settings
        if streaming is not UNSET:
            field_dict["streaming"] = streaming
        if members is not UNSET:
            field_dict["members"] = members
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_response import AgentResponse
        from ..models.model_response import ModelResponse
        from ..models.team_response_default_tools_type_0 import \
            TeamResponseDefaultToolsType0
        from ..models.team_response_knowledge_type_0 import \
            TeamResponseKnowledgeType0
        from ..models.team_response_memory_type_0 import \
            TeamResponseMemoryType0
        from ..models.team_response_metadata_type_0 import \
            TeamResponseMetadataType0
        from ..models.team_response_reasoning_type_0 import \
            TeamResponseReasoningType0
        from ..models.team_response_response_settings_type_0 import \
            TeamResponseResponseSettingsType0
        from ..models.team_response_sessions_type_0 import \
            TeamResponseSessionsType0
        from ..models.team_response_streaming_type_0 import \
            TeamResponseStreamingType0
        from ..models.team_response_system_message_type_0 import \
            TeamResponseSystemMessageType0
        from ..models.team_response_tools_type_0 import TeamResponseToolsType0

        d = dict(src_dict)

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_db_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        db_id = _parse_db_id(d.pop("db_id", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_model(data: object) -> ModelResponse | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                model_type_0 = ModelResponse.from_dict(data)

                return model_type_0
            except:  # noqa: E722
                pass
            return cast(ModelResponse | None | Unset, data)

        model = _parse_model(d.pop("model", UNSET))

        def _parse_tools(data: object) -> None | TeamResponseToolsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                tools_type_0 = TeamResponseToolsType0.from_dict(data)

                return tools_type_0
            except:  # noqa: E722
                pass
            return cast(None | TeamResponseToolsType0 | Unset, data)

        tools = _parse_tools(d.pop("tools", UNSET))

        def _parse_sessions(data: object) -> None | TeamResponseSessionsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                sessions_type_0 = TeamResponseSessionsType0.from_dict(data)

                return sessions_type_0
            except:  # noqa: E722
                pass
            return cast(None | TeamResponseSessionsType0 | Unset, data)

        sessions = _parse_sessions(d.pop("sessions", UNSET))

        def _parse_knowledge(data: object) -> None | TeamResponseKnowledgeType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                knowledge_type_0 = TeamResponseKnowledgeType0.from_dict(data)

                return knowledge_type_0
            except:  # noqa: E722
                pass
            return cast(None | TeamResponseKnowledgeType0 | Unset, data)

        knowledge = _parse_knowledge(d.pop("knowledge", UNSET))

        def _parse_memory(data: object) -> None | TeamResponseMemoryType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                memory_type_0 = TeamResponseMemoryType0.from_dict(data)

                return memory_type_0
            except:  # noqa: E722
                pass
            return cast(None | TeamResponseMemoryType0 | Unset, data)

        memory = _parse_memory(d.pop("memory", UNSET))

        def _parse_reasoning(data: object) -> None | TeamResponseReasoningType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reasoning_type_0 = TeamResponseReasoningType0.from_dict(data)

                return reasoning_type_0
            except:  # noqa: E722
                pass
            return cast(None | TeamResponseReasoningType0 | Unset, data)

        reasoning = _parse_reasoning(d.pop("reasoning", UNSET))

        def _parse_default_tools(data: object) -> None | TeamResponseDefaultToolsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                default_tools_type_0 = TeamResponseDefaultToolsType0.from_dict(data)

                return default_tools_type_0
            except:  # noqa: E722
                pass
            return cast(None | TeamResponseDefaultToolsType0 | Unset, data)

        default_tools = _parse_default_tools(d.pop("default_tools", UNSET))

        def _parse_system_message(data: object) -> None | TeamResponseSystemMessageType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                system_message_type_0 = TeamResponseSystemMessageType0.from_dict(data)

                return system_message_type_0
            except:  # noqa: E722
                pass
            return cast(None | TeamResponseSystemMessageType0 | Unset, data)

        system_message = _parse_system_message(d.pop("system_message", UNSET))

        def _parse_response_settings(data: object) -> None | TeamResponseResponseSettingsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_settings_type_0 = TeamResponseResponseSettingsType0.from_dict(data)

                return response_settings_type_0
            except:  # noqa: E722
                pass
            return cast(None | TeamResponseResponseSettingsType0 | Unset, data)

        response_settings = _parse_response_settings(d.pop("response_settings", UNSET))

        def _parse_streaming(data: object) -> None | TeamResponseStreamingType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                streaming_type_0 = TeamResponseStreamingType0.from_dict(data)

                return streaming_type_0
            except:  # noqa: E722
                pass
            return cast(None | TeamResponseStreamingType0 | Unset, data)

        streaming = _parse_streaming(d.pop("streaming", UNSET))

        def _parse_members(data: object) -> list[AgentResponse | TeamResponse] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                members_type_0 = []
                _members_type_0 = data
                for members_type_0_item_data in _members_type_0:

                    def _parse_members_type_0_item(data: object) -> AgentResponse | TeamResponse:
                        try:
                            if not isinstance(data, dict):
                                raise TypeError()
                            members_type_0_item_type_0 = AgentResponse.from_dict(data)

                            return members_type_0_item_type_0
                        except:  # noqa: E722
                            pass
                        if not isinstance(data, dict):
                            raise TypeError()
                        members_type_0_item_type_1 = TeamResponse.from_dict(data)

                        return members_type_0_item_type_1

                    members_type_0_item = _parse_members_type_0_item(members_type_0_item_data)

                    members_type_0.append(members_type_0_item)

                return members_type_0
            except:  # noqa: E722
                pass
            return cast(list[AgentResponse | TeamResponse] | None | Unset, data)

        members = _parse_members(d.pop("members", UNSET))

        def _parse_metadata(data: object) -> None | TeamResponseMetadataType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = TeamResponseMetadataType0.from_dict(data)

                return metadata_type_0
            except:  # noqa: E722
                pass
            return cast(None | TeamResponseMetadataType0 | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        team_response = cls(
            id=id,
            name=name,
            db_id=db_id,
            description=description,
            model=model,
            tools=tools,
            sessions=sessions,
            knowledge=knowledge,
            memory=memory,
            reasoning=reasoning,
            default_tools=default_tools,
            system_message=system_message,
            response_settings=response_settings,
            streaming=streaming,
            members=members,
            metadata=metadata,
        )

        team_response.additional_properties = d
        return team_response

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
