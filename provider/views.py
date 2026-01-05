from django.shortcuts import render
from django.contrib.auth.mixins import UserPassesTestMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Provider, ServiceProvider, GasSupplier, InsuranceProvider

# Provider Views
class ProviderListView(ListView):
    model = Provider
    template_name = 'provider/provider_list.html'
    context_object_name = 'providers'

    def get_queryset(self):
        return Provider.objects.filter(provider_type='provider')


class ProviderCreateView(CreateView):
    model = Provider
    fields = ['name', 'email', 'phone', 'address', 'rib']
    template_name = 'provider/provider_form.html'
    success_url = reverse_lazy('provider:provider_list')

    def form_valid(self, form):
        form.instance.provider_type = 'provider'
        return super().form_valid(form)


class ProviderUpdateView(UserPassesTestMixin, UpdateView):
    model = Provider
    fields = ['name', 'email', 'phone', 'address', 'rib']
    template_name = 'provider/provider_form.html'
    success_url = reverse_lazy('provider:provider_list')

    def get_queryset(self):
        return Provider.objects.filter(provider_type='provider')

    def test_func(self):
        return self.request.user.is_superuser


class ProviderDeleteView(UserPassesTestMixin, DeleteView):
    model = Provider
    template_name = 'provider/provider_confirm_delete.html'
    success_url = reverse_lazy('provider:provider_list')

    def get_queryset(self):
        return Provider.objects.filter(provider_type='provider')

    def test_func(self):
        return self.request.user.is_superuser


# ServiceProvider Views
class ServiceProviderListView(ListView):
    model = ServiceProvider
    template_name = 'provider/serviceprovider_list.html'
    context_object_name = 'service_providers'

class ServiceProviderCreateView(CreateView):
    model = ServiceProvider
    fields = ['name', 'email', 'phone', 'address', 'rib']
    template_name = 'provider/serviceprovider_form.html'
    success_url = reverse_lazy('provider:serviceprovider_list')

class ServiceProviderUpdateView(UserPassesTestMixin, UpdateView):
    model = ServiceProvider
    fields = ['name', 'email', 'phone', 'address', 'rib']
    template_name = 'provider/serviceprovider_form.html'
    success_url = reverse_lazy('provider:serviceprovider_list')

    def test_func(self):
        return self.request.user.is_superuser

class ServiceProviderDeleteView(UserPassesTestMixin, DeleteView):
    model = ServiceProvider
    template_name = 'provider/serviceprovider_confirm_delete.html'
    success_url = reverse_lazy('provider:serviceprovider_list')

    def test_func(self):
        return self.request.user.is_superuser


# InsuranceProvider Views
class InsuranceProviderListView(ListView):
    model = InsuranceProvider
    template_name = 'provider/insuranceprovider_list.html'
    context_object_name = 'insurance_providers'


class InsuranceProviderCreateView(CreateView):
    model = InsuranceProvider
    fields = ['name', 'email', 'phone', 'address', 'rib']
    template_name = 'provider/insuranceprovider_form.html'
    success_url = reverse_lazy('provider:insuranceprovider_list')


class InsuranceProviderUpdateView(UserPassesTestMixin, UpdateView):
    model = InsuranceProvider
    fields = ['name', 'email', 'phone', 'address', 'rib']
    template_name = 'provider/insuranceprovider_form.html'
    success_url = reverse_lazy('provider:insuranceprovider_list')

    def test_func(self):
        return self.request.user.is_superuser


class InsuranceProviderDeleteView(UserPassesTestMixin, DeleteView):
    model = InsuranceProvider
    template_name = 'provider/insuranceprovider_confirm_delete.html'
    success_url = reverse_lazy('provider:insuranceprovider_list')

    def test_func(self):
        return self.request.user.is_superuser
