from datetime import timedelta

from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone

from accounts.models import User
from listings.models import Listing
from reservations.services import mark_collected, reserve_listing

DEMO_PASSWORD = "foodbridge-demo"

DONORS = [
    ("vasile@demo.test", "Kirkstall Bakery", "LS5 3BT", "5 Commercial Road, Kirkstall"),
    ("freshmart@demo.test", "FreshMart Headingley", "LS6 2AA", "41 Otley Road, Headingley"),
    ("bridgecafe@demo.test", "Bridge Street Cafe", "LS2 7EY", "3 Bridge Street, Leeds"),
]

RECIPIENTS = [
    ("bogdan@demo.test", "St Anne's Food Bank", "LS1 4BR"),
    ("alin@demo.test", "Hope Community Kitchen", "LS9 8AB"),
    ("youthshelter@demo.test", "Leeds Youth Shelter", "LS7 3JB"),
]

# The accounts we log in with during the demo are named after the team. Older
# databases still have the first logins, so rename those rather than add more.
OLD_LOGINS = {
    "kirkstall@demo.test": "vasile@demo.test",
    "stannes@demo.test": "bogdan@demo.test",
    "hopekitchen@demo.test": "alin@demo.test",
    "admin@demo.test": "vadim@demo.test",
}

# (donor index, title, category, quantity, unit, hours until deadline)
LISTINGS = [
    (0, "12 sourdough loaves", "bakery", 12, "items", 6),
    (0, "Tray of iced buns", "bakery", 24, "items", 4),
    (0, "Day-old baguettes", "bakery", 15, "items", 20),
    (1, "Mixed veg boxes", "fruit_veg", 6, "crates", 30),
    (1, "Bananas, slightly brown", "fruit_veg", 10, "kg", 12),
    (1, "Semi-skimmed milk, use by tomorrow", "dairy", 20, "litres", 18),
    (1, "Tinned tomatoes, dented", "packaged", 48, "tins", 72),
    (1, "Yoghurt multipacks", "dairy", 16, "packs", 10),
    (2, "Vegetable chilli", "prepared", 25, "portions", 5),
    (2, "Sandwiches from lunch service", "prepared", 30, "items", 3),
    (2, "Leftover soup", "prepared", 8, "litres", 7),
]


class Command(BaseCommand):
    help = "Load demo donors, charities and listings. Safe to run more than once."

    @transaction.atomic
    def handle(self, *args, **options):
        self._rename_old_logins()
        if User.objects.filter(email__endswith="@demo.test").exists():
            self.stdout.write("Demo data already loaded.")
            return

        donors = [
            self._user(email, name, postcode, User.Role.DONOR)
            for email, name, postcode, _ in DONORS
        ]
        charities = [
            self._user(email, name, postcode, User.Role.RECIPIENT)
            for email, name, postcode in RECIPIENTS
        ]

        now = timezone.now()
        listings = []
        for donor_index, title, category, quantity, unit, hours in LISTINGS:
            _, _, postcode, address = DONORS[donor_index]
            listings.append(
                Listing.objects.create(
                    donor=donors[donor_index],
                    title=title,
                    category=category,
                    quantity=quantity,
                    unit=unit,
                    pickup_address=address,
                    postcode=postcode,
                    collection_deadline=now + timedelta(hours=hours),
                )
            )

        User.objects.create_superuser(
            "vadim@demo.test",
            "vadim@demo.test",
            DEMO_PASSWORD,
            organisation_name="FoodBridge Admin",
        )

        # A few bookings so the dashboards and report have something to show.
        reserve_listing(listings[0], charities[0], now + timedelta(hours=2))
        reserve_listing(listings[8], charities[1], now + timedelta(hours=1))
        done = reserve_listing(listings[9], charities[2], now + timedelta(hours=1))
        mark_collected(done, donors[2])

        self.stdout.write(
            f"Loaded {len(donors)} donors, {len(charities)} charities "
            f"and {len(listings)} listings. Demo password: {DEMO_PASSWORD}"
        )

    def _rename_old_logins(self):
        for old, new in OLD_LOGINS.items():
            renamed = User.objects.filter(email=old).update(email=new, username=new)
            if renamed:
                self.stdout.write(f"Renamed {old} to {new}")

    def _user(self, email, name, postcode, role):
        return User.objects.create_user(
            username=email,
            email=email,
            password=DEMO_PASSWORD,
            role=role,
            organisation_name=name,
            postcode=postcode,
        )
