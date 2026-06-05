from django.contrib import admin
from .models import Student,Vahicle,Attendance
# Register your models here.

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
  list_display = ('full_name','RG_Number','phone','gender')

# admin.site.register(Vahicle)
class AttendanceAdmin(admin.ModelAdmin):
  list_display = ('vahicle_name','vahicle_Number','categoriy')
  # search_fields = ()
admin.site.register(Attendance,AttendanceAdmin)