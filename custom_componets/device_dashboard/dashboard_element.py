"""Dashboard elements."""

from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class DashboardElement:
    """Base class for all dashboard elements."""

    type: str

    data: Any