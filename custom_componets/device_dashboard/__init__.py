"""Device Dashboard."""

from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant

from .config import async_load_dashboard_config
from .generator import async_generate_dashboard
from .services import async_register_services

PLATFORMS: list[str] = []


async def async_setup(
    hass: HomeAssistant,
    config,
) -> bool:
    """Set up Device Dashboard."""

    await async_register_services(hass)

    return True


async def _async_options_updated(
    hass: HomeAssistant,
    entry: ConfigEntry,
) -> None:
    """Handle updated options."""

    config = await async_load_dashboard_config(
        hass,
        entry,
    )

    await async_generate_dashboard(
        hass,
        config,
    )


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
) -> bool:
    """Set up config entry."""

    entry.async_on_unload(
        entry.add_update_listener(
            _async_options_updated,
        )
    )

    return True


async def async_unload_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
) -> bool:
    """Unload config entry."""

    return True