"""Layout engine."""

from collections import defaultdict

from .card_factory import create_device_card
from .device_card import DeviceCard
from .models import DeviceInfo


def create_cards(devices: list[DeviceInfo]) -> list[DeviceCard]:
    """Create cards for one group."""

    domains: dict[str, list[DeviceInfo]] = defaultdict(list)

    for device in devices:

        used = False

        for entity in device.entities:

            if entity.disabled:
                continue

            domains[entity.domain].append(device)
            used = True
            break

        if not used:
            domains["other"].append(device)

    cards: list[DeviceCard] = []

    ORDER = [
        "light",
        "switch",
        "cover",
        "climate",
        "fan",
        "lock",
        "camera",
        "media_player",
        "vacuum",
        "sensor",
        "binary_sensor",
        "update",
        "other",
    ]

    for domain in ORDER:

        if domain not in domains:
            continue

        for device in sorted(
            domains[domain],
            key=lambda d: d.name.lower(),
        ):
            cards.append(
                create_device_card(device)
            )

    return cards