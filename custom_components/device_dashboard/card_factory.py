"""Card Factory."""

from .analyzer import analyze_device
from .device_capabilities import detect_capabilities
from .device_card import DeviceCard
from .models import DeviceInfo
from .sensor_recognizer import recognize_sensors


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


def create_device_card(
    device: DeviceInfo,
    card_style: str,
) -> DeviceCard:
    """Create one internal device card."""

    analysis = analyze_device(device)

    capabilities = detect_capabilities(device)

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
    # Remaining entities
    #

    secondary_entities = []
    entities = []

    for entity in device.entities:

        if entity.disabled:
            continue

        entities.append(entity.entity_id)

        if entity.entity_id == primary:
            continue

        if entity.domain not in (
            "sensor",
            "binary_sensor",
            "update",
        ):
            secondary_entities.append(entity.entity_id)

    #
    # Create internal card
    #

    card = DeviceCard(
        title=device.name,
        capabilities=capabilities,
        primary_entity=primary,
        secondary_entities=secondary_entities,
        sensors=recognize_sensors(device),
        entities=entities,
    )

    #
    # Card type
    #

    if card_style == "entities":
        card.card_type = "entities"

    elif card_style == "tile":
        card.card_type = "tile"

    elif capabilities.can_climate:
        card.card_type = "thermostat"

    elif capabilities.can_camera:
        card.card_type = "camera"

    elif capabilities.can_media:
        card.card_type = "media"

    elif capabilities.can_vacuum:
        card.card_type = "vacuum"

    else:
        card.card_type = "tile"

    return card