"""Dashboard Builder."""

from .dashboard_model import Dashboard
from .grouping import group_devices
from .models import DashboardConfig
from .registry import load_registry
from .view_factory import create_views


class DashboardBuilder:
    """Dashboard builder."""

    def __init__(
        self,
        hass,
        config: DashboardConfig,
    ) -> None:
        self._hass = hass
        self._config = config

    async def build(self) -> Dashboard:
        """Build dashboard."""

        devices = await load_registry(
            self._hass,
            self._config,
        )

        groups = group_devices(
            devices,
            self._config.group_by,
            self._config.sort_by,
        )

        dashboard = Dashboard(
            title="Device Dashboard",
        )

        dashboard.views.extend(
            create_views(
                groups,
                self._config.card_style,
            )
        )

        return dashboard