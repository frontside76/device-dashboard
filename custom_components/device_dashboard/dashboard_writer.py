"""Dashboard writer."""

from pathlib import Path

import yaml

from homeassistant.components import frontend
from homeassistant.components.frontend import async_panel_exists
from homeassistant.components.lovelace import dashboard as lovelace_dashboard
from homeassistant.components.lovelace.const import (
    CONF_ICON,
    CONF_REQUIRE_ADMIN,
    CONF_SHOW_IN_SIDEBAR,
    CONF_TITLE,
    CONF_URL_PATH,
    LOVELACE_DATA,
    MODE_STORAGE,
)

from .const import DASHBOARD_URL_PATH, DEFAULT_NAME
from .dashboard_model import Dashboard
from .device_card import DeviceCard
from .heading_card import HeadingCard

OUTPUT_FILE = Path("/config/device_dashboard.yaml")


class DashboardWriter:
    """Dashboard writer."""

    async def write_dashboard(
        self,
        hass,
        dashboard: Dashboard,
        layout: str,
        dashboard_type: str,
    ) -> None:
        """Write dashboard."""

        data = {
            "title": dashboard.title,
            "views": [],
        }

        for view in dashboard.views:

            cards = []
            sections = []
            current_cards = cards

            for element in view.cards:

                #
                # Heading
                #

                if element.type == "heading":

                    heading: HeadingCard = element.data

                    heading_card = {
                        "type": "heading",
                        "heading": heading.title,
                    }

                    if layout == "sections":
                        current_cards = []
                        sections.append(
                            {
                                "type": "grid",
                                "cards": current_cards,
                            }
                        )

                    current_cards.append(heading_card)

                    continue

                #
                # Device
                #

                if element.type != "device":
                    continue

                card: DeviceCard = element.data

                if card.card_type == "entities":

                    if card.entities:
                        current_cards.append(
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

                        current_cards.append(
                            {
                                "type": "thermostat",
                                "entity": card.primary_entity,
                            }
                        )

                    elif card.card_type == "camera":

                        current_cards.append(
                            {
                                "type": "picture-entity",
                                "entity": card.primary_entity,
                                "camera_view": "live",
                                "name": card.title,
                            }
                        )

                    elif card.card_type == "media":

                        current_cards.append(
                            {
                                "type": "media-control",
                                "entity": card.primary_entity,
                            }
                        )

                    else:

                        current_cards.append(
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

                extra = list(dict.fromkeys(extra))

                if extra:

                    current_cards.append(
                        {
                            "type": "entities",
                            "title": card.title,
                            "entities": extra,
                        }
                    )

                elif not card.primary_entity and card.entities:

                    current_cards.append(
                        {
                            "type": "entities",
                            "title": card.title,
                            "entities": card.entities,
                        }
                    )

            view_data = {
                "title": view.title,
                "path": view.path,
                "icon": view.icon,
            }

            if layout == "sections":
                view_data["type"] = "sections"
                view_data["sections"] = sections

            else:
                view_data["type"] = "masonry"
                view_data["cards"] = cards

            data["views"].append(view_data)

        if dashboard_type == "storage":
            await self._write_storage_dashboard(
                hass,
                data,
            )

            return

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

    async def _write_storage_dashboard(
        self,
        hass,
        data,
    ) -> None:
        """Create or update the managed storage dashboard."""

        dashboards = lovelace_dashboard.DashboardsCollection(hass)

        await dashboards.async_load()

        dashboard_item = next(
            (
                item
                for item in dashboards.async_items()
                if item[CONF_URL_PATH] == DASHBOARD_URL_PATH
            ),
            None,
        )

        if dashboard_item is None:
            dashboard_item = await dashboards.async_create_item(
                {
                    CONF_TITLE: DEFAULT_NAME,
                    CONF_ICON: "mdi:devices",
                    CONF_SHOW_IN_SIDEBAR: True,
                    CONF_REQUIRE_ADMIN: False,
                    CONF_URL_PATH: DASHBOARD_URL_PATH,
                }
            )

        lovelace_data = hass.data[LOVELACE_DATA]

        storage_dashboard = lovelace_data.dashboards.get(
            DASHBOARD_URL_PATH
        )

        if storage_dashboard is None:
            storage_dashboard = lovelace_dashboard.LovelaceStorage(
                hass,
                dashboard_item,
            )

            lovelace_data.dashboards[DASHBOARD_URL_PATH] = (
                storage_dashboard
            )

        await storage_dashboard.async_save(data)

        frontend.async_register_built_in_panel(
            hass,
            "lovelace",
            frontend_url_path=DASHBOARD_URL_PATH,
            require_admin=False,
            show_in_sidebar=True,
            sidebar_title=DEFAULT_NAME,
            sidebar_icon="mdi:devices",
            config={
                "mode": MODE_STORAGE,
            },
            update=async_panel_exists(
                hass,
                DASHBOARD_URL_PATH,
            ),
        )