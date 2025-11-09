from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from django.contrib.auth import get_user_model
from main.models import Attendance, Marks

class Command(BaseCommand):
    help = 'Creates a Teacher group with limited permissions and an example teacher user.'

    def handle(self, *args, **options):
        teacher_group, _ = Group.objects.get_or_create(name='Teachers')

        # Permissions for Attendance and Marks (add/change/view/delete as you prefer)
        ct_att = ContentType.objects.get_for_model(Attendance)
        ct_marks = ContentType.objects.get_for_model(Marks)

        perms_codenames = [
            ('add_attendance', ct_att),
            ('change_attendance', ct_att),
            ('view_attendance', ct_att),
            ('delete_attendance', ct_att),
            ('add_marks', ct_marks),
            ('change_marks', ct_marks),
            ('view_marks', ct_marks),
            ('delete_marks', ct_marks),
        ]

        for codename, ct in perms_codenames:
            perm = Permission.objects.get(content_type=ct, codename=codename)
            teacher_group.permissions.add(perm)

        # Create example teacher user and add to group (non-staff by default; set is_staff True for admin access)
        User = get_user_model()
        if not User.objects.filter(username='teacher1').exists():
            t = User.objects.create_user(username='teacher1', role='Teacher')
            t.set_password('teacher123')
            t.is_staff = True  # allow admin login
            t.save()
            t.groups.add(teacher_group)
            self.stdout.write(self.style.SUCCESS('Created teacher user: teacher1 / teacher123 and assigned Teachers group.'))
        else:
            self.stdout.write(self.style.WARNING('Teacher user already exists.'))

        self.stdout.write(self.style.SUCCESS('Teacher group and permissions are set.'))
