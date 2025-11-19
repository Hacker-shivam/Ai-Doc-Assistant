from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),               # default admin
    path('ai/', include('ai.urls')),               # AI predictor API
    path('patients/', include('patients.urls')),   # Patient dashboard & records
    path('reports/', include('reports.urls')),     # Report analyzer
    path('', include('assistant.urls')),           # your existing assistant app (default root)
]

urlpatterns += [
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/login/'), name='logout'),
]
