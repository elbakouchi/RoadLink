from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.http import Http404
from django.template import loader
from .models import Maintenance, Intervention
from .forms import RepairForm
from django.contrib.auth.mixins import UserPassesTestMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
import requests
import geopy.distance

# Maintenance Views (CRUD)
class MaintenanceListView(ListView):
    model = Maintenance
    template_name = 'repair/maintenance_list.html'
    context_object_name = 'maintenance_items'

class MaintenanceCreateView(CreateView):
    model = Maintenance
    fields = ['vehicle', 'intervention', 'cost', 'provider', 'status', 'createdBy']
    template_name = 'repair/maintenance_form.html'
    success_url = reverse_lazy('repair:maintenance_list')
    
    def form_valid(self, form):
        form.instance.createdBy = self.request.user
        return super().form_valid(form)

class MaintenanceUpdateView(UserPassesTestMixin, UpdateView):
    model = Maintenance
    fields = ['vehicle', 'intervention', 'cost', 'provider', 'status']
    template_name = 'repair/maintenance_form.html'
    success_url = reverse_lazy('repair:maintenance_list')

    def test_func(self):
        return self.request.user.is_superuser

class MaintenanceDeleteView(UserPassesTestMixin, DeleteView):
    model = Maintenance
    template_name = 'repair/maintenance_confirm_delete.html'
    success_url = reverse_lazy('repair:maintenance_list')

    def test_func(self):
        return self.request.user.is_superuser


# Intervention Views (CRUD)
class InterventionListView(ListView):
    model = Intervention
    template_name = 'repair/intervention_list.html'
    context_object_name = 'interventions'

class InterventionCreateView(CreateView):
    model = Intervention
    fields = ['name']
    template_name = 'repair/intervention_form.html'
    success_url = reverse_lazy('repair:intervention_list')

class InterventionUpdateView(UserPassesTestMixin, UpdateView):
    model = Intervention
    fields = ['name']
    template_name = 'repair/intervention_form.html'
    success_url = reverse_lazy('repair:intervention_list')

    def test_func(self):
        return self.request.user.is_superuser

class InterventionDeleteView(UserPassesTestMixin, DeleteView):
    model = Intervention
    template_name = 'repair/intervention_confirm_delete.html'
    success_url = reverse_lazy('repair:intervention_list')

    def test_func(self):
        return self.request.user.is_superuser


# Legacy function-based views
def index(request):
    if request.user.is_authenticated:
        form=RepairForm()
        return render(request,'repair/index.html',{'form':form})
    else:
        return redirect("http://localhost:8000/home/404")

def repair(request):
    if request.POST:
        form=RepairForm(request.POST)
        if form.is_valid():
            instance=form.save(commit=False)
            instance.registeredUser=request.user
            instance.save()
            success_message='Issue Registered'
            form=RepairForm()
            return render(request,'repair/index.html',{'form':form,'success' : success_message})
    else:
        if request.user.is_authenticated:
            form=RepairForm()
            error_message='Something went wrong error'
            return render(request,'repair/index.html',{ 'form' : form ,'error':error_message})
        else:
            return redirect("http://localhost:8000/home/404")

def issues(request):
    if request.POST:
        # form=RepairForm(request.POST)
        # if form.is_valid():
        #     instance=form.save(commit=False)
        #     instance.registeredUser=request.user
        #     instance.save()
        #     success_message='Issue Registered'
        #     form=RepairForm()
        return render(request,'repair/index.html',{'form':form})
    else:
        if request.user.is_authenticated:
            repairsList = Repair.objects.all()
            return render(request,'repair/issues.html',{ 'repairsList' : repairsList})
        else:
            return redirect("http://localhost:8000/home/404")

def update(request,id):
    if request.POST:
        # form=RepairForm(request.POST)
        # if form.is_valid():
        #     instance=form.save(commit=False)
        #     instance.registeredUser=request.user
        #     instance.save()
        #     success_message='Issue Registered'
        #     form=RepairForm()
        return render(request,'repair/index.html',{'form':form})
    else:
        if request.user.is_authenticated:
            repair = Repair.objects.get(id=id)
            if repair.status == "S":
                repair.status = "NS"
            else:
                repair.status = "S"
            repair.save()
            repairsList = Repair.objects.all()
            return redirect('http://localhost:8000/repair/issues')
        else:
            return redirect("http://localhost:8000/home/404")

def edit(request,id):
    if request.method == "POST":
        repair=Repair.objects.get(id=id)
        form=RepairForm(request.POST,instance=repair)
        if form.is_valid():
            instance = form.save(commit=False)
            instance.save()
            return redirect('http://localhost:8000/repair/issues')
    elif request.user.is_authenticated:
        repair=Repair.objects.get(id=id)
        form=RepairForm(instance=repair)
        return render(request,'repair/repairEdit.html',{ 'form' : form ,'id':id})