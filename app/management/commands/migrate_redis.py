from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Migrate Redis"

    def handle(self, *args, **options):
        from redis_om import Migrator

        Migrator().run()
        self.stdout.write(self.style.SUCCESS("Redis migrated successfully"))
