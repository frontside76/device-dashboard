"""Sensor recognition."""

from dataclasses import dataclass

from .models import DeviceInfo, EntityInfo


@dataclass(slots=True)
class RecognizedSensors:
    """Recognized sensors of one device."""

    power: str | None = None
    energy: str | None = None

    voltage: str | None = None
    current: str | None = None

    temperature: str | None = None
    humidity: str | None = None

    battery: str | None = None

    signal: str | None = None

    firmware: str | None = None

    update: str | None = None


def _text(entity: EntityInfo) -> str:
    """Return searchable text."""

    return " ".join(
        filter(
            None,
            (
                entity.entity_id,
                entity.unique_id,
                entity.name,
                entity.device_class,
                entity.state_class,
                entity.unit_of_measurement,
            ),
        )
    ).lower()


def recognize_sensors(
    device: DeviceInfo,
) -> RecognizedSensors:
    """Recognize sensors."""

    result = RecognizedSensors()

    for entity in device.entities:

        if entity.disabled:
            continue

        text = _text(entity)

        device_class = entity.device_class or ""
        unit = entity.unit_of_measurement or ""

        #
        # Power
        #

        if (
            result.power is None
            and (
                device_class == "power"
                or unit == "W"
                or "power" in text
            )
        ):
            result.power = entity.entity_id
            continue

        #
        # Energy
        #

        if (
            result.energy is None
            and (
                device_class == "energy"
                or "kwh" in unit.lower()
                or "energy" in text
            )
        ):
            result.energy = entity.entity_id
            continue

        #
        # Voltage
        #

        if (
            result.voltage is None
            and (
                device_class == "voltage"
                or unit == "V"
                or "voltage" in text
            )
        ):
            result.voltage = entity.entity_id
            continue

        #
        # Current
        #

        if (
            result.current is None
            and (
                device_class == "current"
                or unit == "A"
                or "current" in text
            )
        ):
            result.current = entity.entity_id
            continue

        #
        # Temperature
        #

        if (
            result.temperature is None
            and (
                device_class == "temperature"
                or "°c" in unit.lower()
                or "temperature" in text
            )
        ):
            result.temperature = entity.entity_id
            continue

        #
        # Humidity
        #

        if (
            result.humidity is None
            and (
                device_class == "humidity"
                or unit == "%"
                or "humidity" in text
            )
        ):
            result.humidity = entity.entity_id
            continue

        #
        # Battery
        #

        if (
            result.battery is None
            and (
                device_class == "battery"
                or "battery" in text
            )
        ):
            result.battery = entity.entity_id
            continue

        #
        # Signal
        #

        if (
            result.signal is None
            and (
                "rssi" in text
                or "signal" in text
                or "linkquality" in text
                or "lqi" in text
            )
        ):
            result.signal = entity.entity_id
            continue

        #
        # Firmware
        #

        if (
            result.firmware is None
            and (
                "firmware" in text
                or entity.entity_category == "diagnostic"
            )
        ):
            result.firmware = entity.entity_id
            continue

        #
        # Update entity
        #

        if (
            result.update is None
            and entity.domain == "update"
        ):
            result.update = entity.entity_id

    return result