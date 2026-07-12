"""View Factory."""

from .dashboard_model import DashboardView
from .layout import create_cards
from .models import GroupInfo


def create_view(
    group: GroupInfo,
    card_style: str,
) -> DashboardView:
    """Create one dashboard view."""

    view = DashboardView(
        title=group.name,
        path=group.name.lower().replace(" ", "_"),
    )

    view.cards.extend(
        create_cards(
            group.devices,
            card_style,
        )
    )

    return view


def create_views(
    groups: list[GroupInfo],
    card_style: str,
) -> list[DashboardView]:
    """Create all views."""

    return [
        create_view(
            group,
            card_style,
        )
        for group in groups
    ]