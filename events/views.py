from django.shortcuts import render, redirect
from .forms import EventRegistrationForm


def event_registration_view(request):
    if request.method == 'POST':
        form = EventRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('registration_success')   # redirect on success
        # If invalid, fall through — form carries error messages
    else:
        form = EventRegistrationForm()

    return render(request, 'registration/event_registration.html', {'form': form})


def registration_success_view(request):
    return render(request, 'registration/success.html')