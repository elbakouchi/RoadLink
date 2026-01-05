from django.urls import path
from . import views

app_name='repair'

urlpatterns = [
    path('', views.index,name='index'),
    path('issues',views.issues,name='issues'),
    path('update/<int:id>',views.update,name='update'),
    path('edit/<int:id>',views.edit,name='edit'),
    path('repair',views.repair,name='repair'),
    
    # Maintenance URLs
    path('maintenance/', views.MaintenanceListView.as_view(), name='maintenance_list'),
    path('maintenance/create/', views.MaintenanceCreateView.as_view(), name='maintenance_create'),
    path('maintenance/<int:pk>/update/', views.MaintenanceUpdateView.as_view(), name='maintenance_update'),
    path('maintenance/<int:pk>/delete/', views.MaintenanceDeleteView.as_view(), name='maintenance_delete'),
    
    # Intervention URLs
    path('interventions/', views.InterventionListView.as_view(), name='intervention_list'),
    path('interventions/create/', views.InterventionCreateView.as_view(), name='intervention_create'),
    path('interventions/<int:pk>/update/', views.InterventionUpdateView.as_view(), name='intervention_update'),
    path('interventions/<int:pk>/delete/', views.InterventionDeleteView.as_view(), name='intervention_delete'),
]