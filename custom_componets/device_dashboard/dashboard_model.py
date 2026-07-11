"""Dashboard model."""

from dataclasses import dataclass, field

from .dashboard_element import DashboardElement


@dataclass(slots=True)
class DashboardView:
    """One Lovelace view."""

    title: str
    path: str
    icon: str = "mdi:devices"

    cards: list[DashboardElement] = field(default_factory=list)


@dataclass(slots=True)
class Dashboard:
    """Complete dashboard."""

    title: str

    views: list[DashboardView] = field(default_factory=list)