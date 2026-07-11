"""Services for Device Dashboard."""

import logging

from homeassistant.core import HomeAssistant, ServiceCall

from .generator import async_generate_dashboard

_LOGGER = logging.getLogger(__name__)


async def async_handle_regenerate(call: ServiceCall) -> None:
    """Handle the regenerate service."""

    _LOGGER.warning("Device Dashboard: regenerate requested.")

    await async_generate_dashboard(call.hass)


async def async_register_services(hass: HomeAssistant) -> None:
    """Register services."""

    hass.services.async_register(
        "device_dashboard",
        "regenerate",
        async_handle_regenerate,
    )