from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_response_default_tools_type_0 import \
        AgentResponseDefaultToolsType0
    from ..models.agent_response_extra_messages_type_0 import \
        AgentResponseExtraMessagesType0
    from ..models.agent_response_knowledge_type_0 import \
        AgentResponseKnowledgeType0
    from ..models.agent_response_memory_type_0 import AgentResponseMemoryType0
    from ..models.agent_response_metadata_type_0 import \
        AgentResponseMetadataType0
    from ..models.agent_response_reasoning_type_0 import \
        AgentResponseReasoningType0
    from ..models.agent_response_response_settings_type_0 import \
        AgentResponseResponseSettingsType0
    from ..models.agent_response_sessions_type_0 import \
        AgentResponseSessionsType0
    from ..models.agent_response_streaming_type_0 import \
        AgentResponseStreamingType0
    from ..models.agent_response_system_message_type_0 import \
        AgentResponseSystemMessageType0
    from ..models.agent_response_tools_type_0 import AgentResponseToolsType0
    from ..models.model_response import ModelResponse


T = TypeVar("T", bound="AgentResponse")


@_attrs_define
class AgentResponse:
    """
    Attributes:
        id (None | str | Unset): Unique identifier for the agent
        name (None | str | Unset): Name of the agent
        db_id (None | str | Unset): Database identifier
        model (ModelResponse | None | Unset): Model configuration
        tools (AgentResponseToolsType0 | None | Unset): Tool configurations
        sessions (AgentResponseSessionsType0 | None | Unset): Session configurations
        knowledge (AgentResponseKnowledgeType0 | None | Unset): Knowledge base configurations
        memory (AgentResponseMemoryType0 | None | Unset): Memory configurations
        reasoning (AgentResponseReasoningType0 | None | Unset): Reasoning configurations
        default_tools (AgentResponseDefaultToolsType0 | None | Unset): Default tool settings
        system_message (AgentResponseSystemMessageType0 | None | Unset): System message configurations
        extra_messages (AgentResponseExtraMessagesType0 | None | Unset): Extra message configurations
        response_settings (AgentResponseResponseSettingsType0 | None | Unset): Response settings
        streaming (AgentResponseStreamingType0 | None | Unset): Streaming configurations
        metadata (AgentResponseMetadataType0 | None | Unset): Additional metadata
    """

    id: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    db_id: None | str | Unset = UNSET
    model: ModelResponse | None | Unset = UNSET
    tools: AgentResponseToolsType0 | None | Unset = UNSET
    sessions: AgentResponseSessionsType0 | None | Unset = UNSET
    knowledge: AgentResponseKnowledgeType0 | None | Unset = UNSET
    memory: AgentResponseMemoryType0 | None | Unset = UNSET
    reasoning: AgentResponseReasoningType0 | None | Unset = UNSET
    default_tools: AgentResponseDefaultToolsType0 | None | Unset = UNSET
    system_message: AgentResponseSystemMessageType0 | None | Unset = UNSET
    extra_messages: AgentResponseExtraMessagesType0 | None | Unset = UNSET
    response_settings: AgentResponseResponseSettingsType0 | None | Unset = UNSET
    streaming: AgentResponseStreamingType0 | None | Unset = UNSET
    metadata: AgentResponseMetadataType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_response_default_tools_type_0 import \
            AgentResponseDefaultToolsType0
        from ..models.agent_response_extra_messages_type_0 import \
            AgentResponseExtraMessagesType0
        from ..models.agent_response_knowledge_type_0 import \
            AgentResponseKnowledgeType0
        from ..models.agent_response_memory_type_0 import \
            AgentResponseMemoryType0
        from ..models.agent_response_metadata_type_0 import \
            AgentResponseMetadataType0
        from ..models.agent_response_reasoning_type_0 import \
            AgentResponseReasoningType0
        from ..models.agent_response_response_settings_type_0 import \
            AgentResponseResponseSettingsType0
        from ..models.agent_response_sessions_type_0 import \
            AgentResponseSessionsType0
        from ..models.agent_response_streaming_type_0 import \
            AgentResponseStreamingType0
        from ..models.agent_response_system_message_type_0 import \
            AgentResponseSystemMessageType0
        from ..models.agent_response_tools_type_0 import \
            AgentResponseToolsType0
        from ..models.model_response import ModelResponse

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
        elif isinstance(self.tools, AgentResponseToolsType0):
            tools = self.tools.to_dict()
        else:
            tools = self.tools

        sessions: dict[str, Any] | None | Unset
        if isinstance(self.sessions, Unset):
            sessions = UNSET
        elif isinstance(self.sessions, AgentResponseSessionsType0):
            sessions = self.sessions.to_dict()
        else:
            sessions = self.sessions

        knowledge: dict[str, Any] | None | Unset
        if isinstance(self.knowledge, Unset):
            knowledge = UNSET
        elif isinstance(self.knowledge, AgentResponseKnowledgeType0):
            knowledge = self.knowledge.to_dict()
        else:
            knowledge = self.knowledge

        memory: dict[str, Any] | None | Unset
        if isinstance(self.memory, Unset):
            memory = UNSET
        elif isinstance(self.memory, AgentResponseMemoryType0):
            memory = self.memory.to_dict()
        else:
            memory = self.memory

        reasoning: dict[str, Any] | None | Unset
        if isinstance(self.reasoning, Unset):
            reasoning = UNSET
        elif isinstance(self.reasoning, AgentResponseReasoningType0):
            reasoning = self.reasoning.to_dict()
        else:
            reasoning = self.reasoning

        default_tools: dict[str, Any] | None | Unset
        if isinstance(self.default_tools, Unset):
            default_tools = UNSET
        elif isinstance(self.default_tools, AgentResponseDefaultToolsType0):
            default_tools = self.default_tools.to_dict()
        else:
            default_tools = self.default_tools

        system_message: dict[str, Any] | None | Unset
        if isinstance(self.system_message, Unset):
            system_message = UNSET
        elif isinstance(self.system_message, AgentResponseSystemMessageType0):
            system_message = self.system_message.to_dict()
        else:
            system_message = self.system_message

        extra_messages: dict[str, Any] | None | Unset
        if isinstance(self.extra_messages, Unset):
            extra_messages = UNSET
        elif isinstance(self.extra_messages, AgentResponseExtraMessagesType0):
            extra_messages = self.extra_messages.to_dict()
        else:
            extra_messages = self.extra_messages

        response_settings: dict[str, Any] | None | Unset
        if isinstance(self.response_settings, Unset):
            response_settings = UNSET
        elif isinstance(self.response_settings, AgentResponseResponseSettingsType0):
            response_settings = self.response_settings.to_dict()
        else:
            response_settings = self.response_settings

        streaming: dict[str, Any] | None | Unset
        if isinstance(self.streaming, Unset):
            streaming = UNSET
        elif isinstance(self.streaming, AgentResponseStreamingType0):
            streaming = self.streaming.to_dict()
        else:
            streaming = self.streaming

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, AgentResponseMetadataType0):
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
        if extra_messages is not UNSET:
            field_dict["extra_messages"] = extra_messages
        if response_settings is not UNSET:
            field_dict["response_settings"] = response_settings
        if streaming is not UNSET:
            field_dict["streaming"] = streaming
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_response_default_tools_type_0 import \
            AgentResponseDefaultToolsType0
        from ..models.agent_response_extra_messages_type_0 import \
            AgentResponseExtraMessagesType0
        from ..models.agent_response_knowledge_type_0 import \
            AgentResponseKnowledgeType0
        from ..models.agent_response_memory_type_0 import \
            AgentResponseMemoryType0
        from ..models.agent_response_metadata_type_0 import \
            AgentResponseMetadataType0
        from ..models.agent_response_reasoning_type_0 import \
            AgentResponseReasoningType0
        from ..models.agent_response_response_settings_type_0 import \
            AgentResponseResponseSettingsType0
        from ..models.agent_response_sessions_type_0 import \
            AgentResponseSessionsType0
        from ..models.agent_response_streaming_type_0 import \
            AgentResponseStreamingType0
        from ..models.agent_response_system_message_type_0 import \
            AgentResponseSystemMessageType0
        from ..models.agent_response_tools_type_0 import \
            AgentResponseToolsType0
        from ..models.model_response import ModelResponse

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

        def _parse_tools(data: object) -> AgentResponseToolsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                tools_type_0 = AgentResponseToolsType0.from_dict(data)

                return tools_type_0
            except:  # noqa: E722
                pass
            return cast(AgentResponseToolsType0 | None | Unset, data)

        tools = _parse_tools(d.pop("tools", UNSET))

        def _parse_sessions(data: object) -> AgentResponseSessionsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                sessions_type_0 = AgentResponseSessionsType0.from_dict(data)

                return sessions_type_0
            except:  # noqa: E722
                pass
            return cast(AgentResponseSessionsType0 | None | Unset, data)

        sessions = _parse_sessions(d.pop("sessions", UNSET))

        def _parse_knowledge(data: object) -> AgentResponseKnowledgeType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                knowledge_type_0 = AgentResponseKnowledgeType0.from_dict(data)

                return knowledge_type_0
            except:  # noqa: E722
                pass
            return cast(AgentResponseKnowledgeType0 | None | Unset, data)

        knowledge = _parse_knowledge(d.pop("knowledge", UNSET))

        def _parse_memory(data: object) -> AgentResponseMemoryType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                memory_type_0 = AgentResponseMemoryType0.from_dict(data)

                return memory_type_0
            except:  # noqa: E722
                pass
            return cast(AgentResponseMemoryType0 | None | Unset, data)

        memory = _parse_memory(d.pop("memory", UNSET))

        def _parse_reasoning(data: object) -> AgentResponseReasoningType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reasoning_type_0 = AgentResponseReasoningType0.from_dict(data)

                return reasoning_type_0
            except:  # noqa: E722
                pass
            return cast(AgentResponseReasoningType0 | None | Unset, data)

        reasoning = _parse_reasoning(d.pop("reasoning", UNSET))

        def _parse_default_tools(data: object) -> AgentResponseDefaultToolsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                default_tools_type_0 = AgentResponseDefaultToolsType0.from_dict(data)

                return default_tools_type_0
            except:  # noqa: E722
                pass
            return cast(AgentResponseDefaultToolsType0 | None | Unset, data)

        default_tools = _parse_default_tools(d.pop("default_tools", UNSET))

        def _parse_system_message(data: object) -> AgentResponseSystemMessageType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                system_message_type_0 = AgentResponseSystemMessageType0.from_dict(data)

                return system_message_type_0
            except:  # noqa: E722
                pass
            return cast(AgentResponseSystemMessageType0 | None | Unset, data)

        system_message = _parse_system_message(d.pop("system_message", UNSET))

        def _parse_extra_messages(data: object) -> AgentResponseExtraMessagesType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                extra_messages_type_0 = AgentResponseExtraMessagesType0.from_dict(data)

                return extra_messages_type_0
            except:  # noqa: E722
                pass
            return cast(AgentResponseExtraMessagesType0 | None | Unset, data)

        extra_messages = _parse_extra_messages(d.pop("extra_messages", UNSET))

        def _parse_response_settings(data: object) -> AgentResponseResponseSettingsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_settings_type_0 = AgentResponseResponseSettingsType0.from_dict(data)

                return response_settings_type_0
            except:  # noqa: E722
                pass
            return cast(AgentResponseResponseSettingsType0 | None | Unset, data)

        response_settings = _parse_response_settings(d.pop("response_settings", UNSET))

        def _parse_streaming(data: object) -> AgentResponseStreamingType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                streaming_type_0 = AgentResponseStreamingType0.from_dict(data)

                return streaming_type_0
            except:  # noqa: E722
                pass
            return cast(AgentResponseStreamingType0 | None | Unset, data)

        streaming = _parse_streaming(d.pop("streaming", UNSET))

        def _parse_metadata(data: object) -> AgentResponseMetadataType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = AgentResponseMetadataType0.from_dict(data)

                return metadata_type_0
            except:  # noqa: E722
                pass
            return cast(AgentResponseMetadataType0 | None | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        agent_response = cls(
            id=id,
            name=name,
            db_id=db_id,
            model=model,
            tools=tools,
            sessions=sessions,
            knowledge=knowledge,
            memory=memory,
            reasoning=reasoning,
            default_tools=default_tools,
            system_message=system_message,
            extra_messages=extra_messages,
            response_settings=response_settings,
            streaming=streaming,
            metadata=metadata,
        )

        agent_response.additional_properties = d
        return agent_response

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
