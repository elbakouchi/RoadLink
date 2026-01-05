from django.urls import path
from .views import (
    AffectationListView, AffectationCreateView, AffectationUpdateView, AffectationDeleteView,
    OrganismListView, OrganismCreateView, OrganismUpdateView, OrganismDeleteView,
    OrganismEmployeeListView, OrganismEmployeeCreateView, OrganismEmployeeUpdateView, OrganismEmployeeDeleteView,
    PositionListView, PositionCreateView, PositionUpdateView, PositionDeleteView,
)

app_name = 'organism'  # Replace with your app name

urlpatterns = [
    # Other URLs...

    # Affectation URLs
    path('affectations/', AffectationListView.as_view(), name='affectation_list'),
    path('affectations/create/', AffectationCreateView.as_view(), name='affectation_create'),
    path('affectations/<int:pk>/update/', AffectationUpdateView.as_view(), name='affectation_update'),
    path('affectations/<int:pk>/delete/', AffectationDeleteView.as_view(), name='affectation_delete'),

    # Organism URLs
    path('organisms/', OrganismListView.as_view(), name='organism_list'),
    path('organisms/create/', OrganismCreateView.as_view(), name='organism_create'),
    path('organisms/<int:pk>/update/', OrganismUpdateView.as_view(), name='organism_update'),
    path('organisms/<int:pk>/delete/', OrganismDeleteView.as_view(), name='organism_delete'),

    # OrganismEmployee URLs
    path('employees/', OrganismEmployeeListView.as_view(), name='employee_list'),
    path('employees/create/', OrganismEmployeeCreateView.as_view(), name='employee_create'),
    path('employees/<int:pk>/update/', OrganismEmployeeUpdateView.as_view(), name='employee_update'),
    path('employees/<int:pk>/delete/', OrganismEmployeeDeleteView.as_view(), name='employee_delete'),

    # Position URLs
    path('positions/', PositionListView.as_view(), name='position_list'),
    path('positions/create/', PositionCreateView.as_view(), name='position_create'),
    path('positions/<int:pk>/update/', PositionUpdateView.as_view(), name='position_update'),
    path('positions/<int:pk>/delete/', PositionDeleteView.as_view(), name='position_delete'),
]
