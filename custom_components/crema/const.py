"""Constants for the Crema integration."""

from __future__ import annotations

from datetime import timedelta

DOMAIN = "crema"

CONF_TOKEN = "token"
CONF_SCAN_INTERVAL = "scan_interval"

# Crema answers with a small JSON document, so a short interval is cheap. The
# default is quick enough that a shot logged in Crema shows up in Home
# Assistant while you are still holding the cup.
DEFAULT_SCAN_INTERVAL = timedelta(seconds=30)
MIN_SCAN_INTERVAL = 10
MAX_SCAN_INTERVAL = 3600
