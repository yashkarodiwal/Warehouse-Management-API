
import os
from datetime import timedelta

from django.core.management.base import BaseCommand, CommandError
from django.utils import timezone

from accounts.models import User
from warehouse.models import WarehouseLocation
from shuttle.models import Shuttle
from dashboard.models import OccupancyHistory


class Command(BaseCommand):
    help = 'Initialize demo accounts and warehouse data'

    def handle(self, *args, **options):

        # 1. Create or update demo accounts
        demo_accounts = [
            {
                'username': os.getenv('EVAL_ADMIN_USERNAME'),
                'password': os.getenv('EVAL_ADMIN_PASSWORD'),
                'role': User.Role.ADMIN,
                'is_staff': True,
            },
            {
                'username': os.getenv('EVAL_AUDITOR_USERNAME'),
                'password': os.getenv('EVAL_AUDITOR_PASSWORD'),
                'role': User.Role.AUDITOR,
                'is_staff': False,
            },
            {
                'username': os.getenv('EVAL_TECHNICIAN_USERNAME'),
                'password': os.getenv('EVAL_TECHNICIAN_PASSWORD'),
                'role': User.Role.TECHNICIAN,
                'is_staff': False,
            },
        ]

        for account in demo_accounts:
            username = account['username']
            password = account['password']

            if not username or not password:
                raise CommandError(
                    'All six EVAL_* username and password variables '
                    'must be configured.'
                )

            user, created = User.objects.update_or_create(
                username=username,
                defaults={
                    'role': account['role'],
                    'is_staff': account['is_staff'],
                    'is_superuser': False,
                    'is_active': True,
                }
            )

            user.set_password(password)
            user.save(update_fields=['password'])

            action = 'Created' if created else 'Updated'
            self.stdout.write(
                self.style.SUCCESS(
                    f'{action} demo account: {username}'
                )
            )

        # 2. Initialize all 25 warehouse locations
        columns = ['A', 'B', 'C', 'D', 'E']

        for column in columns:
            for row in range(1, 6):
                location_code = f'{column}{row}'

                WarehouseLocation.objects.get_or_create(
                    location_code=location_code
                )

        self.stdout.write(
            self.style.SUCCESS('Warehouse locations initialized.')
        )

        # 3. Initialize shuttle
        Shuttle.objects.get_or_create(
            shuttle_id='SHUTTLE-01',
            defaults={
                'status': Shuttle.Status.IDLE,
                'battery_percentage': 100
            }
        )

        self.stdout.write(
            self.style.SUCCESS('Shuttle initialized.')
        )

        # 4. Initialize seven days of sample occupancy history
        occupied_values = [8, 10, 9, 12, 14, 13, 15]
        today = timezone.localdate()

        for index, occupied in enumerate(occupied_values):
            history_date = today - timedelta(days=7 - index)

            OccupancyHistory.objects.get_or_create(
                date=history_date,
                defaults={
                    'occupied_count': occupied,
                    'free_count': 24 - occupied
                }
            )

        self.stdout.write(
            self.style.SUCCESS(
                'Seven days of occupancy history initialized.'
            )
        )

        self.stdout.write(
            self.style.SUCCESS(
                'Demo warehouse initialization completed!'
            )
        )