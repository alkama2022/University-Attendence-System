from django.db import models

# Create your models here.

class Student(models.Model):

  GENDER_STATUS = (
    ('M','Male'),('F','Female')
  )
  
  full_name = models.CharField(max_length=25)
  RG_Number = models.CharField(max_length=25)
  phone = models.IntegerField()
  gender = models.CharField(max_length=1, choices=GENDER_STATUS,default='M')
  time_in = models.DateTimeField(auto_now=True)


class Vahicle(models.Model):

  BEHICLE_TYPES = (
    ('M','Motocycle'),('B','Bicycle'),('E','Electric Bike')
  )
  
  vahicle_name = models.CharField(max_length=25)
  vahicle_Number = models.PositiveSmallIntegerField()
  
  categoriy = models.CharField(max_length=1, choices=BEHICLE_TYPES,default='M')
  time_in = models.DateTimeField(auto_now=True)
  
class Attendance(models.Model):
  student = models.ForeignKey(Student, on_delete=models.CASCADE)
  vahicle = models.ForeignKey(Vahicle, on_delete=models.CASCADE)
  time_in = models.DateTimeField(auto_now=True)
  is_parked = models.BooleanField(default=False)