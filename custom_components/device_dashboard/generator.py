"""Dashboard generator."""

from __future__ import annotations

import logging

from .dashboard_builder import DashboardBuilder
from .dashboard_writer import DashboardWriter
from .models import DashboardConfig

_LOGGER = logging.getLogger(__name__)


async def async_generate_dashboard(
    hass,
    config: DashboardConfig,
) -> None:
    """Generate dashboard."""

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

    await writer.write_dashboard(
        hass,
        dashboard,
        config.layout,
        config.dashboard_type,
    )

    _LOGGER.info("Dashboard generated.")