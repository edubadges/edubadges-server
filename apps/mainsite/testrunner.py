import logging

from django.test.runner import DiscoverRunner


class BadgrRunner(DiscoverRunner):
    def setup_test_environment(self, **kwargs):
        super().setup_test_environment(**kwargs)

        import cssutils  # noqa: PLC0415

        # Silence cssutils completely
        cssutils.log.setLevel(logging.CRITICAL)
        cssutils.log.raiseExceptions = False

        # Also prevent propagation just in case
        logging.getLogger("cssutils").propagate = False
