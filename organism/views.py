from django.contrib.auth.mixins import UserPassesTestMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Affectation, Organism, OrganismEmployee, Position
from .forms import OrganismEmployeeForm

# Affectation Views
class AffectationListView(ListView):
    model = Affectation
    template_name = 'organism/affectation_list.html'
    context_object_name = 'affectations'

class AffectationCreateView(CreateView):
    model = Affectation
    fields = ['name']
    template_name = 'organism/affectation_form.html'
    success_url = reverse_lazy('organism:affectation_list')

class AffectationUpdateView(UserPassesTestMixin, UpdateView):
    model = Affectation
    fields = ['name']
    template_name = 'organism/affectation_form.html'
    success_url = reverse_lazy('organism:affectation_list')

    def test_func(self):
        return self.request.user.is_superuser

class AffectationDeleteView(UserPassesTestMixin, DeleteView):
    model = Affectation
    template_name = 'organism/affectation_confirm_delete.html'
    success_url = reverse_lazy('organism:affectation_list')

    def test_func(self):
        return self.request.user.is_superuser

# Organism Views
class OrganismListView(ListView):
    model = Organism
    template_name = 'organism/organism_list.html'
    context_object_name = 'organisms'

class OrganismCreateView(CreateView):
    model = Organism
    fields = ['ministry', 'province', 'department', 'service', 'telephone', 'fax', 'address', 'description', 'logo']
    template_name = 'organism/organism_form.html'
    success_url = reverse_lazy('organism:organism_list')

class OrganismUpdateView(UserPassesTestMixin, UpdateView):
    model = Organism
    fields = ['ministry', 'province', 'department', 'service', 'telephone', 'fax', 'address', 'description', 'logo']
    template_name = 'organism/organism_form.html'
    success_url = reverse_lazy('organism:organism_list')

    def test_func(self):
        return self.request.user.is_superuser

class OrganismDeleteView(UserPassesTestMixin, DeleteView):
    model = Organism
    template_name = 'organism/organism_confirm_delete.html'
    success_url = reverse_lazy('organism:organism_list')

    def test_func(self):
        return self.request.user.is_superuser

# OrganismEmployee Views
class OrganismEmployeeListView(ListView):
    model = OrganismEmployee
    template_name = 'organism/employee_list.html'
    context_object_name = 'employees'

class OrganismEmployeeCreateView(CreateView):
    model = OrganismEmployee
    form_class = OrganismEmployeeForm
    template_name = 'organism/employee_form.html'
    success_url = reverse_lazy('organism:employee_list')

class OrganismEmployeeUpdateView(UserPassesTestMixin, UpdateView):
    model = OrganismEmployee
    form_class = OrganismEmployeeForm
    template_name = 'organism/employee_form.html'
    success_url = reverse_lazy('organism:employee_list')

    def test_func(self):
        return self.request.user.is_superuser

class OrganismEmployeeDeleteView(UserPassesTestMixin, DeleteView):
    model = OrganismEmployee
    template_name = 'organism/employee_confirm_delete.html'
    success_url = reverse_lazy('organism:employee_list')

    def test_func(self):
        return self.request.user.is_superuser

# Position Views
class PositionListView(ListView):
    model = Position
    template_name = 'organism/position_list.html'
    context_object_name = 'positions'

class PositionCreateView(CreateView):
    model = Position
    fields = ['name', 'code', 'description', 'salary_grade', 'isActive']
    template_name = 'organism/position_form.html'
    success_url = reverse_lazy('organism:position_list')

class PositionUpdateView(UserPassesTestMixin, UpdateView):
    model = Position
    fields = ['name', 'code', 'description', 'salary_grade', 'isActive']
    template_name = 'organism/position_form.html'
    success_url = reverse_lazy('organism:position_list')

    def test_func(self):
        return self.request.user.is_superuser

class PositionDeleteView(UserPassesTestMixin, DeleteView):
    model = Position
    template_name = 'organism/position_confirm_delete.html'
    success_url = reverse_lazy('organism:position_list')

    def test_func(self):
        return self.request.user.is_superuser
