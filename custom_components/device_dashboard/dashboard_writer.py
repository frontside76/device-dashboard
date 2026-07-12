"""Dashboard writer."""

from pathlib import Path

import yaml

from .dashboard_model import Dashboard
from .device_card import DeviceCard
from .heading_card import HeadingCard

OUTPUT_FILE = Path("/config/device_dashboard.yaml")


class DashboardWriter:
    """Dashboard writer."""

    async def write_yaml(
        self,
        hass,
        dashboard: Dashboard,
    ) -> None:
        """Write dashboard."""

        data = {
            "title": dashboard.title,
            "views": [],
        }

        for view in dashboard.views:

            cards = []

            for element in view.cards:

                #
                # Heading
                #

                if element.type == "heading":

                    heading: HeadingCard = element.data

                    cards.append(
                        {
                            "type": "heading",
                            "heading": heading.title,
                        }
                    )

                    continue

                #
                # Device
                #

                if element.type != "device":
                    continue

                card: DeviceCard = element.data

                if card.card_type == "entities":

                    cards.append(
                        {
                            "type": "entities",
                            "title": card.title,
                            "entities": card.entities,
                        }
                    )

                    continue

                #
                # Primary card
                #

                if card.primary_entity:

                    if card.card_type == "thermostat":

                        cards.append(
                            {
                                "type": "thermostat",
                                "entity": card.primary_entity,
                            }
                        )

                    elif card.card_type == "camera":

                        cards.append(
                            {
                                "type": "picture-entity",
                                "entity": card.primary_entity,
                                "camera_view": "live",
                                "name": card.title,
                            }
                        )

                    elif card.card_type == "media":

                        cards.append(
                            {
                                "type": "media-control",
                                "entity": card.primary_entity,
                            }
                        )

                    else:

                        cards.append(
                            {
                                "type": "tile",
                                "entity": card.primary_entity,
                                "name": card.title,
                            }
                        )

                #
                # Additional entities
                #

                extra = []

                extra.extend(card.secondary_entities)

                sensors = card.sensors

                if sensors.power:
                    extra.append(sensors.power)

                if sensors.energy:
                    extra.append(sensors.energy)

                if sensors.voltage:
                    extra.append(sensors.voltage)

                if sensors.current:
                    extra.append(sensors.current)

                if sensors.temperature:
                    extra.append(sensors.temperature)

                if sensors.humidity:
                    extra.append(sensors.humidity)

                if sensors.battery:
                    extra.append(sensors.battery)

                if sensors.signal:
                    extra.append(sensors.signal)

                if sensors.firmware:
                    extra.append(sensors.firmware)

                if sensors.update:
                    extra.append(sensors.update)

                if extra:

                    cards.append(
                        {
                            "type": "entities",
                            "title": card.title,
                            "entities": extra,
                        }
                    )

                elif not card.primary_entity:

                    cards.append(
                        {
                            "type": "entities",
                            "title": card.title,
                            "entities": card.entities,
                        }
                    )

            data["views"].append(
                {
                    "title": view.title,
                    "path": view.path,
                    "icon": view.icon,
                    "cards": cards,
                }
            )

        yaml_text = yaml.safe_dump(
            data,
            allow_unicode=True,
            sort_keys=False,
        )

        await hass.async_add_executor_job(
            OUTPUT_FILE.write_text,
            yaml_text,
            "utf-8",
        )