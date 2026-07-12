"""Data models for Device Dashboard."""

from dataclasses import dataclass, field
from enum import StrEnum


class GroupBy(StrEnum):
    """Grouping options."""

    NONE = "none"
    AREA = "area"
    MANUFACTURER = "manufacturer"
    MODEL = "model"


@dataclass(slots=True)
class EntityInfo:
    """Information about one entity."""

    entity_id: str

    domain: str

    name: str | None

    unique_id: str

    device_class: str | None

    state_class: str | None

    unit_of_measurement: str | None

    entity_category: str | None

    icon: str | None

    hidden: bool

    disabled: bool


@dataclass(slots=True)
class DeviceInfo:
    """Information about one device."""

    id: str

    name: str

    manufacturer: str | None

    model: str | None

    area: str | None

    entities: list[EntityInfo] = field(default_factory=list)


@dataclass(slots=True)
class GroupInfo:
    """One device group."""

    name: str

    devices: list[DeviceInfo] = field(default_factory=list)


@dataclass(slots=True)
class DashboardConfig:
    """Dashboard configuration."""

    group_by: GroupBy = GroupBy.MANUFACTURER

    layout: str = "sections"

    sort_by: str = "name"

    dashboard_type: str = "storage"

    card_style: str = "auto"

    include_hidden: bool = True

    include_updates: bool = True