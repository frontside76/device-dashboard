"""View Factory."""

from .dashboard_model import DashboardCard, DashboardView
from .layout import create_cards
from .models import GroupInfo


def create_view(group: GroupInfo) -> DashboardView:
    """Create one dashboard view."""

    view = DashboardView(
        title=group.name,
        path=group.name.lower().replace(" ", "_"),
    )

    for card in create_cards(group.devices):
        view.cards.append(
            DashboardCard(card)
        )

    return view


def create_views(
    groups: list[GroupInfo],
) -> list[DashboardView]:
    """Create all views."""

    return [
        create_view(group)
        for group in groups
    ]