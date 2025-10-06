from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.views import View
from django.urls import reverse_lazy
from django.views.generic import ListView, UpdateView, DeleteView

from .forms import EventForm
from .models import Event

# Create your views here.

#Class based View
class EventView(View):
    def get(self, request):
        form = EventForm()
        return render(request, "events/event.html", { "form": form })
    
    def post(self, request):
        form = EventForm(request.POST)

        if form.is_valid():
            form.save()
            return HttpResponseRedirect("/confirmation")
        
        return render(request, "events/event.html", { "form": form })



def confirmation(request):
    return render(request, 'events/confirmation.html')

class ParticipantListView(ListView):
    model = Event
    template_name = "events/participants_list.html"
    context_object_name = "participants"
    ordering = ["-id"]

class ParticpantUpdateView(UpdateView):
    model = Event
    form_class = EventForm
    template_name = "events/edit_participant.html"
    success_url = reverse_lazy("participants_list")

class ParticipantDeleteView(DeleteView):
    model = Event
    template_name = "events/delete_participant.html"
    context_object_name = "participant"
    success_url = reverse_lazy("participants_list")