"""Internal dashboard card model."""

from dataclasses import dataclass, field

from .device_capabilities import DeviceCapabilities
from .sensor_recognizer import RecognizedSensors


@dataclass(slots=True)
class DeviceCard:
    """Internal representation of one device."""

    title: str

    capabilities: DeviceCapabilities

    card_type: str = "tile"

    primary_entity: str | None = None

    secondary_entities: list[str] = field(default_factory=list)

    sensors: RecognizedSensors = field(
        default_factory=RecognizedSensors
    )

    entities: list[str] = field(default_factory=list)