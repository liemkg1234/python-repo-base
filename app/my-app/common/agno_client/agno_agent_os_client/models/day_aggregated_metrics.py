from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

if TYPE_CHECKING:
    from ..models.day_aggregated_metrics_model_metrics_item import \
        DayAggregatedMetricsModelMetricsItem
    from ..models.day_aggregated_metrics_token_metrics import \
        DayAggregatedMetricsTokenMetrics


T = TypeVar("T", bound="DayAggregatedMetrics")


@_attrs_define
class DayAggregatedMetrics:
    """Aggregated metrics for a given day

    Attributes:
        id (str): Unique identifier for the metrics record
        agent_runs_count (int): Total number of agent runs
        agent_sessions_count (int): Total number of agent sessions
        team_runs_count (int): Total number of team runs
        team_sessions_count (int): Total number of team sessions
        workflow_runs_count (int): Total number of workflow runs
        workflow_sessions_count (int): Total number of workflow sessions
        users_count (int): Total number of unique users
        token_metrics (DayAggregatedMetricsTokenMetrics): Token usage metrics (input, output, cached, etc.)
        model_metrics (list[DayAggregatedMetricsModelMetricsItem]): Metrics grouped by model (model_id, provider, count)
        date (datetime.datetime): Date for which these metrics are aggregated
        created_at (int): Unix timestamp when metrics were created
        updated_at (int): Unix timestamp when metrics were last updated
    """

    id: str
    agent_runs_count: int
    agent_sessions_count: int
    team_runs_count: int
    team_sessions_count: int
    workflow_runs_count: int
    workflow_sessions_count: int
    users_count: int
    token_metrics: DayAggregatedMetricsTokenMetrics
    model_metrics: list[DayAggregatedMetricsModelMetricsItem]
    date: datetime.datetime
    created_at: int
    updated_at: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        agent_runs_count = self.agent_runs_count

        agent_sessions_count = self.agent_sessions_count

        team_runs_count = self.team_runs_count

        team_sessions_count = self.team_sessions_count

        workflow_runs_count = self.workflow_runs_count

        workflow_sessions_count = self.workflow_sessions_count

        users_count = self.users_count

        token_metrics = self.token_metrics.to_dict()

        model_metrics = []
        for model_metrics_item_data in self.model_metrics:
            model_metrics_item = model_metrics_item_data.to_dict()
            model_metrics.append(model_metrics_item)

        date = self.date.isoformat()

        created_at = self.created_at

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "agent_runs_count": agent_runs_count,
                "agent_sessions_count": agent_sessions_count,
                "team_runs_count": team_runs_count,
                "team_sessions_count": team_sessions_count,
                "workflow_runs_count": workflow_runs_count,
                "workflow_sessions_count": workflow_sessions_count,
                "users_count": users_count,
                "token_metrics": token_metrics,
                "model_metrics": model_metrics,
                "date": date,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.day_aggregated_metrics_model_metrics_item import \
            DayAggregatedMetricsModelMetricsItem
        from ..models.day_aggregated_metrics_token_metrics import \
            DayAggregatedMetricsTokenMetrics

        d = dict(src_dict)
        id = d.pop("id")

        agent_runs_count = d.pop("agent_runs_count")

        agent_sessions_count = d.pop("agent_sessions_count")

        team_runs_count = d.pop("team_runs_count")

        team_sessions_count = d.pop("team_sessions_count")

        workflow_runs_count = d.pop("workflow_runs_count")

        workflow_sessions_count = d.pop("workflow_sessions_count")

        users_count = d.pop("users_count")

        token_metrics = DayAggregatedMetricsTokenMetrics.from_dict(d.pop("token_metrics"))

        model_metrics = []
        _model_metrics = d.pop("model_metrics")
        for model_metrics_item_data in _model_metrics:
            model_metrics_item = DayAggregatedMetricsModelMetricsItem.from_dict(model_metrics_item_data)

            model_metrics.append(model_metrics_item)

        date = isoparse(d.pop("date"))

        created_at = d.pop("created_at")

        updated_at = d.pop("updated_at")

        day_aggregated_metrics = cls(
            id=id,
            agent_runs_count=agent_runs_count,
            agent_sessions_count=agent_sessions_count,
            team_runs_count=team_runs_count,
            team_sessions_count=team_sessions_count,
            workflow_runs_count=workflow_runs_count,
            workflow_sessions_count=workflow_sessions_count,
            users_count=users_count,
            token_metrics=token_metrics,
            model_metrics=model_metrics,
            date=date,
            created_at=created_at,
            updated_at=updated_at,
        )

        day_aggregated_metrics.additional_properties = d
        return day_aggregated_metrics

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
