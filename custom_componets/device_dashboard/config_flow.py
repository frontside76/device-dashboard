"""Config flow."""

from __future__ import annotations

import voluptuous as vol

from homeassistant import config_entries

from .const import (
    CONF_CARD_STYLE,
    CONF_DASHBOARD_TYPE,
    CONF_GROUP_BY,
    CONF_LAYOUT,
    CONF_SORT_BY,
    DEFAULT_CARD_STYLE,
    DEFAULT_DASHBOARD_TYPE,
    DEFAULT_GROUP_BY,
    DEFAULT_LAYOUT,
    DEFAULT_NAME,
    DEFAULT_SORT_BY,
    DOMAIN,
)


class DeviceDashboardConfigFlow(
    config_entries.ConfigFlow,
    domain=DOMAIN,
):
    """Device Dashboard config flow."""

    VERSION = 1

    async def async_step_user(
        self,
        user_input=None,
    ):
        """Handle initial setup."""

        if user_input is not None:

            return self.async_create_entry(
                title=DEFAULT_NAME,
                data=user_input,
            )

        schema = vol.Schema(
            {
                vol.Required(
                    CONF_GROUP_BY,
                    default=DEFAULT_GROUP_BY,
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
                    default=DEFAULT_SORT_BY,
                ): vol.In(
                    [
                        "name",
                        "domain",
                    ]
                ),
                vol.Required(
                    CONF_LAYOUT,
                    default=DEFAULT_LAYOUT,
                ): vol.In(
                    [
                        "sections",
                        "masonry",
                    ]
                ),
                vol.Required(
                    CONF_DASHBOARD_TYPE,
                    default=DEFAULT_DASHBOARD_TYPE,
                ): vol.In(
                    [
                        "storage",
                        "yaml",
                    ]
                ),
                vol.Required(
                    CONF_CARD_STYLE,
                    default=DEFAULT_CARD_STYLE,
                ): vol.In(
                    [
                        "auto",
                        "tile",
                        "entities",
                    ]
                ),
            }
        )

        return self.async_show_form(
            step_id="user",
            data_schema=schema,
        )