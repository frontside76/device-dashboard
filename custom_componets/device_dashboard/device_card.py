"""Internal dashboard card model."""

from dataclasses import dataclass, field

from .device_profile import DeviceProfile


@dataclass(slots=True)
class DeviceCard:
    """Internal representation of one device."""

    title: str

    profile: DeviceProfile

    card_type: str = "tile"

    primary_entity: str | None = None

    secondary_entities: list[str] = field(default_factory=list)

    sensors: list[str] = field(default_factory=list)

    entities: list[str] = field(default_factory=list)