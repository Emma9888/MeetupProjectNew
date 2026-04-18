from django.contrib import admin
from .models import Meetup, Speaker, myUser, Participant

# Register your models here.


class MeetupAdmin (admin.ModelAdmin):
   list_display=('title', 'description', "user"  )
   list_filter=('title',)
   prepopulated_fields={'slug':('title',)}
admin.site.register(Participant)
admin.site.register(Meetup, MeetupAdmin)
admin.site.register(myUser)
admin.site.register(Speaker)
