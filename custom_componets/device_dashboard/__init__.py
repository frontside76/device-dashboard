"""Device Dashboard integration."""

from homeassistant.core import HomeAssistant

from .services import async_register_services


async def async_setup(hass: HomeAssistant, config: dict) -> bool:
    """Set up the Device Dashboard integration."""

    await async_register_services(hass)

    return True