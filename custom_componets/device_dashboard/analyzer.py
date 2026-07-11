"""Device analyzer."""

from dataclasses import dataclass

from .models import DeviceInfo


@dataclass(slots=True)
class DeviceAnalysis:
    """Analysis of one device."""

    primary_domain: str | None

    has_light: bool = False
    has_switch: bool = False
    has_cover: bool = False
    has_climate: bool = False
    has_camera: bool = False
    has_media_player: bool = False
    has_vacuum: bool = False

    sensors: list[str] | None = None


def analyze_device(
    device: DeviceInfo,
) -> DeviceAnalysis:
    """Analyze one device."""

    domains = {
        entity.domain
        for entity in device.entities
        if not entity.disabled
    }

    sensors = [
        entity.entity_id
        for entity in device.entities
        if entity.domain in (
            "sensor",
            "binary_sensor",
        )
        and not entity.disabled
    ]

    primary = None

    for domain in (
        "light",
        "switch",
        "cover",
        "climate",
        "camera",
        "media_player",
        "vacuum",
    ):
        if domain in domains:
            primary = domain
            break

    return DeviceAnalysis(
        primary_domain=primary,
        has_light="light" in domains,
        has_switch="switch" in domains,
        has_cover="cover" in domains,
        has_climate="climate" in domains,
        has_camera="camera" in domains,
        has_media_player="media_player" in domains,
        has_vacuum="vacuum" in domains,
        sensors=sensors,
    )