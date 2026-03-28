from django.conf import settings
from django.core.management.base import BaseCommand
from django.db import connection


class Command(BaseCommand):
    help = "Create empty database"

    def add_arguments(self, parser):
        parser.add_argument(
            "--force",
            "-f",
            action="store_true",
            help="Force overwrite of existing database",
        )

    def handle(self, *args, **options):
        db_name = settings.DATABASES[connection.alias]['NAME']

        if connection.vendor == 'sqlite':
            if options['force']:
                from pathlib import Path
                file_path = Path(db_name).resolve()
                print(f"Deleting {db_name} as {file_path}")
                file_path.unlink(missing_ok=True)
            return

        connection.settings_dict['NAME'] = None
        with connection.cursor() as cursor:
            sql = ''
            if options['force']:
                sql = fr'DROP DATABASE IF EXISTS "{db_name}";'
            sql += fr'CREATE DATABASE "{db_name}"'
            cursor.execute(sql)
            print(f"Created database {db_name}")
