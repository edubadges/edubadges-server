import tempfile

from mainsite.settings import *  # noqa: F403

# disable logging for tests
LOGGING = {}
DISABLE_AUTH_SIGNALS = True
ENABLE_EXTENSION_VALIDATION = False

DOMAIN = "edubadges.test"
MEDIA_ROOT = tempfile.TemporaryDirectory(suffix="_test_media").name
