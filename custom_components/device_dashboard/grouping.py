"""Grouping functions for Device Dashboard."""

from collections import defaultdict

from .models import DeviceInfo, GroupBy, GroupInfo


def _device_sort_key(
    device: DeviceInfo,
    sort_by: str,
) -> tuple[str, str]:
    """Return the configured sort key for one device."""

    if sort_by == "domain":
        domain = next(
            (
                entity.domain
                for entity in device.entities
                if not entity.disabled
            ),
            "",
        )

        return (
            domain,
            device.name.lower(),
        )

    return (
        device.name.lower(),
        "",
    )


def group_devices(
    devices: list[DeviceInfo],
    group_by: GroupBy,
    sort_by: str,
) -> list[GroupInfo]:
    """Group and sort devices."""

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
                    key=lambda device: _device_sort_key(
                        device,
                        sort_by,
                    ),
                ),
            )
        )

    return result