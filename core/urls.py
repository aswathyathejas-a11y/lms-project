from django.urls import path

from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('courses/', views.course_list, name='course_list'),

    path('course/<int:id>/', views.course_detail, name='course_detail'),

    path('add-course/', views.add_course, name='add_course'),

]