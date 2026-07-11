"""Device profiles."""

from dataclasses import dataclass


@dataclass(slots=True)
class DeviceProfile:
    """Recognized device profile."""

    name: str

    supports_control: bool = False

    supports_power: bool = False

    supports_energy: bool = False

    supports_temperature: bool = False

    supports_humidity: bool = False

    supports_battery: bool = False

    supports_signal: bool = False