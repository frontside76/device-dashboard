"""Dashboard model."""

from dataclasses import dataclass, field


@dataclass(slots=True)
class DashboardCard:
    """One Lovelace card."""

    data: dict


@dataclass(slots=True)
class DashboardView:
    """One Lovelace view."""

    title: str
    path: str
    icon: str = "mdi:devices"

    cards: list[DashboardCard] = field(default_factory=list)


@dataclass(slots=True)
class Dashboard:
    """Complete dashboard."""

    title: str

    views: list[DashboardView] = field(default_factory=list)