from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import render, redirect
from .forms import SignUpForm, ProfileForm
from .models import Profile

def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user, image=form.cleaned_data.get("profile_image"))
            login(request, user)
            messages.success(request, "Your account has been created.")
            return redirect("workshop_list")
    else:
        form = SignUpForm()
    return render(request, "workshops/signup.html", {"form": form})

@login_required
def profile(request):
    profile_obj, _ = Profile.objects.get_or_create(user=request.user)
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile_obj)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile photo updated.")
            return redirect("profile")
    else:
        form = ProfileForm(instance=profile_obj)
    return render(request, "workshops/profile.html", {"form": form, "profile_obj": profile_obj})

from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404
from django.http import HttpResponseForbidden
from django.utils import timezone
from django.contrib.auth.decorators import login_required
from .models import Workshop, WorkshopProposal
from .forms import WorkshopForm, ProposalForm

def workshop_list(request):
    items = Workshop.objects.filter(session_date__gte=timezone.now()).order_by("session_date")
    paginator = Paginator(items, 5)
    page_obj = paginator.get_page(request.GET.get("page"))
    return render(request, "workshops/workshop_list.html", {"page_obj":page_obj})

def workshop_detail(request, pk):
    item = get_object_or_404(Workshop, pk=pk)
    return render(request, "workshops/workshop_detail.html", {"workshop":item})

@login_required
def add_workshop(request):
    form = WorkshopForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        item = form.save(commit=False); item.created_by = request.user; item.save()
        messages.success(request, "Workshop created successfully.")
        return redirect("workshop_list")
    return render(request, "workshops/workshop_form.html", {"form":form, "heading":"Add workshop"})

@login_required
def edit_workshop(request, pk):
    item = get_object_or_404(Workshop, pk=pk)
    if not (request.user.is_staff or item.created_by == request.user):
        return HttpResponseForbidden("You can only edit your own workshops.")
    form = WorkshopForm(request.POST or None, instance=item)
    if request.method == "POST" and form.is_valid():
        form.save(); messages.success(request, "Workshop updated.")
        return redirect("workshop_detail", pk=item.pk)
    return render(request, "workshops/workshop_form.html", {"form":form, "heading":"Edit workshop"})

@login_required
def delete_workshop(request, pk):
    item = get_object_or_404(Workshop, pk=pk)
    if not (request.user.is_staff or item.created_by == request.user):
        return HttpResponseForbidden("You can only delete your own workshops.")
    if request.method == "POST":
        item.delete(); messages.success(request, "Workshop deleted.")
        return redirect("workshop_list")
    return render(request, "workshops/confirm_delete.html", {"object":item})

@login_required
def submit_proposal(request):
    form = ProposalForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        proposal = form.save(commit=False); proposal.submitted_by=request.user; proposal.save()
        messages.success(request, "Your proposal has been submitted.")
        return redirect("workshop_list")
    return render(request, "workshops/workshop_form.html", {"form":form, "heading":"Submit a workshop proposal"})
