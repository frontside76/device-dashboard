"""Dashboard generator."""

import logging

from homeassistant.config_entries import ConfigEntry

from .config import load_dashboard_config
from .dashboard_builder import DashboardBuilder
from .dashboard_writer import DashboardWriter

_LOGGER = logging.getLogger(__name__)


async def async_generate_dashboard(
    hass,
    entry: ConfigEntry | None = None,
) -> None:
    """Generate dashboard."""

    #
    # Load configuration
    #

    config = load_dashboard_config(entry)

    #
    # Build dashboard
    #

    builder = DashboardBuilder(
        hass,
        config,
    )

    dashboard = await builder.build()

    #
    # Write dashboard
    #

    writer = DashboardWriter()

    await writer.write_yaml(
        hass,
        dashboard,
    )

    _LOGGER.info("Dashboard generated.")