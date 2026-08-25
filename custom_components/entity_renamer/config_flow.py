"""Config flow for Entity Renamer integration."""
import logging
import voluptuous as vol

import openai

from homeassistant import config_entries
from homeassistant.core import callback
from homeassistant.helpers import config_validation as cv

from .const import (
    CONF_API_KEY,
    CONF_BASE_URL,
    CONF_MODEL,
    DEFAULT_BASE_URL,
    DEFAULT_MODEL,
    DOMAIN,
)

_LOGGER = logging.getLogger(__name__)


def _build_schema(defaults):
    """Build the form schema, pre-filled with the given defaults."""
    return vol.Schema(
        {
            vol.Required(CONF_API_KEY, default=defaults.get(CONF_API_KEY, "")): str,
            vol.Optional(
                CONF_BASE_URL, default=defaults.get(CONF_BASE_URL, DEFAULT_BASE_URL)
            ): str,
            vol.Optional(
                CONF_MODEL, default=defaults.get(CONF_MODEL, DEFAULT_MODEL)
            ): str,
        }
    )


async def _validate_input(hass, user_input):
    """Validate the API key against the configured endpoint.

    Returns an errors dict; empty means the input is valid.
    """
    errors = {}
    api_key = user_input.get(CONF_API_KEY, "")
    base_url = user_input.get(CONF_BASE_URL) or DEFAULT_BASE_URL

    if not api_key:
        errors[CONF_API_KEY] = "api_key_required"
        return errors

    try:
        client = openai.OpenAI(api_key=api_key, base_url=base_url)
        # Simple test call to validate the API key
        await hass.async_add_executor_job(lambda: client.models.list())
    except Exception as e:
        _LOGGER.error("Error validating API key against %s: %s", base_url, e)
        errors[CONF_API_KEY] = "invalid_api_key"

    return errors


class EntityRenamerConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Entity Renamer."""

    VERSION = 1
    CONNECTION_CLASS = config_entries.CONN_CLASS_LOCAL_POLL

    async def async_step_user(self, user_input=None):
        """Handle the initial step."""
        errors = {}

        if user_input is not None:
            errors = await _validate_input(self.hass, user_input)
            if not errors:
                return self.async_create_entry(
                    title="AI Entity Renamer",
                    data=user_input,
                )

        return self.async_show_form(
            step_id="user",
            data_schema=_build_schema(user_input or {}),
            errors=errors,
        )

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        """Get the options flow for this handler."""
        return EntityRenamerOptionsFlow(config_entry)


class EntityRenamerOptionsFlow(config_entries.OptionsFlow):
    """Handle options for the component."""

    def __init__(self, config_entry):
        """Initialize options flow."""
        self._entry = config_entry

    async def async_step_init(self, user_input=None):
        """Manage the options."""
        errors = {}

        if user_input is not None:
            errors = await _validate_input(self.hass, user_input)
            if not errors:
                return self.async_create_entry(
                    title="",
                    data=user_input,
                )

        # Pre-fill with current values (options override the original data)
        current = {**self._entry.data, **self._entry.options}

        return self.async_show_form(
            step_id="init",
            data_schema=_build_schema(user_input or current),
            errors=errors,
        )
