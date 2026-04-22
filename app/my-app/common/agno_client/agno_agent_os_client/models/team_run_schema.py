from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.team_run_schema_audio_type_0_item import \
        TeamRunSchemaAudioType0Item
    from ..models.team_run_schema_content_type_1 import \
        TeamRunSchemaContentType1
    from ..models.team_run_schema_events_type_0_item import \
        TeamRunSchemaEventsType0Item
    from ..models.team_run_schema_files_type_0_item import \
        TeamRunSchemaFilesType0Item
    from ..models.team_run_schema_images_type_0_item import \
        TeamRunSchemaImagesType0Item
    from ..models.team_run_schema_input_media_type_0 import \
        TeamRunSchemaInputMediaType0
    from ..models.team_run_schema_messages_type_0_item import \
        TeamRunSchemaMessagesType0Item
    from ..models.team_run_schema_metrics_type_0 import \
        TeamRunSchemaMetricsType0
    from ..models.team_run_schema_reasoning_messages_type_0_item import \
        TeamRunSchemaReasoningMessagesType0Item
    from ..models.team_run_schema_reasoning_steps_type_0_item import \
        TeamRunSchemaReasoningStepsType0Item
    from ..models.team_run_schema_references_type_0_item import \
        TeamRunSchemaReferencesType0Item
    from ..models.team_run_schema_response_audio_type_0 import \
        TeamRunSchemaResponseAudioType0
    from ..models.team_run_schema_tools_type_0_item import \
        TeamRunSchemaToolsType0Item
    from ..models.team_run_schema_videos_type_0_item import \
        TeamRunSchemaVideosType0Item


T = TypeVar("T", bound="TeamRunSchema")


@_attrs_define
class TeamRunSchema:
    """
    Attributes:
        run_id (str): Unique identifier for the team run
        parent_run_id (None | str | Unset): Parent run ID if this is a nested run
        team_id (None | str | Unset): Team ID that executed this run
        content (None | str | TeamRunSchemaContentType1 | Unset): Output content from the team run
        reasoning_content (None | str | Unset): Reasoning content if reasoning was enabled
        reasoning_steps (list[TeamRunSchemaReasoningStepsType0Item] | None | Unset): List of reasoning steps
        run_input (None | str | Unset): Input provided to the run
        run_response_format (None | str | Unset): Format of the response (text/json)
        metrics (None | TeamRunSchemaMetricsType0 | Unset): Performance and usage metrics
        tools (list[TeamRunSchemaToolsType0Item] | None | Unset): Tools used in the run
        messages (list[TeamRunSchemaMessagesType0Item] | None | Unset): Message history for the run
        events (list[TeamRunSchemaEventsType0Item] | None | Unset): Events generated during the run
        created_at (datetime.datetime | None | Unset): Run creation timestamp
        references (list[TeamRunSchemaReferencesType0Item] | None | Unset): References cited in the run
        reasoning_messages (list[TeamRunSchemaReasoningMessagesType0Item] | None | Unset): Reasoning process messages
        input_media (None | TeamRunSchemaInputMediaType0 | Unset): Input media attachments
        images (list[TeamRunSchemaImagesType0Item] | None | Unset): Images included in the run
        videos (list[TeamRunSchemaVideosType0Item] | None | Unset): Videos included in the run
        audio (list[TeamRunSchemaAudioType0Item] | None | Unset): Audio files included in the run
        files (list[TeamRunSchemaFilesType0Item] | None | Unset): Files included in the run
        response_audio (None | TeamRunSchemaResponseAudioType0 | Unset): Audio response if generated
    """

    run_id: str
    parent_run_id: None | str | Unset = UNSET
    team_id: None | str | Unset = UNSET
    content: None | str | TeamRunSchemaContentType1 | Unset = UNSET
    reasoning_content: None | str | Unset = UNSET
    reasoning_steps: list[TeamRunSchemaReasoningStepsType0Item] | None | Unset = UNSET
    run_input: None | str | Unset = UNSET
    run_response_format: None | str | Unset = UNSET
    metrics: None | TeamRunSchemaMetricsType0 | Unset = UNSET
    tools: list[TeamRunSchemaToolsType0Item] | None | Unset = UNSET
    messages: list[TeamRunSchemaMessagesType0Item] | None | Unset = UNSET
    events: list[TeamRunSchemaEventsType0Item] | None | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    references: list[TeamRunSchemaReferencesType0Item] | None | Unset = UNSET
    reasoning_messages: list[TeamRunSchemaReasoningMessagesType0Item] | None | Unset = UNSET
    input_media: None | TeamRunSchemaInputMediaType0 | Unset = UNSET
    images: list[TeamRunSchemaImagesType0Item] | None | Unset = UNSET
    videos: list[TeamRunSchemaVideosType0Item] | None | Unset = UNSET
    audio: list[TeamRunSchemaAudioType0Item] | None | Unset = UNSET
    files: list[TeamRunSchemaFilesType0Item] | None | Unset = UNSET
    response_audio: None | TeamRunSchemaResponseAudioType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.team_run_schema_content_type_1 import \
            TeamRunSchemaContentType1
        from ..models.team_run_schema_input_media_type_0 import \
            TeamRunSchemaInputMediaType0
        from ..models.team_run_schema_metrics_type_0 import \
            TeamRunSchemaMetricsType0
        from ..models.team_run_schema_response_audio_type_0 import \
            TeamRunSchemaResponseAudioType0

        run_id = self.run_id

        parent_run_id: None | str | Unset
        if isinstance(self.parent_run_id, Unset):
            parent_run_id = UNSET
        else:
            parent_run_id = self.parent_run_id

        team_id: None | str | Unset
        if isinstance(self.team_id, Unset):
            team_id = UNSET
        else:
            team_id = self.team_id

        content: dict[str, Any] | None | str | Unset
        if isinstance(self.content, Unset):
            content = UNSET
        elif isinstance(self.content, TeamRunSchemaContentType1):
            content = self.content.to_dict()
        else:
            content = self.content

        reasoning_content: None | str | Unset
        if isinstance(self.reasoning_content, Unset):
            reasoning_content = UNSET
        else:
            reasoning_content = self.reasoning_content

        reasoning_steps: list[dict[str, Any]] | None | Unset
        if isinstance(self.reasoning_steps, Unset):
            reasoning_steps = UNSET
        elif isinstance(self.reasoning_steps, list):
            reasoning_steps = []
            for reasoning_steps_type_0_item_data in self.reasoning_steps:
                reasoning_steps_type_0_item = reasoning_steps_type_0_item_data.to_dict()
                reasoning_steps.append(reasoning_steps_type_0_item)

        else:
            reasoning_steps = self.reasoning_steps

        run_input: None | str | Unset
        if isinstance(self.run_input, Unset):
            run_input = UNSET
        else:
            run_input = self.run_input

        run_response_format: None | str | Unset
        if isinstance(self.run_response_format, Unset):
            run_response_format = UNSET
        else:
            run_response_format = self.run_response_format

        metrics: dict[str, Any] | None | Unset
        if isinstance(self.metrics, Unset):
            metrics = UNSET
        elif isinstance(self.metrics, TeamRunSchemaMetricsType0):
            metrics = self.metrics.to_dict()
        else:
            metrics = self.metrics

        tools: list[dict[str, Any]] | None | Unset
        if isinstance(self.tools, Unset):
            tools = UNSET
        elif isinstance(self.tools, list):
            tools = []
            for tools_type_0_item_data in self.tools:
                tools_type_0_item = tools_type_0_item_data.to_dict()
                tools.append(tools_type_0_item)

        else:
            tools = self.tools

        messages: list[dict[str, Any]] | None | Unset
        if isinstance(self.messages, Unset):
            messages = UNSET
        elif isinstance(self.messages, list):
            messages = []
            for messages_type_0_item_data in self.messages:
                messages_type_0_item = messages_type_0_item_data.to_dict()
                messages.append(messages_type_0_item)

        else:
            messages = self.messages

        events: list[dict[str, Any]] | None | Unset
        if isinstance(self.events, Unset):
            events = UNSET
        elif isinstance(self.events, list):
            events = []
            for events_type_0_item_data in self.events:
                events_type_0_item = events_type_0_item_data.to_dict()
                events.append(events_type_0_item)

        else:
            events = self.events

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        references: list[dict[str, Any]] | None | Unset
        if isinstance(self.references, Unset):
            references = UNSET
        elif isinstance(self.references, list):
            references = []
            for references_type_0_item_data in self.references:
                references_type_0_item = references_type_0_item_data.to_dict()
                references.append(references_type_0_item)

        else:
            references = self.references

        reasoning_messages: list[dict[str, Any]] | None | Unset
        if isinstance(self.reasoning_messages, Unset):
            reasoning_messages = UNSET
        elif isinstance(self.reasoning_messages, list):
            reasoning_messages = []
            for reasoning_messages_type_0_item_data in self.reasoning_messages:
                reasoning_messages_type_0_item = reasoning_messages_type_0_item_data.to_dict()
                reasoning_messages.append(reasoning_messages_type_0_item)

        else:
            reasoning_messages = self.reasoning_messages

        input_media: dict[str, Any] | None | Unset
        if isinstance(self.input_media, Unset):
            input_media = UNSET
        elif isinstance(self.input_media, TeamRunSchemaInputMediaType0):
            input_media = self.input_media.to_dict()
        else:
            input_media = self.input_media

        images: list[dict[str, Any]] | None | Unset
        if isinstance(self.images, Unset):
            images = UNSET
        elif isinstance(self.images, list):
            images = []
            for images_type_0_item_data in self.images:
                images_type_0_item = images_type_0_item_data.to_dict()
                images.append(images_type_0_item)

        else:
            images = self.images

        videos: list[dict[str, Any]] | None | Unset
        if isinstance(self.videos, Unset):
            videos = UNSET
        elif isinstance(self.videos, list):
            videos = []
            for videos_type_0_item_data in self.videos:
                videos_type_0_item = videos_type_0_item_data.to_dict()
                videos.append(videos_type_0_item)

        else:
            videos = self.videos

        audio: list[dict[str, Any]] | None | Unset
        if isinstance(self.audio, Unset):
            audio = UNSET
        elif isinstance(self.audio, list):
            audio = []
            for audio_type_0_item_data in self.audio:
                audio_type_0_item = audio_type_0_item_data.to_dict()
                audio.append(audio_type_0_item)

        else:
            audio = self.audio

        files: list[dict[str, Any]] | None | Unset
        if isinstance(self.files, Unset):
            files = UNSET
        elif isinstance(self.files, list):
            files = []
            for files_type_0_item_data in self.files:
                files_type_0_item = files_type_0_item_data.to_dict()
                files.append(files_type_0_item)

        else:
            files = self.files

        response_audio: dict[str, Any] | None | Unset
        if isinstance(self.response_audio, Unset):
            response_audio = UNSET
        elif isinstance(self.response_audio, TeamRunSchemaResponseAudioType0):
            response_audio = self.response_audio.to_dict()
        else:
            response_audio = self.response_audio

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "run_id": run_id,
            }
        )
        if parent_run_id is not UNSET:
            field_dict["parent_run_id"] = parent_run_id
        if team_id is not UNSET:
            field_dict["team_id"] = team_id
        if content is not UNSET:
            field_dict["content"] = content
        if reasoning_content is not UNSET:
            field_dict["reasoning_content"] = reasoning_content
        if reasoning_steps is not UNSET:
            field_dict["reasoning_steps"] = reasoning_steps
        if run_input is not UNSET:
            field_dict["run_input"] = run_input
        if run_response_format is not UNSET:
            field_dict["run_response_format"] = run_response_format
        if metrics is not UNSET:
            field_dict["metrics"] = metrics
        if tools is not UNSET:
            field_dict["tools"] = tools
        if messages is not UNSET:
            field_dict["messages"] = messages
        if events is not UNSET:
            field_dict["events"] = events
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if references is not UNSET:
            field_dict["references"] = references
        if reasoning_messages is not UNSET:
            field_dict["reasoning_messages"] = reasoning_messages
        if input_media is not UNSET:
            field_dict["input_media"] = input_media
        if images is not UNSET:
            field_dict["images"] = images
        if videos is not UNSET:
            field_dict["videos"] = videos
        if audio is not UNSET:
            field_dict["audio"] = audio
        if files is not UNSET:
            field_dict["files"] = files
        if response_audio is not UNSET:
            field_dict["response_audio"] = response_audio

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.team_run_schema_audio_type_0_item import \
            TeamRunSchemaAudioType0Item
        from ..models.team_run_schema_content_type_1 import \
            TeamRunSchemaContentType1
        from ..models.team_run_schema_events_type_0_item import \
            TeamRunSchemaEventsType0Item
        from ..models.team_run_schema_files_type_0_item import \
            TeamRunSchemaFilesType0Item
        from ..models.team_run_schema_images_type_0_item import \
            TeamRunSchemaImagesType0Item
        from ..models.team_run_schema_input_media_type_0 import \
            TeamRunSchemaInputMediaType0
        from ..models.team_run_schema_messages_type_0_item import \
            TeamRunSchemaMessagesType0Item
        from ..models.team_run_schema_metrics_type_0 import \
            TeamRunSchemaMetricsType0
        from ..models.team_run_schema_reasoning_messages_type_0_item import \
            TeamRunSchemaReasoningMessagesType0Item
        from ..models.team_run_schema_reasoning_steps_type_0_item import \
            TeamRunSchemaReasoningStepsType0Item
        from ..models.team_run_schema_references_type_0_item import \
            TeamRunSchemaReferencesType0Item
        from ..models.team_run_schema_response_audio_type_0 import \
            TeamRunSchemaResponseAudioType0
        from ..models.team_run_schema_tools_type_0_item import \
            TeamRunSchemaToolsType0Item
        from ..models.team_run_schema_videos_type_0_item import \
            TeamRunSchemaVideosType0Item

        d = dict(src_dict)
        run_id = d.pop("run_id")

        def _parse_parent_run_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        parent_run_id = _parse_parent_run_id(d.pop("parent_run_id", UNSET))

        def _parse_team_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_id = _parse_team_id(d.pop("team_id", UNSET))

        def _parse_content(data: object) -> None | str | TeamRunSchemaContentType1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                content_type_1 = TeamRunSchemaContentType1.from_dict(data)

                return content_type_1
            except:  # noqa: E722
                pass
            return cast(None | str | TeamRunSchemaContentType1 | Unset, data)

        content = _parse_content(d.pop("content", UNSET))

        def _parse_reasoning_content(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reasoning_content = _parse_reasoning_content(d.pop("reasoning_content", UNSET))

        def _parse_reasoning_steps(data: object) -> list[TeamRunSchemaReasoningStepsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                reasoning_steps_type_0 = []
                _reasoning_steps_type_0 = data
                for reasoning_steps_type_0_item_data in _reasoning_steps_type_0:
                    reasoning_steps_type_0_item = TeamRunSchemaReasoningStepsType0Item.from_dict(
                        reasoning_steps_type_0_item_data
                    )

                    reasoning_steps_type_0.append(reasoning_steps_type_0_item)

                return reasoning_steps_type_0
            except:  # noqa: E722
                pass
            return cast(list[TeamRunSchemaReasoningStepsType0Item] | None | Unset, data)

        reasoning_steps = _parse_reasoning_steps(d.pop("reasoning_steps", UNSET))

        def _parse_run_input(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        run_input = _parse_run_input(d.pop("run_input", UNSET))

        def _parse_run_response_format(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        run_response_format = _parse_run_response_format(d.pop("run_response_format", UNSET))

        def _parse_metrics(data: object) -> None | TeamRunSchemaMetricsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metrics_type_0 = TeamRunSchemaMetricsType0.from_dict(data)

                return metrics_type_0
            except:  # noqa: E722
                pass
            return cast(None | TeamRunSchemaMetricsType0 | Unset, data)

        metrics = _parse_metrics(d.pop("metrics", UNSET))

        def _parse_tools(data: object) -> list[TeamRunSchemaToolsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tools_type_0 = []
                _tools_type_0 = data
                for tools_type_0_item_data in _tools_type_0:
                    tools_type_0_item = TeamRunSchemaToolsType0Item.from_dict(tools_type_0_item_data)

                    tools_type_0.append(tools_type_0_item)

                return tools_type_0
            except:  # noqa: E722
                pass
            return cast(list[TeamRunSchemaToolsType0Item] | None | Unset, data)

        tools = _parse_tools(d.pop("tools", UNSET))

        def _parse_messages(data: object) -> list[TeamRunSchemaMessagesType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                messages_type_0 = []
                _messages_type_0 = data
                for messages_type_0_item_data in _messages_type_0:
                    messages_type_0_item = TeamRunSchemaMessagesType0Item.from_dict(messages_type_0_item_data)

                    messages_type_0.append(messages_type_0_item)

                return messages_type_0
            except:  # noqa: E722
                pass
            return cast(list[TeamRunSchemaMessagesType0Item] | None | Unset, data)

        messages = _parse_messages(d.pop("messages", UNSET))

        def _parse_events(data: object) -> list[TeamRunSchemaEventsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                events_type_0 = []
                _events_type_0 = data
                for events_type_0_item_data in _events_type_0:
                    events_type_0_item = TeamRunSchemaEventsType0Item.from_dict(events_type_0_item_data)

                    events_type_0.append(events_type_0_item)

                return events_type_0
            except:  # noqa: E722
                pass
            return cast(list[TeamRunSchemaEventsType0Item] | None | Unset, data)

        events = _parse_events(d.pop("events", UNSET))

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

        def _parse_references(data: object) -> list[TeamRunSchemaReferencesType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                references_type_0 = []
                _references_type_0 = data
                for references_type_0_item_data in _references_type_0:
                    references_type_0_item = TeamRunSchemaReferencesType0Item.from_dict(references_type_0_item_data)

                    references_type_0.append(references_type_0_item)

                return references_type_0
            except:  # noqa: E722
                pass
            return cast(list[TeamRunSchemaReferencesType0Item] | None | Unset, data)

        references = _parse_references(d.pop("references", UNSET))

        def _parse_reasoning_messages(data: object) -> list[TeamRunSchemaReasoningMessagesType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                reasoning_messages_type_0 = []
                _reasoning_messages_type_0 = data
                for reasoning_messages_type_0_item_data in _reasoning_messages_type_0:
                    reasoning_messages_type_0_item = TeamRunSchemaReasoningMessagesType0Item.from_dict(
                        reasoning_messages_type_0_item_data
                    )

                    reasoning_messages_type_0.append(reasoning_messages_type_0_item)

                return reasoning_messages_type_0
            except:  # noqa: E722
                pass
            return cast(list[TeamRunSchemaReasoningMessagesType0Item] | None | Unset, data)

        reasoning_messages = _parse_reasoning_messages(d.pop("reasoning_messages", UNSET))

        def _parse_input_media(data: object) -> None | TeamRunSchemaInputMediaType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                input_media_type_0 = TeamRunSchemaInputMediaType0.from_dict(data)

                return input_media_type_0
            except:  # noqa: E722
                pass
            return cast(None | TeamRunSchemaInputMediaType0 | Unset, data)

        input_media = _parse_input_media(d.pop("input_media", UNSET))

        def _parse_images(data: object) -> list[TeamRunSchemaImagesType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                images_type_0 = []
                _images_type_0 = data
                for images_type_0_item_data in _images_type_0:
                    images_type_0_item = TeamRunSchemaImagesType0Item.from_dict(images_type_0_item_data)

                    images_type_0.append(images_type_0_item)

                return images_type_0
            except:  # noqa: E722
                pass
            return cast(list[TeamRunSchemaImagesType0Item] | None | Unset, data)

        images = _parse_images(d.pop("images", UNSET))

        def _parse_videos(data: object) -> list[TeamRunSchemaVideosType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                videos_type_0 = []
                _videos_type_0 = data
                for videos_type_0_item_data in _videos_type_0:
                    videos_type_0_item = TeamRunSchemaVideosType0Item.from_dict(videos_type_0_item_data)

                    videos_type_0.append(videos_type_0_item)

                return videos_type_0
            except:  # noqa: E722
                pass
            return cast(list[TeamRunSchemaVideosType0Item] | None | Unset, data)

        videos = _parse_videos(d.pop("videos", UNSET))

        def _parse_audio(data: object) -> list[TeamRunSchemaAudioType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                audio_type_0 = []
                _audio_type_0 = data
                for audio_type_0_item_data in _audio_type_0:
                    audio_type_0_item = TeamRunSchemaAudioType0Item.from_dict(audio_type_0_item_data)

                    audio_type_0.append(audio_type_0_item)

                return audio_type_0
            except:  # noqa: E722
                pass
            return cast(list[TeamRunSchemaAudioType0Item] | None | Unset, data)

        audio = _parse_audio(d.pop("audio", UNSET))

        def _parse_files(data: object) -> list[TeamRunSchemaFilesType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                files_type_0 = []
                _files_type_0 = data
                for files_type_0_item_data in _files_type_0:
                    files_type_0_item = TeamRunSchemaFilesType0Item.from_dict(files_type_0_item_data)

                    files_type_0.append(files_type_0_item)

                return files_type_0
            except:  # noqa: E722
                pass
            return cast(list[TeamRunSchemaFilesType0Item] | None | Unset, data)

        files = _parse_files(d.pop("files", UNSET))

        def _parse_response_audio(data: object) -> None | TeamRunSchemaResponseAudioType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_audio_type_0 = TeamRunSchemaResponseAudioType0.from_dict(data)

                return response_audio_type_0
            except:  # noqa: E722
                pass
            return cast(None | TeamRunSchemaResponseAudioType0 | Unset, data)

        response_audio = _parse_response_audio(d.pop("response_audio", UNSET))

        team_run_schema = cls(
            run_id=run_id,
            parent_run_id=parent_run_id,
            team_id=team_id,
            content=content,
            reasoning_content=reasoning_content,
            reasoning_steps=reasoning_steps,
            run_input=run_input,
            run_response_format=run_response_format,
            metrics=metrics,
            tools=tools,
            messages=messages,
            events=events,
            created_at=created_at,
            references=references,
            reasoning_messages=reasoning_messages,
            input_media=input_media,
            images=images,
            videos=videos,
            audio=audio,
            files=files,
            response_audio=response_audio,
        )

        team_run_schema.additional_properties = d
        return team_run_schema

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
