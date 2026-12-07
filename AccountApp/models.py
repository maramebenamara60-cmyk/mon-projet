from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError
# Create your models here.

class User(AbstractUser):
    pass


phone_validator = RegexValidator(regex = r'^\d{8}$', 
                                 message = "phone number must be 8 digits.")
class Doctor(User):
    licence_number = models.CharField(max_length=6, unique=True, 
                                    validators=[MinLengthValidator(6)])

    phone = models.CharField(max_length=8, unique=True, validators=[phone_validator])


national_id_validator = RegexValidator(regex = r'^\d{8}$',
                                       message = "national ID must be 8 digits.")

def validate_past_date(value):
    if value>=timezone.localdate():
        raise ValidationError("Birth date must be in the past.")
class Patient(User):
    national_id = models.CharField(max_length=8, unique=True, 
                                   validators=[national_id_validator])
    phone = models.CharField(max_length=8, unique=True, 
                             validators=[national_id_validator])
    #Methode 1
    #birth_date = models.DateField(validators=[validate_past_date])
    #Methode 2
    birth_date = models.DateField()
    def clean(self):
        super().clean()
        if self.birth_date >= timezone.localdate():
            raise ValidationError({'birth_date':"Bierth date must be in the past."})