from django.contrib import admin
from .models import Student, Course, Enrollment

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('first_name','last_name','email','roll_number','year')

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('code','title','credits')

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student','course','enrolled_at','grade')
    list_filter = ('course','enrolled_at')
