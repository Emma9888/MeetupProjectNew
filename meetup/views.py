from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Meetup, Speaker, myUser
from django.db.models import Q
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from .forms import RegistrationForm, ParticipantForm, UserMeetupForm, SpeakerForm
from django.views.generic.edit import CreateView, UpdateView, DeleteView, FormView
from django.urls import reverse_lazy
from string import punctuation
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
# Create your views here.
def myView(request):
    name='Hann'
    return render(request, 'meetup/home.html', {"name":name})

def index(request):
    q=request.GET.get('q') if request.GET.get('q') !=None else ""
    meetups=Meetup.objects.filter(activate=True)
    meetups=meetups.filter(
        Q(title__icontains=q)|
        Q(address__icontains=q)|
        Q(from_date__icontains=q)
    )
    count=meetups.count()
    meetups=meetups.order_by('-create_at')
    
    return render(request, 'meetup/home.html', {"meetups":meetups, "count":count})
    # return render(request, 'meetup/index.html', {"meetups":meetups, "count":count})


def loginPage(request):
    if request.user.is_authenticated:
        return redirect('meetup')
    
    if request.method=='POST':
        email=request.POST.get('email')
        password=request.POST.get('password')
        email=email.lower() 
        try:
            user=myUser.objects.get(email=email)
        except:
            messages.error(request, "user does not exist")
        user=authenticate(request, email=email, password=password)
        if user is not None:
            login(request, user)
            return redirect('meetup')
        else:
            messages.error(request, 'invalid credential')



    return render(request, 'meetup/login.html')



def register(request):
    

    form=RegistrationForm()
 

    if request.method == 'POST':
        form = RegistrationForm(request.POST,  request.FILES)
        if form.is_valid():
            user = form.save(commit=False)
            user.username = user.username.lower()
            #email=user.email
            user.save()
            #send_mail('Thanks for registering','Thanks For Registering, we will get i touch with you soon..', settings.EMAIL_HOST_USER, [ email,])
            login(request, user)
            return redirect('meetup')
        else:
            messages.error(request, 'An error occurred during registration')
           
    return render(request, 'meetup/register.html',{'form':form} )




def meetup_details(request, slug):
    # selected_meetup=Meetup.objects.get(slug=slug)
    try:
        selected_meetup=Meetup.objects.get(slug=slug)
        speakers=selected_meetup.Meetup_speaker.all
        participants=selected_meetup.Participant.all
        if request.method=='GET':
            participant_form=ParticipantForm()
        else:
            participant_form= ParticipantForm(request.POST)
            if participant_form.is_valid():
                participant=participant_form.save()
                selected_meetup.Participant.add(participant)
                return redirect('confirm-registration')
                
        return render(request, 'meetup/meetupDetails.html', {
         'meet_found':True,
         'meetup':selected_meetup,
         'form': participant_form ,
         'speakers':speakers, 
         'participants':participants, 

          })    
   
    except Exception as exc:
        return render(request, 'meetup/meetupDetails.html', {
         'meet_found':False,
        
         
     })

@login_required(login_url='login')
def user_meetups(request, pk):
    q=request.GET.get('q') if request.GET.get('q') !=None else ''
    
    user_meetups=Meetup.objects.order_by('-create_at')
    user_meetups=Meetup.objects.filter(user=pk)

    meetups=user_meetups.filter(
        Q(title__icontains=q)
        
        ) 
    return render(request, 'meetup/user_meetup.html', {'meetups':meetups} )


#add meetups class
class MeetupsCreate(CreateView):
    model=Meetup
    form_class = UserMeetupForm
    #exclude=[]
    success_url=reverse_lazy('meetup')
    template_name='meetup/meetup_form.html'
    def form_valid(self, form):
        form.instance.user=self.request.user
        for i in punctuation:
            form.instance.title=form.instance.title.replace(i, ' ')
        form.instance.slug=form.instance.title.replace(' ', '-')
        return super(MeetupsCreate, self).form_valid(form)


#Update Meetups
class MeetupUpdate(UpdateView):
    model=Meetup
    form_class =UserMeetupForm
    template_name='meetup/meetup_form.html'
    success_url=reverse_lazy('meetup')
    
    def form_valid(self, form):
        form.instance.user=self.request.user
        for i in punctuation:
            form.instance.title=form.instance.title.replace(i, ' ')
        form.instance.slug=form.instance.title.replace(' ', '-')
        return super(MeetupUpdate, self).form_valid(form)


#Delete Meetups
class MeetupDelete(DeleteView):
    model=Meetup
    context_object_name='meetup'
    template_name='meetup/delete_meetup.html'
    success_url=reverse_lazy('meetup')

    
def add_speakers(request, meetup_slug):
   # selected_meetup=Meetup.objects.get(slug=meetup_slug)
    try:
        selected_meetup=Meetup.objects.get(slug=meetup_slug)
        
        if request.method=='GET':
            add_speaker_form=SpeakerForm()
        else:
           
            add_speaker_form= SpeakerForm(request.POST, request.FILES)
            if add_speaker_form.is_valid():
                add_speaker_form.instance.user=request.user
                
                speaker=add_speaker_form.save(commit=False)
                add_speaker_form.instance.meetup_name=selected_meetup.title
                speaker=add_speaker_form.save()
                selected_meetup.Meetup_speaker.add(speaker)
                return redirect('meetup')
              
        return render(request, 'meetup/add_speakers.html', {
         'meet_found':True,
         'meetup':selected_meetup,
         'page':False, 
         'form': add_speaker_form ,
         

          })    
   
    except Exception as exc:
        return render(request, 'meetup/add_speakers.html', {
         'meet_found':False,
         
     })


def user_speakers(request, pk):
    q=request.GET.get('q') if request.GET.get('q') !=None else ''
    
    user_speakers=Speaker.objects.order_by('-id')
    user_speakers=Speaker.objects.filter(user=pk)
    speakers=user_speakers.filter(
        Q(name__icontains=q)|
        Q(meetup_name__icontains=q)
        
        ) 
    count=user_speakers.count()
    return render(request, 'meetup/user_speakers.html', {'speakers':speakers, 'count':count} )

#speakers update
class SpeakerUpdate(LoginRequiredMixin, UpdateView):
    model=Speaker
    form_class = SpeakerForm
    template_name='meetup/add_speakers.html'
    success_url=reverse_lazy('meetup')
    
    
    def form_valid(self, form):
        form.instance.user=self.request.user
        return super(SpeakerUpdate, self).form_valid(form)
    
#Delete Speakers
class SpeakerDelete(LoginRequiredMixin,DeleteView):
    model=Speaker
    context_object_name='speaker'
    template_name='meetup/delete_speaker.html'
    success_url=reverse_lazy('meetup')

def about(request):
    return render(request, 'meetup/about.html')
def confirm_registration(request):
    return render(request, 'meetup/registration_success.html')