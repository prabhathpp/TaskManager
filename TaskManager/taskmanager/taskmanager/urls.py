"""
URL configuration for taskmanager project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from task import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('task/add',views.AddTaskView.as_view(),name='addtask'),
    path('register/',views.SignUpView.as_view(),name='signup'),
    path('login/',views.LoginView.as_view(),name='login'),
    path('task/list',views.ListTaskView.as_view(),name='listtask'),
    path('task/<int:pk>/detail',views.DetailView.as_view(),name='detailview'),
    path('task/<int:pk>/remove',views.DeleteTaskView.as_view(),name='deletetask'),
    path('task/<int:pk>/update',views.UpdateTaskView.as_view(),name='updatetask'),
    path('logout',views.LogoutView.as_view(),name='logout'),

]
