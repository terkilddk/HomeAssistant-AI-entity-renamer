"""Constants for the Entity Renamer integration."""
import json
import os

DOMAIN = "entity_renamer"

CONF_API_KEY = "api_key"
CONF_BASE_URL = "base_url"
CONF_MODEL = "model"

DEFAULT_BASE_URL = "https://api.openai.com/v1"
DEFAULT_MODEL = "gpt-4"

OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"

# Get version from manifest.json
MANIFEST_PATH = os.path.join(os.path.dirname(__file__), "manifest.json")
with open(MANIFEST_PATH) as manifest_file:
    manifest = json.load(manifest_file)
    VERSION = manifest["version"]
