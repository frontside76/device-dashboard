"""Configuration handling."""

from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant

from .const import (
    CONF_CARD_STYLE,
    CONF_DASHBOARD_TYPE,
    CONF_GROUP_BY,
    CONF_INCLUDE_HIDDEN,
    CONF_INCLUDE_UPDATES,
    CONF_LAYOUT,
    CONF_SORT_BY,
    DEFAULT_CARD_STYLE,
    DEFAULT_DASHBOARD_TYPE,
    DEFAULT_GROUP_BY,
    DEFAULT_INCLUDE_HIDDEN,
    DEFAULT_INCLUDE_UPDATES,
    DEFAULT_LAYOUT,
    DEFAULT_SORT_BY,
    DOMAIN,
)
from .models import DashboardConfig, GroupBy


def load_dashboard_config(
    entry: ConfigEntry | None,
) -> DashboardConfig:
    """Create a DashboardConfig from a ConfigEntry."""

    if entry is None:
        return DashboardConfig()

    data = dict(entry.data)
    data.update(entry.options)

    return DashboardConfig(
        group_by=GroupBy(
            data.get(
                CONF_GROUP_BY,
                DEFAULT_GROUP_BY,
            )
        ),
        layout=data.get(
            CONF_LAYOUT,
            DEFAULT_LAYOUT,
        ),
        sort_by=data.get(
            CONF_SORT_BY,
            DEFAULT_SORT_BY,
        ),
        dashboard_type=data.get(
            CONF_DASHBOARD_TYPE,
            DEFAULT_DASHBOARD_TYPE,
        ),
        card_style=data.get(
            CONF_CARD_STYLE,
            DEFAULT_CARD_STYLE,
        ),
        include_hidden=data.get(
            CONF_INCLUDE_HIDDEN,
            DEFAULT_INCLUDE_HIDDEN,
        ),
        include_updates=data.get(
            CONF_INCLUDE_UPDATES,
            DEFAULT_INCLUDE_UPDATES,
        ),
    )


async def async_load_dashboard_config(
    hass: HomeAssistant,
    entry: ConfigEntry | None = None,
) -> DashboardConfig:
    """Load the active dashboard configuration."""

    if entry is None:
        entries = hass.config_entries.async_entries(DOMAIN)

        if not entries:
            return DashboardConfig()

        entry = entries[0]

    return load_dashboard_config(entry)