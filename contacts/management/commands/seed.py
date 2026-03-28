from django.core.management.base import BaseCommand

from contacts.models import Contact

SAMPLE_CONTACTS = [
    {
        "name": "Alice Johnson",
        "email": "alice@example.com",
        "phone": "+1 555-0101",
        "notes": "Met at the tech conference in March.",
    },
    {
        "name": "Bob Smith",
        "email": "bob@example.com",
        "phone": "+1 555-0102",
        "notes": "Project collaborator on the dashboard redesign.",
    },
    {
        "name": "Carol Williams",
        "email": "carol@example.com",
        "phone": "+1 555-0103",
        "notes": "Referred by Alice for the backend role.",
    },
]


class Command(BaseCommand):
    help = "Seed the database with sample contacts if empty"

    def add_arguments(self, parser):
        parser.add_argument(
            "--noinput",
            action="store_true",
            help="Skip confirmation prompt",
        )

    def handle(self, *args, **options):
        if Contact.objects.exists():
            self.stdout.write("Contacts already exist — skipping seed.")
            return

        for data in SAMPLE_CONTACTS:
            Contact.objects.create(**data)

        self.stdout.write(self.style.SUCCESS(f"Seeded {len(SAMPLE_CONTACTS)} sample contacts."))
