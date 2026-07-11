"""Device Dashboard."""

from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant

from .services import async_register_services

PLATFORMS: list[str] = []


async def async_setup(
    hass: HomeAssistant,
    config,
) -> bool:
    """Set up Device Dashboard."""

    await async_register_services(hass)

    return True


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
) -> bool:
    """Set up config entry."""

    return True


async def async_unload_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
) -> bool:
    """Unload config entry."""

    return True