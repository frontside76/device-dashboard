"""Heading card."""

from dataclasses import dataclass


@dataclass(slots=True)
class HeadingCard:
    """Internal heading card."""

    title: str

    icon: str | None = None