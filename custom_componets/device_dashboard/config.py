"""Configuration handling."""

from homeassistant.config_entries import ConfigEntry

from .const import (
    CONF_CARD_STYLE,
    CONF_DASHBOARD_TYPE,
    CONF_GROUP_BY,
    CONF_LAYOUT,
    CONF_SORT_BY,
    DEFAULT_CARD_STYLE,
    DEFAULT_DASHBOARD_TYPE,
    DEFAULT_GROUP_BY,
    DEFAULT_LAYOUT,
    DEFAULT_SORT_BY,
)
from .models import DashboardConfig, GroupBy


def load_dashboard_config(
    entry: ConfigEntry | None,
) -> DashboardConfig:
    """Load dashboard configuration."""

    if entry is None:

        return DashboardConfig()

    data = entry.data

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
    )