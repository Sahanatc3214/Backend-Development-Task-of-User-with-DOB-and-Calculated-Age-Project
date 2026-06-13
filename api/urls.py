from  django.urls import path
from .import views

urlpatterns = [
    
    path('details/', views.student_view),
    path('student/<int:pk>/', views.StudentDetails),

    
]