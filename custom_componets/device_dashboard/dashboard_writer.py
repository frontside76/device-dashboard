"""Dashboard writer."""

from pathlib import Path

import yaml

from .dashboard_model import Dashboard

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

            for wrapper in view.cards:

                card = wrapper.data

                #
                # Main card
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

                recognized = card.sensors

                if recognized.power:
                    extra.append(recognized.power)

                if recognized.energy:
                    extra.append(recognized.energy)

                if recognized.voltage:
                    extra.append(recognized.voltage)

                if recognized.current:
                    extra.append(recognized.current)

                if recognized.temperature:
                    extra.append(recognized.temperature)

                if recognized.humidity:
                    extra.append(recognized.humidity)

                if recognized.battery:
                    extra.append(recognized.battery)

                if recognized.signal:
                    extra.append(recognized.signal)

                if recognized.firmware:
                    extra.append(recognized.firmware)

                if recognized.update:
                    extra.append(recognized.update)

                #
                # Entities card
                #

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