"""Layout engine."""

from collections import defaultdict

from .card_factory import create_device_card
from .dashboard_element import DashboardElement
from .device_card import DeviceCard
from .heading_card import HeadingCard
from .models import DeviceInfo


DOMAIN_ORDER = (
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
)


DOMAIN_NAMES = {
    "light": "Lichter",
    "switch": "Schalter",
    "cover": "Rollläden",
    "climate": "Klima",
    "fan": "Ventilatoren",
    "lock": "Schlösser",
    "camera": "Kameras",
    "media_player": "Media",
    "vacuum": "Staubsauger",
    "sensor": "Sensoren",
    "binary_sensor": "Binärsensoren",
    "update": "Updates",
    "other": "Weitere Geräte",
}


def create_cards(
    devices: list[DeviceInfo],
    card_style: str,
) -> list[DashboardElement]:
    """Create dashboard elements."""

    domains: dict[str, list[DeviceInfo]] = defaultdict(list)

    for device in devices:

        domain = "other"

        for entity in device.entities:

            if entity.disabled:
                continue

            domain = entity.domain
            break

        domains[domain].append(device)

    elements: list[DashboardElement] = []

    for domain in DOMAIN_ORDER:

        if domain not in domains:
            continue

        #
        # Heading
        #

        elements.append(
            DashboardElement(
                type="heading",
                data=HeadingCard(
                    title=DOMAIN_NAMES.get(domain, domain.title())
                ),
            )
        )

        #
        # Devices
        #

        for device in sorted(
            domains[domain],
            key=lambda d: d.name.lower(),
        ):

            elements.append(
                DashboardElement(
                    type="device",
                    data=create_device_card(
                        device,
                        card_style,
                    ),
                )
            )

    return elements