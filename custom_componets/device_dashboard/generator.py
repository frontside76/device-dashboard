"""Dashboard generator."""

import logging

from .dashboard_builder import DashboardBuilder
from .dashboard_writer import DashboardWriter
from .models import DashboardConfig, GroupBy

_LOGGER = logging.getLogger(__name__)


async def async_generate_dashboard(hass):
    """Generate dashboard."""

    config = DashboardConfig(
        group_by=GroupBy.MANUFACTURER,
    )

    builder = DashboardBuilder(
        hass,
        config,
    )

    dashboard = await builder.build()

    writer = DashboardWriter()

    await writer.write_yaml(
        hass,
        dashboard,
    )

    _LOGGER.warning(
        "Dashboard written (%s views)",
        len(dashboard.views),
    )