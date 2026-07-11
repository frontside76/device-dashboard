"""Device capability detection."""

from dataclasses import dataclass

from .models import DeviceInfo


@dataclass(slots=True)
class DeviceCapabilities:
    """Capabilities of one device."""

    #
    # Control
    #

    can_switch: bool = False
    can_dim: bool = False
    can_rgb: bool = False
    can_color_temp: bool = False

    can_cover: bool = False
    can_lock: bool = False
    can_fan: bool = False
    can_climate: bool = False
    can_camera: bool = False
    can_media: bool = False
    can_vacuum: bool = False

    #
    # Sensors
    #

    has_power: bool = False
    has_energy: bool = False
    has_voltage: bool = False
    has_current: bool = False

    has_temperature: bool = False
    has_humidity: bool = False

    has_battery: bool = False

    has_signal: bool = False

    has_update: bool = False


def detect_capabilities(
    device: DeviceInfo,
) -> DeviceCapabilities:
    """Detect device capabilities."""

    caps = DeviceCapabilities()

    for entity in device.entities:

        if entity.disabled:
            continue

        #
        # Domains
        #

        if entity.domain == "switch":
            caps.can_switch = True

        elif entity.domain == "light":
            caps.can_switch = True
            caps.can_dim = True

        elif entity.domain == "cover":
            caps.can_cover = True

        elif entity.domain == "lock":
            caps.can_lock = True

        elif entity.domain == "fan":
            caps.can_fan = True

        elif entity.domain == "camera":
            caps.can_camera = True

        elif entity.domain == "climate":
            caps.can_climate = True

        elif entity.domain == "media_player":
            caps.can_media = True

        elif entity.domain == "vacuum":
            caps.can_vacuum = True

        elif entity.domain == "update":
            caps.has_update = True

        #
        # Device classes
        #

        match entity.device_class:

            case "power":
                caps.has_power = True

            case "energy":
                caps.has_energy = True

            case "voltage":
                caps.has_voltage = True

            case "current":
                caps.has_current = True

            case "temperature":
                caps.has_temperature = True

            case "humidity":
                caps.has_humidity = True

            case "battery":
                caps.has_battery = True

    return caps