"""Services for Device Dashboard."""

import logging

from homeassistant.core import HomeAssistant, ServiceCall

from .generator import async_generate_dashboard

_LOGGER = logging.getLogger(__name__)


async def async_handle_regenerate(call: ServiceCall) -> None:
    """Regenerate the dashboard."""

    _LOGGER.info("Regenerating Device Dashboard.")

    await async_generate_dashboard(call.hass)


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