"""Models."""

from dataclasses import dataclass, field
from enum import Enum


class GroupBy(str, Enum):
    """Grouping options."""

    NONE = "none"
    AREA = "area"
    MANUFACTURER = "manufacturer"
    MODEL = "model"


@dataclass(slots=True)
class EntityInfo:
    """One entity."""

    entity_id: str
    domain: str

    name: str |None

    unique_id: str | None

    device_class: str | None

    state_class: str | None

    unit_of_measurement: str | None

    entity_category: str | None

    icon: str | None

    hidden: bool

    disabled: bool


@dataclass(slots=True)
class DeviceInfo:
    """One Home Assistant device."""

    id: str

    name: str

    manufacturer: str | None

    model: str | None

    area: str | None

    entities: list[EntityInfo] = field(default_factory=list)


@dataclass(slots=True)
class GroupInfo:
    """One group."""

    name: str

    devices: list[DeviceInfo] = field(default_factory=list)


@dataclass(slots=True)
class DashboardConfig:
    """Dashboard configuration."""

    group_by: GroupBy = GroupBy.MANUFACTURER