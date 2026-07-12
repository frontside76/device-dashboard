"""Config flow."""

from __future__ import annotations

import voluptuous as vol

from homeassistant import config_entries

from .const import (
    CONF_CARD_STYLE,
    CONF_DASHBOARD_TYPE,
    CONF_GROUP_BY,
    CONF_INCLUDE_HIDDEN,
    CONF_INCLUDE_UPDATES,
    CONF_LAYOUT,
    CONF_SORT_BY,
    DEFAULT_CARD_STYLE,
    DEFAULT_DASHBOARD_TYPE,
    DEFAULT_GROUP_BY,
    DEFAULT_INCLUDE_HIDDEN,
    DEFAULT_INCLUDE_UPDATES,
    DEFAULT_LAYOUT,
    DEFAULT_NAME,
    DEFAULT_SORT_BY,
    DOMAIN,
)


def build_schema(defaults: dict) -> vol.Schema:
    """Build configuration schema."""

    return vol.Schema(
        {
            vol.Required(
                CONF_GROUP_BY,
                default=defaults.get(CONF_GROUP_BY, DEFAULT_GROUP_BY),
            ): vol.In(
                [
                    "none",
                    "manufacturer",
                    "area",
                    "model",
                ]
            ),
            vol.Required(
                CONF_SORT_BY,
                default=defaults.get(CONF_SORT_BY, DEFAULT_SORT_BY),
            ): vol.In(
                [
                    "name",
                    "domain",
                ]
            ),
            vol.Required(
                CONF_LAYOUT,
                default=defaults.get(CONF_LAYOUT, DEFAULT_LAYOUT),
            ): vol.In(
                [
                    "sections",
                    "masonry",
                ]
            ),
            vol.Required(
                CONF_DASHBOARD_TYPE,
                default=defaults.get(
                    CONF_DASHBOARD_TYPE,
                    DEFAULT_DASHBOARD_TYPE,
                ),
            ): vol.In(
                [
                    "storage",
                    "yaml",
                ]
            ),
            vol.Required(
                CONF_CARD_STYLE,
                default=defaults.get(
                    CONF_CARD_STYLE,
                    DEFAULT_CARD_STYLE,
                ),
            ): vol.In(
                [
                    "auto",
                    "tile",
                    "entities",
                ]
            ),
            vol.Optional(
                CONF_INCLUDE_HIDDEN,
                default=defaults.get(
                    CONF_INCLUDE_HIDDEN,
                    DEFAULT_INCLUDE_HIDDEN,
                ),
            ): bool,
            vol.Optional(
                CONF_INCLUDE_UPDATES,
                default=defaults.get(
                    CONF_INCLUDE_UPDATES,
                    DEFAULT_INCLUDE_UPDATES,
                ),
            ): bool,
        }
    )


class DeviceDashboardConfigFlow(
    config_entries.ConfigFlow,
    domain=DOMAIN,
):
    """Device Dashboard config flow."""

    VERSION = 1

    @staticmethod
    def async_get_options_flow(config_entry):
        """Return options flow."""

        return DeviceDashboardOptionsFlow(config_entry)

    async def async_step_user(self, user_input=None):
        """Handle initial setup."""

        if user_input is not None:
            return self.async_create_entry(
                title=DEFAULT_NAME,
                data=user_input,
            )

        return self.async_show_form(
            step_id="user",
            data_schema=build_schema({}),
        )


class DeviceDashboardOptionsFlow(
    config_entries.OptionsFlow,
):
    """Device Dashboard options."""

    def __init__(self, config_entry):
        """Initialize options flow."""

        self._config_entry = config_entry

    async def async_step_init(self, user_input=None):
        """Manage options."""

        if user_input is not None:
            return self.async_create_entry(
                title="",
                data=user_input,
            )

        defaults = dict(self._config_entry.data)
        defaults.update(self._config_entry.options)

        return self.async_show_form(
            step_id="init",
            data_schema=build_schema(defaults),
        )