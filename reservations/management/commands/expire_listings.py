from django.core.management.base import BaseCommand

from reservations.services import expire_overdue_listings


class Command(BaseCommand):
    help = "Mark listings past their collection deadline as expired."

    def handle(self, *args, **options):
        count = expire_overdue_listings()
        self.stdout.write(f"Expired {count} listing{'s' if count != 1 else ''}.")
