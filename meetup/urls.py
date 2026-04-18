from django.urls import path
from . import views
from .views import MeetupsCreate, MeetupUpdate, MeetupDelete, SpeakerUpdate,SpeakerDelete
from django.contrib.auth.views import LogoutView



urlpatterns=[
    path('', views.index, name="meetup"),
    path('user-meetups/<int:pk>', views.user_meetups, name="user-meetups"),
     path('about/', views.about, name="about"),
    path('login/', views.loginPage, name="login"),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
    path('register/', views.register, name="register"),
    path('meetup-details/<slug:slug>', views.meetup_details, name='meetup_details' ),
    path('comfirm/', views.confirm_registration, name='confirm-registration'),
    path('create-meetups', MeetupsCreate.as_view(), name='create-meetups'),
    path('update-meetups/<int:pk>', MeetupUpdate.as_view(), name='update-meetup'),
    path('delete-meetup/<int:pk>', MeetupDelete.as_view(), name='delete-meetup'),
    path('user-speaker/<int:pk>', views.user_speakers, name='user-speakers'),
    path('add_speaker/<slug:meetup_slug>', views.add_speakers, name="add-speaker"),
    path('edit_speaker/<int:pk>', SpeakerUpdate.as_view(), name="edit-speaker"),
    path('delete-speaker/<int:pk>', SpeakerDelete.as_view(), name='delete-speaker'),
       
]