from django.contrib import admin
from django.urls import path, include
from .views import StudentListView, StudentDetailView, StudentCreateView, StudentUpdateView, StudentDeleteView


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', StudentListView.as_view(), name='student_list'),
    path('<int:pk>/', StudentDetailView.as_view(), name='student_detail'),
    path('add/', StudentCreateView.as_view(), name='student_add'),
    path('<int:pk>/edit/', StudentUpdateView.as_view(), name='student_edit'),
    path('<int:pk>/delete/', StudentDeleteView.as_view(), name='student_delete'),
    
]