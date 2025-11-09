from django.contrib import admin
from .models import User, Course, Student, Attendance, Marks
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

class AttendanceInline(admin.TabularInline):
    model = Attendance
    extra = 1

class MarksInline(admin.TabularInline):
    model = Marks
    extra = 1

@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    fieldsets = DjangoUserAdmin.fieldsets + (
        ('Role', {'fields': ('role',)}),
    )
    list_display = ('username', 'email', 'first_name', 'last_name', 'role', 'is_staff')
    list_filter = ('role', 'is_staff', 'is_superuser', 'is_active')
    search_fields = ('username', 'first_name', 'last_name', 'email')

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('code', 'name')
    search_fields = ('code', 'name')
    ordering = ('code',)

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('enrollment_no', 'user', 'course')
    list_filter = ('course',)
    search_fields = ('enrollment_no', 'user__username', 'user__first_name', 'user__last_name')
    inlines = [AttendanceInline, MarksInline]
    ordering = ('enrollment_no',)

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('student', 'date', 'status')
    list_filter = ('status', 'date')
    search_fields = ('student__enrollment_no', 'student__user__username')
    date_hierarchy = 'date'
    ordering = ('-date',)

@admin.register(Marks)
class MarksAdmin(admin.ModelAdmin):
    list_display = ('student', 'subject', 'marks')
    search_fields = ('student__enrollment_no', 'student__user__username', 'subject')
    ordering = ('student', 'subject')
