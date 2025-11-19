from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='patient_dashboard'),
    path('records/', views.records, name='patient_records'),
    path('profile/', views.profile, name='patient_profile'),
    path('upload_report/', views.upload_report, name='upload_report'),
    path('finalize_prescription/<int:record_id>/', views.finalize_prescription, name='finalize_prescription'),

]
