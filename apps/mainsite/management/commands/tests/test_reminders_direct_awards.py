import logging

from datetime import timedelta
from io import StringIO

from django.core import mail
from django.core.management import call_command
from django.test import override_settings
from django.utils import timezone

from mainsite.tests import BadgrTestCase


@override_settings(EXPIRY_DIRECT_AWARDS_REMINDER_THRESHOLD_DAYS="14, 42")
class TestDirectAwardsReminderHandler(BadgrTestCase):
    def test_handle_successful_execution(self):
        now = timezone.now()

        teacher1 = self.setup_teacher(authenticate=False)
        issuer = self.setup_issuer(teacher1)
        badgeclass = self.setup_badgeclass(issuer)

        self.setup_direct_award(
            badgeclass=badgeclass,
            created_by=teacher1,
            eppn="some_eppn",
            expiration_date=now + timedelta(days=40),
        )
        self.setup_direct_award(
            badgeclass=badgeclass,
            created_by=teacher1,
            eppn="some_eppn_2",
            expiration_date=now + timedelta(days=12),
            reminders=1,
        )
        self.setup_direct_award(
            badgeclass=badgeclass,
            created_by=teacher1,
            eppn="some_eppn_3",
            expiration_date=now + timedelta(days=-1),
            reminders=2,
        )

        # Execute the command
        output = StringIO()
        logging.disable(logging.DEBUG)
        with self.assertLogs("Badgr.Debug", level="INFO") as messages:
            call_command("reminders_direct_awards", stdout=output)

        # Verify logger setup
        prefix = "INFO:Badgr.Debug:"
        self.assertIn(f"{prefix}Running reminders_direct_awards", messages.output)
        self.assertIn(f"{prefix}Sending 1 reminder emails for reminder: 0, threshold: 42", messages.output)
        self.assertIn(f"{prefix}Sending 1 reminder emails for reminder: 1, threshold: 14", messages.output)

        # Assert email was sent
        self.assertEqual(len(mail.outbox), 3)
        email = mail.outbox[0]
        self.assertEqual(email.subject, "Reminder: your edubadge will expire")
        email = mail.outbox[1]
        self.assertEqual(email.subject, "Reminder: your edubadge will expire")
        email = mail.outbox[2]
        self.assertEqual(email.subject, "Your edubadge has been deleted")

    def test_handle_successful_execution_one_direct_award(self):
        now = timezone.now()

        teacher1 = self.setup_teacher(authenticate=False)
        issuer = self.setup_issuer(teacher1)
        badgeclass = self.setup_badgeclass(issuer)

        self.setup_direct_award(
            badgeclass=badgeclass,
            created_by=teacher1,
            eppn="some_eppn",
            expiration_date=now + timedelta(days=41),
        )
        self.setup_direct_award(
            badgeclass=badgeclass,
            created_by=teacher1,
            eppn="some_eppn2",
            expiration_date=now + timedelta(days=42, minutes=2),
        )

        # Execute the command
        output = StringIO()
        logging.disable(logging.DEBUG)
        with self.assertLogs("Badgr.Debug", level="INFO") as messages:
            call_command("reminders_direct_awards", stdout=output)

        # Verify logger setup
        prefix = "INFO:Badgr.Debug:"
        self.assertIn(f"{prefix}Running reminders_direct_awards", messages.output)
        self.assertIn(f"{prefix}Sending 1 reminder emails for reminder: 0, threshold: 42", messages.output)
        self.assertIn(f"{prefix}Sending 0 reminder emails for reminder: 1, threshold: 14", messages.output)

        # Assert email was sent
        self.assertEqual(len(mail.outbox), 1)
        email = mail.outbox[0]
        self.assertEqual(email.subject, "Reminder: your edubadge will expire")
