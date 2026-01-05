from django.urls import path
from . import views

app_name = 'provider'

urlpatterns = [
    # Provider URLs
    path('providers/', views.ProviderListView.as_view(), name='provider_list'),
    path('providers/create/', views.ProviderCreateView.as_view(), name='provider_create'),
    path('providers/<int:pk>/update/', views.ProviderUpdateView.as_view(), name='provider_update'),
    path('providers/<int:pk>/delete/', views.ProviderDeleteView.as_view(), name='provider_delete'),

    # Service Provider URLs
    path('services/', views.ServiceProviderListView.as_view(), name='serviceprovider_list'),
    path('services/create/', views.ServiceProviderCreateView.as_view(), name='serviceprovider_create'),
    path('services/<int:pk>/update/', views.ServiceProviderUpdateView.as_view(), name='serviceprovider_update'),
    path('services/<int:pk>/delete/', views.ServiceProviderDeleteView.as_view(), name='serviceprovider_delete'),

    # Insurance Provider URLs
    path('insurance/', views.InsuranceProviderListView.as_view(), name='insuranceprovider_list'),
    path('insurance/create/', views.InsuranceProviderCreateView.as_view(), name='insuranceprovider_create'),
    path('insurance/<int:pk>/update/', views.InsuranceProviderUpdateView.as_view(), name='insuranceprovider_update'),
    path('insurance/<int:pk>/delete/', views.InsuranceProviderDeleteView.as_view(), name='insuranceprovider_delete'),
]
