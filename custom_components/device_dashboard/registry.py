"""Registry access for Device Dashboard."""

from homeassistant.helpers import area_registry as ar
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers import entity_registry as er

from .models import DashboardConfig, DeviceInfo, EntityInfo


async def load_registry(
    hass,
    config: DashboardConfig,
) -> list[DeviceInfo]:
    """Load all devices."""

    device_registry = dr.async_get(hass)
    entity_registry = er.async_get(hass)
    area_registry = ar.async_get(hass)

    devices: list[DeviceInfo] = []

    for device in device_registry.devices.values():

        area_name = None

        if device.area_id:
            area = area_registry.async_get_area(device.area_id)
            if area:
                area_name = area.name

        device_info = DeviceInfo(
            id=device.id,
            name=device.name_by_user or device.name or "Unknown Device",
            manufacturer=device.manufacturer,
            model=device.model,
            area=area_name,
        )

        for entity in entity_registry.entities.values():

            if entity.device_id != device.id:
                continue

            if (
                entity.hidden_by is not None
                and not config.include_hidden
            ):
                continue

            if (
                entity.domain == "update"
                and not config.include_updates
            ):
                continue

            #
            # Runtime state
            #

            state = hass.states.get(entity.entity_id)

            attributes = {}

            if state:
                attributes = state.attributes

            entity_info = EntityInfo(
                entity_id=entity.entity_id,
                domain=entity.domain,
                name=entity.original_name,
                unique_id=entity.unique_id,
                device_class=(
                    str(attributes.get("device_class"))
                    if attributes.get("device_class")
                    else (
                        str(entity.device_class)
                        if entity.device_class
                        else None
                    )
                ),
                state_class=(
                    str(attributes.get("state_class"))
                    if attributes.get("state_class")
                    else None
                ),
                unit_of_measurement=attributes.get(
                    "unit_of_measurement"
                ),
                entity_category=(
                    str(entity.entity_category)
                    if entity.entity_category
                    else None
                ),
                icon=attributes.get("icon"),
                hidden=entity.hidden_by is not None,
                disabled=entity.disabled_by is not None,
            )

            device_info.entities.append(entity_info)

        if device_info.entities:
            devices.append(device_info)

    return devices