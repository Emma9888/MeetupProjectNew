from django import forms
from django.forms import CheckboxInput, ModelForm,Textarea, TextInput
from .models import Meetup, Participant, myUser, Speaker
from django.conf import settings
from django.core.mail import send_mail
from django.contrib.auth.forms import UserCreationForm
# from .widgets import DatePickerInput, TimePickerInput, DateTimePickerInput




class RegistrationForm(UserCreationForm):
    class Meta:
        model=myUser
        fields= ['name', 'username', 'email', 'password1', 'password2','image' ]


class ParticipantForm(ModelForm):
    class Meta:
        model=Participant
        fields= ['email' ]

class UserMeetupForm(forms.ModelForm):
    class Meta:
        model =Meetup
        fields=['title', 'from_date',  'to_date', 'meetup_time', 'description', 'organizer_email',  'address', 'activate','image',]

class SpeakerForm(forms.ModelForm):
    class Meta:
        model=Speaker
        fields=['name','email','image', 'bio' ]