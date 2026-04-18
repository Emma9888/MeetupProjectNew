from django.db import models
from django.contrib.auth.models import AbstractUser

class myUser(AbstractUser):
    name=models.CharField(max_length=200, null=True)
    email=models.EmailField(unique=True, null=True)
    bio=models.TextField()
    image=models.ImageField(null=True)
    phone_no=models.CharField(max_length=12, blank=True, null=True)
    # USERNAME_FIELD='email'
    REQUIRED_FIELDS=[]


class Participant(models.Model):
    name=models.CharField(max_length=200, null=True)
    email=models.EmailField( null=True)
    def __str__(self):
        return self.email

class Speaker(models.Model):
    user=models.ForeignKey(myUser, on_delete=models.CASCADE, null=True)
    name=models.CharField(max_length=200, null=True)
    email=models.EmailField( null=True, blank=True)
    meetup_name=models.CharField(max_length=200, null=True, blank=True)
    image=models.ImageField(upload_to='speaker_images')
    bio=models.TextField()
    def __str__(self):
        return self.name



class Meetup(models.Model):
    user=models.ForeignKey(myUser, on_delete=models.CASCADE, null=True)
    organizer_email=models.EmailField(null=True)
    title=models.CharField(max_length=500)
    slug=models.SlugField(unique=True)
    description=models.TextField()
    image=models.ImageField(upload_to='meetup_image')
    address=models.CharField(max_length=500, null=True)
    Participant=models.ManyToManyField(Participant, blank=True)
    Meetup_speaker=models.ManyToManyField(Speaker)
    activate=models.BooleanField(default=True)
    create_at=models.DateTimeField(auto_now_add=True)
    from_date=models.DateField(null=True)
    to_date=models.DateField(null=True)
    meetup_time=models.TimeField()
    def __str__(self):
        return self.title


