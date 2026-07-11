"""Recognize known devices."""

from .device_profile import DeviceProfile
from .models import DeviceInfo


def recognize_device(
    device: DeviceInfo,
) -> DeviceProfile:
    """Recognize one device."""

    manufacturer = (
        device.manufacturer or ""
    ).lower()

    profile = DeviceProfile(
        name="generic",
    )

    #
    # Shelly
    #

    if "shelly" in manufacturer:

        profile.name = "shelly"

        profile.supports_control = True
        profile.supports_power = True
        profile.supports_energy = True
        profile.supports_temperature = True

        return profile

    #
    # ESPHome
    #

    if "esphome" in manufacturer:

        profile.name = "esphome"

        profile.supports_control = True

        return profile

    #
    # Philips Hue
    #

    if "philips" in manufacturer:

        profile.name = "hue"

        profile.supports_control = True

        return profile

    #
    # Generic
    #

    return profile