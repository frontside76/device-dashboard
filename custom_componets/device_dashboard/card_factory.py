"""Card Factory."""

from .analyzer import analyze_device
from .device_card import DeviceCard
from .device_recognizer import recognize_device
from .models import DeviceInfo


PRIMARY_DOMAINS = (
    "light",
    "switch",
    "cover",
    "climate",
    "camera",
    "media_player",
    "vacuum",
    "fan",
    "lock",
)


def create_device_card(device: DeviceInfo) -> DeviceCard:
    """Create one internal device card."""

    analysis = analyze_device(device)

    primary = None

    #
    # Primary entity
    #

    for domain in PRIMARY_DOMAINS:

        for entity in device.entities:

            if entity.disabled:
                continue

            if entity.domain != domain:
                continue

            primary = entity.entity_id
            break

        if primary:
            break

    #
    # Collect entities
    #

    sensors: list[str] = []
    secondary_entities: list[str] = []
    entities: list[str] = []

    for entity in device.entities:

        if entity.disabled:
            continue

        entities.append(entity.entity_id)

        if entity.entity_id == primary:
            continue

        if entity.domain in (
            "sensor",
            "binary_sensor",
        ):
            sensors.append(entity.entity_id)
        else:
            secondary_entities.append(entity.entity_id)

    #
    # Create internal card
    #

    card = DeviceCard(
        title=device.name,
        profile=recognize_device(device),
        primary_entity=primary,
        entities=entities,
        sensors=sensors,
        secondary_entities=secondary_entities,
    )

    #
    # Card type
    #

    if analysis.has_climate:
        card.card_type = "thermostat"

    elif analysis.has_camera:
        card.card_type = "camera"

    elif analysis.has_media_player:
        card.card_type = "media"

    elif analysis.has_vacuum:
        card.card_type = "vacuum"

    else:
        card.card_type = "tile"

    return card