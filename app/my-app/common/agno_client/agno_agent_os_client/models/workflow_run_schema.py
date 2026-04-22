from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.workflow_run_schema_audio_type_0_item import \
        WorkflowRunSchemaAudioType0Item
    from ..models.workflow_run_schema_content_type_1 import \
        WorkflowRunSchemaContentType1
    from ..models.workflow_run_schema_events_type_0_item import \
        WorkflowRunSchemaEventsType0Item
    from ..models.workflow_run_schema_files_type_0_item import \
        WorkflowRunSchemaFilesType0Item
    from ..models.workflow_run_schema_images_type_0_item import \
        WorkflowRunSchemaImagesType0Item
    from ..models.workflow_run_schema_metrics_type_0 import \
        WorkflowRunSchemaMetricsType0
    from ..models.workflow_run_schema_reasoning_messages_type_0_item import \
        WorkflowRunSchemaReasoningMessagesType0Item
    from ..models.workflow_run_schema_reasoning_steps_type_0_item import \
        WorkflowRunSchemaReasoningStepsType0Item
    from ..models.workflow_run_schema_references_type_0_item import \
        WorkflowRunSchemaReferencesType0Item
    from ..models.workflow_run_schema_response_audio_type_0 import \
        WorkflowRunSchemaResponseAudioType0
    from ..models.workflow_run_schema_step_executor_runs_type_0_item import \
        WorkflowRunSchemaStepExecutorRunsType0Item
    from ..models.workflow_run_schema_step_results_type_0_item import \
        WorkflowRunSchemaStepResultsType0Item
    from ..models.workflow_run_schema_videos_type_0_item import \
        WorkflowRunSchemaVideosType0Item


T = TypeVar("T", bound="WorkflowRunSchema")


@_attrs_define
class WorkflowRunSchema:
    """
    Attributes:
        run_id (str): Unique identifier for the workflow run
        run_input (None | str | Unset): Input provided to the workflow
        events (list[WorkflowRunSchemaEventsType0Item] | None | Unset): Events generated during the workflow
        workflow_id (None | str | Unset): Workflow ID that was executed
        user_id (None | str | Unset): User ID associated with the run
        content (None | str | Unset | WorkflowRunSchemaContentType1): Output content from the workflow
        content_type (None | str | Unset): Type of content returned
        status (None | str | Unset): Status of the workflow run
        step_results (list[WorkflowRunSchemaStepResultsType0Item] | None | Unset): Results from each workflow step
        step_executor_runs (list[WorkflowRunSchemaStepExecutorRunsType0Item] | None | Unset): Executor runs for each
            step
        metrics (None | Unset | WorkflowRunSchemaMetricsType0): Performance and usage metrics
        created_at (int | None | Unset): Unix timestamp of run creation
        reasoning_content (None | str | Unset): Reasoning content if reasoning was enabled
        reasoning_steps (list[WorkflowRunSchemaReasoningStepsType0Item] | None | Unset): List of reasoning steps
        references (list[WorkflowRunSchemaReferencesType0Item] | None | Unset): References cited in the workflow
        reasoning_messages (list[WorkflowRunSchemaReasoningMessagesType0Item] | None | Unset): Reasoning process
            messages
        images (list[WorkflowRunSchemaImagesType0Item] | None | Unset): Images included in the workflow
        videos (list[WorkflowRunSchemaVideosType0Item] | None | Unset): Videos included in the workflow
        audio (list[WorkflowRunSchemaAudioType0Item] | None | Unset): Audio files included in the workflow
        files (list[WorkflowRunSchemaFilesType0Item] | None | Unset): Files included in the workflow
        response_audio (None | Unset | WorkflowRunSchemaResponseAudioType0): Audio response if generated
    """

    run_id: str
    run_input: None | str | Unset = UNSET
    events: list[WorkflowRunSchemaEventsType0Item] | None | Unset = UNSET
    workflow_id: None | str | Unset = UNSET
    user_id: None | str | Unset = UNSET
    content: None | str | Unset | WorkflowRunSchemaContentType1 = UNSET
    content_type: None | str | Unset = UNSET
    status: None | str | Unset = UNSET
    step_results: list[WorkflowRunSchemaStepResultsType0Item] | None | Unset = UNSET
    step_executor_runs: list[WorkflowRunSchemaStepExecutorRunsType0Item] | None | Unset = UNSET
    metrics: None | Unset | WorkflowRunSchemaMetricsType0 = UNSET
    created_at: int | None | Unset = UNSET
    reasoning_content: None | str | Unset = UNSET
    reasoning_steps: list[WorkflowRunSchemaReasoningStepsType0Item] | None | Unset = UNSET
    references: list[WorkflowRunSchemaReferencesType0Item] | None | Unset = UNSET
    reasoning_messages: list[WorkflowRunSchemaReasoningMessagesType0Item] | None | Unset = UNSET
    images: list[WorkflowRunSchemaImagesType0Item] | None | Unset = UNSET
    videos: list[WorkflowRunSchemaVideosType0Item] | None | Unset = UNSET
    audio: list[WorkflowRunSchemaAudioType0Item] | None | Unset = UNSET
    files: list[WorkflowRunSchemaFilesType0Item] | None | Unset = UNSET
    response_audio: None | Unset | WorkflowRunSchemaResponseAudioType0 = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.workflow_run_schema_content_type_1 import \
            WorkflowRunSchemaContentType1
        from ..models.workflow_run_schema_metrics_type_0 import \
            WorkflowRunSchemaMetricsType0
        from ..models.workflow_run_schema_response_audio_type_0 import \
            WorkflowRunSchemaResponseAudioType0

        run_id = self.run_id

        run_input: None | str | Unset
        if isinstance(self.run_input, Unset):
            run_input = UNSET
        else:
            run_input = self.run_input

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

        workflow_id: None | str | Unset
        if isinstance(self.workflow_id, Unset):
            workflow_id = UNSET
        else:
            workflow_id = self.workflow_id

        user_id: None | str | Unset
        if isinstance(self.user_id, Unset):
            user_id = UNSET
        else:
            user_id = self.user_id

        content: dict[str, Any] | None | str | Unset
        if isinstance(self.content, Unset):
            content = UNSET
        elif isinstance(self.content, WorkflowRunSchemaContentType1):
            content = self.content.to_dict()
        else:
            content = self.content

        content_type: None | str | Unset
        if isinstance(self.content_type, Unset):
            content_type = UNSET
        else:
            content_type = self.content_type

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        step_results: list[dict[str, Any]] | None | Unset
        if isinstance(self.step_results, Unset):
            step_results = UNSET
        elif isinstance(self.step_results, list):
            step_results = []
            for step_results_type_0_item_data in self.step_results:
                step_results_type_0_item = step_results_type_0_item_data.to_dict()
                step_results.append(step_results_type_0_item)

        else:
            step_results = self.step_results

        step_executor_runs: list[dict[str, Any]] | None | Unset
        if isinstance(self.step_executor_runs, Unset):
            step_executor_runs = UNSET
        elif isinstance(self.step_executor_runs, list):
            step_executor_runs = []
            for step_executor_runs_type_0_item_data in self.step_executor_runs:
                step_executor_runs_type_0_item = step_executor_runs_type_0_item_data.to_dict()
                step_executor_runs.append(step_executor_runs_type_0_item)

        else:
            step_executor_runs = self.step_executor_runs

        metrics: dict[str, Any] | None | Unset
        if isinstance(self.metrics, Unset):
            metrics = UNSET
        elif isinstance(self.metrics, WorkflowRunSchemaMetricsType0):
            metrics = self.metrics.to_dict()
        else:
            metrics = self.metrics

        created_at: int | None | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        else:
            created_at = self.created_at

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
        elif isinstance(self.response_audio, WorkflowRunSchemaResponseAudioType0):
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
        if run_input is not UNSET:
            field_dict["run_input"] = run_input
        if events is not UNSET:
            field_dict["events"] = events
        if workflow_id is not UNSET:
            field_dict["workflow_id"] = workflow_id
        if user_id is not UNSET:
            field_dict["user_id"] = user_id
        if content is not UNSET:
            field_dict["content"] = content
        if content_type is not UNSET:
            field_dict["content_type"] = content_type
        if status is not UNSET:
            field_dict["status"] = status
        if step_results is not UNSET:
            field_dict["step_results"] = step_results
        if step_executor_runs is not UNSET:
            field_dict["step_executor_runs"] = step_executor_runs
        if metrics is not UNSET:
            field_dict["metrics"] = metrics
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if reasoning_content is not UNSET:
            field_dict["reasoning_content"] = reasoning_content
        if reasoning_steps is not UNSET:
            field_dict["reasoning_steps"] = reasoning_steps
        if references is not UNSET:
            field_dict["references"] = references
        if reasoning_messages is not UNSET:
            field_dict["reasoning_messages"] = reasoning_messages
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
        from ..models.workflow_run_schema_audio_type_0_item import \
            WorkflowRunSchemaAudioType0Item
        from ..models.workflow_run_schema_content_type_1 import \
            WorkflowRunSchemaContentType1
        from ..models.workflow_run_schema_events_type_0_item import \
            WorkflowRunSchemaEventsType0Item
        from ..models.workflow_run_schema_files_type_0_item import \
            WorkflowRunSchemaFilesType0Item
        from ..models.workflow_run_schema_images_type_0_item import \
            WorkflowRunSchemaImagesType0Item
        from ..models.workflow_run_schema_metrics_type_0 import \
            WorkflowRunSchemaMetricsType0
        from ..models.workflow_run_schema_reasoning_messages_type_0_item import \
            WorkflowRunSchemaReasoningMessagesType0Item
        from ..models.workflow_run_schema_reasoning_steps_type_0_item import \
            WorkflowRunSchemaReasoningStepsType0Item
        from ..models.workflow_run_schema_references_type_0_item import \
            WorkflowRunSchemaReferencesType0Item
        from ..models.workflow_run_schema_response_audio_type_0 import \
            WorkflowRunSchemaResponseAudioType0
        from ..models.workflow_run_schema_step_executor_runs_type_0_item import \
            WorkflowRunSchemaStepExecutorRunsType0Item
        from ..models.workflow_run_schema_step_results_type_0_item import \
            WorkflowRunSchemaStepResultsType0Item
        from ..models.workflow_run_schema_videos_type_0_item import \
            WorkflowRunSchemaVideosType0Item

        d = dict(src_dict)
        run_id = d.pop("run_id")

        def _parse_run_input(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        run_input = _parse_run_input(d.pop("run_input", UNSET))

        def _parse_events(data: object) -> list[WorkflowRunSchemaEventsType0Item] | None | Unset:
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
                    events_type_0_item = WorkflowRunSchemaEventsType0Item.from_dict(events_type_0_item_data)

                    events_type_0.append(events_type_0_item)

                return events_type_0
            except:  # noqa: E722
                pass
            return cast(list[WorkflowRunSchemaEventsType0Item] | None | Unset, data)

        events = _parse_events(d.pop("events", UNSET))

        def _parse_workflow_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        workflow_id = _parse_workflow_id(d.pop("workflow_id", UNSET))

        def _parse_user_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        user_id = _parse_user_id(d.pop("user_id", UNSET))

        def _parse_content(data: object) -> None | str | Unset | WorkflowRunSchemaContentType1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                content_type_1 = WorkflowRunSchemaContentType1.from_dict(data)

                return content_type_1
            except:  # noqa: E722
                pass
            return cast(None | str | Unset | WorkflowRunSchemaContentType1, data)

        content = _parse_content(d.pop("content", UNSET))

        def _parse_content_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        content_type = _parse_content_type(d.pop("content_type", UNSET))

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_step_results(data: object) -> list[WorkflowRunSchemaStepResultsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                step_results_type_0 = []
                _step_results_type_0 = data
                for step_results_type_0_item_data in _step_results_type_0:
                    step_results_type_0_item = WorkflowRunSchemaStepResultsType0Item.from_dict(
                        step_results_type_0_item_data
                    )

                    step_results_type_0.append(step_results_type_0_item)

                return step_results_type_0
            except:  # noqa: E722
                pass
            return cast(list[WorkflowRunSchemaStepResultsType0Item] | None | Unset, data)

        step_results = _parse_step_results(d.pop("step_results", UNSET))

        def _parse_step_executor_runs(data: object) -> list[WorkflowRunSchemaStepExecutorRunsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                step_executor_runs_type_0 = []
                _step_executor_runs_type_0 = data
                for step_executor_runs_type_0_item_data in _step_executor_runs_type_0:
                    step_executor_runs_type_0_item = WorkflowRunSchemaStepExecutorRunsType0Item.from_dict(
                        step_executor_runs_type_0_item_data
                    )

                    step_executor_runs_type_0.append(step_executor_runs_type_0_item)

                return step_executor_runs_type_0
            except:  # noqa: E722
                pass
            return cast(list[WorkflowRunSchemaStepExecutorRunsType0Item] | None | Unset, data)

        step_executor_runs = _parse_step_executor_runs(d.pop("step_executor_runs", UNSET))

        def _parse_metrics(data: object) -> None | Unset | WorkflowRunSchemaMetricsType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metrics_type_0 = WorkflowRunSchemaMetricsType0.from_dict(data)

                return metrics_type_0
            except:  # noqa: E722
                pass
            return cast(None | Unset | WorkflowRunSchemaMetricsType0, data)

        metrics = _parse_metrics(d.pop("metrics", UNSET))

        def _parse_created_at(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        def _parse_reasoning_content(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reasoning_content = _parse_reasoning_content(d.pop("reasoning_content", UNSET))

        def _parse_reasoning_steps(data: object) -> list[WorkflowRunSchemaReasoningStepsType0Item] | None | Unset:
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
                    reasoning_steps_type_0_item = WorkflowRunSchemaReasoningStepsType0Item.from_dict(
                        reasoning_steps_type_0_item_data
                    )

                    reasoning_steps_type_0.append(reasoning_steps_type_0_item)

                return reasoning_steps_type_0
            except:  # noqa: E722
                pass
            return cast(list[WorkflowRunSchemaReasoningStepsType0Item] | None | Unset, data)

        reasoning_steps = _parse_reasoning_steps(d.pop("reasoning_steps", UNSET))

        def _parse_references(data: object) -> list[WorkflowRunSchemaReferencesType0Item] | None | Unset:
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
                    references_type_0_item = WorkflowRunSchemaReferencesType0Item.from_dict(references_type_0_item_data)

                    references_type_0.append(references_type_0_item)

                return references_type_0
            except:  # noqa: E722
                pass
            return cast(list[WorkflowRunSchemaReferencesType0Item] | None | Unset, data)

        references = _parse_references(d.pop("references", UNSET))

        def _parse_reasoning_messages(data: object) -> list[WorkflowRunSchemaReasoningMessagesType0Item] | None | Unset:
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
                    reasoning_messages_type_0_item = WorkflowRunSchemaReasoningMessagesType0Item.from_dict(
                        reasoning_messages_type_0_item_data
                    )

                    reasoning_messages_type_0.append(reasoning_messages_type_0_item)

                return reasoning_messages_type_0
            except:  # noqa: E722
                pass
            return cast(list[WorkflowRunSchemaReasoningMessagesType0Item] | None | Unset, data)

        reasoning_messages = _parse_reasoning_messages(d.pop("reasoning_messages", UNSET))

        def _parse_images(data: object) -> list[WorkflowRunSchemaImagesType0Item] | None | Unset:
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
                    images_type_0_item = WorkflowRunSchemaImagesType0Item.from_dict(images_type_0_item_data)

                    images_type_0.append(images_type_0_item)

                return images_type_0
            except:  # noqa: E722
                pass
            return cast(list[WorkflowRunSchemaImagesType0Item] | None | Unset, data)

        images = _parse_images(d.pop("images", UNSET))

        def _parse_videos(data: object) -> list[WorkflowRunSchemaVideosType0Item] | None | Unset:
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
                    videos_type_0_item = WorkflowRunSchemaVideosType0Item.from_dict(videos_type_0_item_data)

                    videos_type_0.append(videos_type_0_item)

                return videos_type_0
            except:  # noqa: E722
                pass
            return cast(list[WorkflowRunSchemaVideosType0Item] | None | Unset, data)

        videos = _parse_videos(d.pop("videos", UNSET))

        def _parse_audio(data: object) -> list[WorkflowRunSchemaAudioType0Item] | None | Unset:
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
                    audio_type_0_item = WorkflowRunSchemaAudioType0Item.from_dict(audio_type_0_item_data)

                    audio_type_0.append(audio_type_0_item)

                return audio_type_0
            except:  # noqa: E722
                pass
            return cast(list[WorkflowRunSchemaAudioType0Item] | None | Unset, data)

        audio = _parse_audio(d.pop("audio", UNSET))

        def _parse_files(data: object) -> list[WorkflowRunSchemaFilesType0Item] | None | Unset:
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
                    files_type_0_item = WorkflowRunSchemaFilesType0Item.from_dict(files_type_0_item_data)

                    files_type_0.append(files_type_0_item)

                return files_type_0
            except:  # noqa: E722
                pass
            return cast(list[WorkflowRunSchemaFilesType0Item] | None | Unset, data)

        files = _parse_files(d.pop("files", UNSET))

        def _parse_response_audio(data: object) -> None | Unset | WorkflowRunSchemaResponseAudioType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_audio_type_0 = WorkflowRunSchemaResponseAudioType0.from_dict(data)

                return response_audio_type_0
            except:  # noqa: E722
                pass
            return cast(None | Unset | WorkflowRunSchemaResponseAudioType0, data)

        response_audio = _parse_response_audio(d.pop("response_audio", UNSET))

        workflow_run_schema = cls(
            run_id=run_id,
            run_input=run_input,
            events=events,
            workflow_id=workflow_id,
            user_id=user_id,
            content=content,
            content_type=content_type,
            status=status,
            step_results=step_results,
            step_executor_runs=step_executor_runs,
            metrics=metrics,
            created_at=created_at,
            reasoning_content=reasoning_content,
            reasoning_steps=reasoning_steps,
            references=references,
            reasoning_messages=reasoning_messages,
            images=images,
            videos=videos,
            audio=audio,
            files=files,
            response_audio=response_audio,
        )

        workflow_run_schema.additional_properties = d
        return workflow_run_schema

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
