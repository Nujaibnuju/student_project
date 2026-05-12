from django.urls import path
from . import views

urlpatterns = [
  
    path('get_register/',views.get_register, name='get_register'),
    path('get_login/',views.get_login, name='get_login'),
    path('mentor_dashboard/',views.mentor_dashboard, name='mentor_dashboard'),
    path('student_dashbaord/',views.student_dashbaord, name='student_dashbaord'),
    path('login_student/',views.login_student, name='login_student'),
    path('my_subjects/',views.my_subjects, name='my_subjects'),
    path('mentor_profile/',views.mentor_profile, name='mentor_profile'),
    path('',views.index, name='index'),
    path('add_student/',views.add_student, name='add_student'),
    path('student_list/',views.student_list, name='student_list'),
    path('student_edit/<int:id>/',views.student_edit, name='student_edit'),
   
   
   


    
]