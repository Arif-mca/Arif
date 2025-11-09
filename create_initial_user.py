from django.core.management.base import BaseCommand
from django.conf import settings
from django.contrib.auth import get_user_model

class Command(BaseCommand):
    help = 'Creates initial Admin user with username=Arif, password=1234'

    def handle(self, *args, **options):
        User = get_user_model()
        username = 'Arif'
        password = '1234'
        if not User.objects.filter(username=username).exists():
            u = User.objects.create_user(username=username, role='Admin')
            u.set_password(password)
            u.is_staff = True
            u.is_superuser = True
            u.save()
            self.stdout.write(self.style.SUCCESS('Created user Arif / 1234 (Admin)'))
        else:
            self.stdout.write(self.style.WARNING('User Arif already exists'))
