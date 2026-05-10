from .base import *  # noqa: F403

# Show full SQL queries and template debug info in error pages
INTERNAL_IPS = ["127.0.0.1"]

# Verbose console logging in development
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {
        "console": {"class": "logging.StreamHandler"},
    },
    "root": {"handlers": ["console"], "level": "INFO"},
    "loggers": {
        "django": {"handlers": ["console"], "level": "INFO", "propagate": False},
    },
}
