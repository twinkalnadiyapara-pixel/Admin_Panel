"""
URL configuration for Admin_Side project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from Admin_Side import views

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('admin/',views.Admin_Page, name='admin'),
    path('login_page',views.Login_Page, name='login_page'),
    path('department_insert',views.Department_Insert, name='department_insert'),
    path('department_update',views.Department_Update, name='department_update'),
    path('department_display',views.Department_Display, name='department_display'),
    path('department_delete',views.Department_Delete, name='department_delete'),
    path('department_status/<str:department_code>/',views.Department_Status,name='department_status'),
    path('employee_insert',views.Employee_Insert, name='employee_insert'),
    path('employee_update',views.Employee_Update, name='employee_update'),
    path('employee_display',views.Employee_Display, name='employee_display'),
    path('employee_delete',views.Employee_Delete, name='employee_delete'),
    path('employee_status/<int:employee_id>/',views.Employee_Status,name='employee_status'),
    path('attendance_insert',views.Attendance_Insert, name='attendance_insert'),
    path('attendance_update',views.Attendance_Update, name='attendance_update'),
    path('attendance_display',views.Attendance_Display, name='attendance_display'),
    path('attendance_delete',views.Attendance_Delete, name='attendance_delete'),
    path('department_report',views.Department_Report, name='department_report'),
    path('employee_report',views.Employee_Report, name='employee_report'),
    path('attendance_report',views.Attendance_Report, name='attendance_report'),
    path('subadmin_insert',views.SubAdmin_Insert, name='subadmin_insert'),
    path('subadmin_display',views.SubAdmin_Display, name='subadmin_display'),
    path('subuser_insert',views.SubUser_Insert, name='subuser_insert'),
    path('subuser_display',views.SubUser_Display, name='subuser_display'),


]
