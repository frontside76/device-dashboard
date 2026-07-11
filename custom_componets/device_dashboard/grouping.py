"""Grouping functions for Device Dashboard."""

from collections import defaultdict

from .models import DeviceInfo, GroupBy, GroupInfo


def group_devices(
    devices: list[DeviceInfo],
    group_by: GroupBy,
) -> list[GroupInfo]:
    """Group devices."""

    grouped: dict[str, list[DeviceInfo]] = defaultdict(list)

    for device in devices:

        match group_by:

            case GroupBy.NONE:
                key = "Devices"

            case GroupBy.AREA:
                key = device.area or "Unassigned"

            case GroupBy.MANUFACTURER:
                key = device.manufacturer or "Unknown"

            case GroupBy.MODEL:
                key = device.model or "Unknown"

            case _:
                key = "Devices"

        grouped[key].append(device)

    result: list[GroupInfo] = []

    for name in sorted(grouped):

        result.append(
            GroupInfo(
                name=name,
                devices=sorted(
                    grouped[name],
                    key=lambda d: d.name.lower(),
                ),
            )
        )

    return result