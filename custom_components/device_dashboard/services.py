"""Services for Device Dashboard."""

from __future__ import annotations

import logging

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, ServiceCall

from .config import async_load_dashboard_config
from .generator import async_generate_dashboard

_LOGGER = logging.getLogger(__name__)


async def async_handle_regenerate(call: ServiceCall) -> None:
    """Regenerate the dashboard."""

    hass = call.hass

    _LOGGER.info("Regenerating Device Dashboard.")

    entries: list[ConfigEntry] = hass.config_entries.async_entries(
        "device_dashboard"
    )

    if not entries:
        _LOGGER.error("No Device Dashboard configuration found.")
        return

    config = await async_load_dashboard_config(
        hass,
        entries[0],
    )

    await async_generate_dashboard(
        hass,
        config,
    )


async def async_register_services(
    hass: HomeAssistant,
) -> None:
    """Register integration services."""

    if hass.services.has_service(
        "device_dashboard",
        "regenerate",
    ):
        return

    hass.services.async_register(
        "device_dashboard",
        "regenerate",
        async_handle_regenerate,
    )