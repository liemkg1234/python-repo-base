from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.chat_config_quick_prompts import ChatConfigQuickPrompts


T = TypeVar("T", bound="ChatConfig")


@_attrs_define
class ChatConfig:
    """Configuration for the Chat page of the AgentOS

    Attributes:
        quick_prompts (ChatConfigQuickPrompts):
    """

    quick_prompts: ChatConfigQuickPrompts
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        quick_prompts = self.quick_prompts.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "quick_prompts": quick_prompts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chat_config_quick_prompts import ChatConfigQuickPrompts

        d = dict(src_dict)
        quick_prompts = ChatConfigQuickPrompts.from_dict(d.pop("quick_prompts"))

        chat_config = cls(
            quick_prompts=quick_prompts,
        )

        chat_config.additional_properties = d
        return chat_config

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
