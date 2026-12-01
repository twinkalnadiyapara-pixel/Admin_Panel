from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from Department.models import Department
from Employee.models import Employee
from Attendance.models import Attendance
from django.contrib import messages
from django.contrib.auth import authenticate, login
from Account.models import Account
from django.contrib.auth.decorators import login_required
from django.contrib.contenttypes.models import ContentType
from django.contrib.auth.models import Permission


@login_required
def Admin_Page(request):

    if not (request.user.is_superadmin or request.user.is_subadmin):
        messages.error(request, "You are not authorized to access this panel.")
        return redirect('login_page')

    Department_Data = Department.objects.all()
    Employee_Data = Employee.objects.all()
    Attendance_Data = Attendance.objects.all()


    return render(request, "Admin/Dashboard.html",{'Department_Data' : Department_Data,'Employee_Data' : Employee_Data, 'Attendance_Data' : Attendance_Data})

def Login_Page(request):

    if request.method == "POST":

        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')

        if not email or not password:
            messages.error(request, "Please enter email and password.")
            return render(request, "Admin/Login_Page.html")

        user = authenticate( request, email=email, password=password )

        if user is None:

            messages.error(request, "Invalid email or password.")

        elif not user.is_active:

            messages.error(request, "Your account is inactive.")

        elif user.is_superadmin or user.is_subadmin:

            login(request, user)

            return redirect('admin')

        else:
            messages.error( request,"You are not authorized to access this panel." )

    return render(request, "Admin/Login_Page.html")


def Department_Insert(request):

    if request.method == "POST":
        try:
            department_name = request.POST.get('department_name')
            department_code = request.POST.get('department_code')
            department_description = request.POST.get('department_description')
            is_active = request.POST.get('is_active') == 'on'

            data_featch = Department(department_name=department_name, department_code=department_code, department_description=department_description, is_active=is_active)
            data_featch.save()

            return redirect('admin')
        except Exception:
            print("An error occurred while adding depatmrnt data.")
            
    return render(request, "Admin/Department/Department_Insert.html")

def Department_Update(request):
     
    Department_Data = Department.objects.all().order_by('department_name')

    department = None

    selected_code = request.GET.get('department_code')

    if selected_code:
        department = get_object_or_404( Department, department_code=selected_code )

    if request.method == "POST":
        try:
            department_code = request.POST.get('department_code')

            department = get_object_or_404(Department, department_code=department_code)

            department.department_name = request.POST.get('department_name')
            department.department_description = request.POST.get('department_description')
            department.is_active = request.POST.get("is_active")== 'on'

            department.save()
            messages.success(request, "Department updated successfully!")

            return redirect('department')
        except Exception:
            print("Department Update Error")


        selected_code = request.GET.get('department_code')

        print("Selected Department Code:", selected_code)

        if selected_code:
            department = get_object_or_404( Department, department_code=selected_code )

            print("Department Found:", department)
            print("Department Name:", department.department_name)


    return render(request, "Admin/Department/Department_Update.html",{'Department_Data' : Department_Data , 'department': department})

def Department_Display(request):

    department_list = Department.objects.all()

    active_count = Department.objects.filter(is_active=True).count()

    inactive_count = Department.objects.filter(is_active=False).count()

    return render(request, "Admin/Department/Department_Display.html",{'department_list' : department_list, 'active_count': active_count,'inactive_count': inactive_count})

def Department_Delete(request):

    Department_Data = Department.objects.all().order_by('department_name')

    # Delete Department
    if request.method == "POST":

        department_code = request.POST.get('department_code')

        department = get_object_or_404(
            Department,
            department_code=department_code
        )

        department.delete()

        return redirect('department_delete')

    # Get selected department
    selected_code = request.GET.get('department_code')

    department = None

    if selected_code:
        department = get_object_or_404( Department, department_code=selected_code )

    context = {
        'Department_Data': Department_Data,
        'department': department
    }

    return render(request,"Admin/Department/Department_Delete.html", context )

def Department_Status(request, department_code):

    if request.method == "POST":

        department = get_object_or_404( Department, department_code=department_code )

        department.is_active = ( request.POST.get('is_active') == "True" )

        department.save()

    return redirect('department_delete')



def Employee_Insert(request):

    Department_Data = Department.objects.all()
    
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        department_id = request.POST.get('department')
        designation = request.POST.get('designation')
        joining_date = request.POST.get('joining_date')
        salary = request.POST.get('salary')
        is_active = request.POST.get('is_active')

        selected_department = get_object_or_404(Department, pk=department_id)
    
        data_featch = Employee(first_name=first_name, last_name=last_name, email=email, phone=phone, department=selected_department, designation=designation, joining_date=joining_date, salary=salary, is_active=is_active)
        data_featch.save()

        return redirect('admin')

    return render(request, "Admin/Employee/Employee_Insert.html", {'Department_Data': Department_Data})

def Employee_Update(request):

    Employee_Data = Employee.objects.all()

    Department_Data = Department.objects.all()

    employee = None

    selected_email = request.GET.get('email')

    if request.method == "POST":

        email = request.POST.get('email')

        employee = get_object_or_404(Employee, email=email)

        employee.first_name = request.POST.get('first_name')
        employee.last_name = request.POST.get('last_name')
        employee.phone = request.POST.get('phone')
        employee.department_id = request.POST.get('department')
        employee.designation = request.POST.get('designation')
        employee.joining_date = request.POST.get('joining_date')
        employee.salary = request.POST.get('salary')
        employee.is_active = request.POST.get('is_active')

        employee.save()

        return redirect('admin')

    if selected_email:

        employee = get_object_or_404( Employee, email=selected_email )
    
    return render(request, "Admin/Employee/Employee_Update.html", {'Employee_Data' : Employee_Data, 'Department_Data': Department_Data,  'employee': employee,
            'selected_email': selected_email})

def Employee_Display(request):

    employee_list = Employee.objects.all()

    return render(request, "Admin/Employee/Employee_Display.html",{'employee_list':employee_list})

def Employee_Delete(request):

    if not request.user.is_superadmin:
        messages.error(request, "Only Super Admin can delete employees.")
        return redirect('admin')

    Employee_Data = Employee.objects.all()

    employee = None

    selected_email = request.GET.get('email')

    if selected_email :
        employee = get_object_or_404(Employee, email = selected_email)

    if request.method == "POST":
    
            employee_email = request.POST.get('email')
    
            employee = get_object_or_404(Employee, email=employee_email)

            employee.delete()

            return redirect('employee_delete')

    return render(request, "Admin/Employee/Employee_Delete.html",{'Employee_Data': Employee_Data, 'employee' : employee})

def Employee_Status(request, employee_id):

    if request.method == "POST":

        employee = get_object_or_404(Employee, id=employee_id )

        employee.is_active = (request.POST.get('is_active') == "True")

        employee.save()

    return redirect('employee_delete')



def Attendance_Insert(request):
    Employee_Data = Employee.objects.all()

    if request.method == "POST":
            employee_id = request.POST.get('employee')
            date = request.POST.get('date')
            check_in = request.POST.get('check_in')
            check_out = request.POST.get('check_out')
            status = request.POST.get('status')
            notes = request.POST.get('notes')

            selected_employee = get_object_or_404(Employee, id=employee_id)

            data_featch = Attendance(employee=selected_employee, date=date, check_in=check_in, check_out=check_out, status=status, notes=notes)
            data_featch.save()

            return redirect('admin')

    return render(request, "Admin/Attendance/Attendance_Insert.html", {'Employee_Data' : Employee_Data})

def Attendance_Update(request):
    Attendance_Data = Attendance.objects.all()

    Employee_Data = Employee.objects.all()

    if request.method == "POST":

        employee_id = request.POST.get('employee')

        selected_employee = get_object_or_404(Attendance, id=employee_id)

        selected_employee.date = request.POST.get('date')
        selected_employee.check_in = request.POST.get('check_in')
        selected_employee.check_out = request.POST.get('check_out')
        selected_employee.status = request.POST.get('status')
        selected_employee.notes = request.POST.get('notes')

        selected_employee.save()

    return render(request, "Admin/Attendance/Attendance_Update.html",{'Attendance_Data' : Attendance_Data, 'Employee_Data' : Employee_Data})

def Attendance_Display(request):

    attendance_list = Attendance.objects.all()

    return render(request, "Admin/Attendance/Attendance_Display.html",{'attendance_list' : attendance_list})

def Attendance_Delete(request):

    Attendance_Data = Attendance.objects.all().order_by('-date')

    Employee_Data = Employee.objects.all().order_by('first_name')

    attendance = None

    selected_employee = request.GET.get('employee')

    if selected_employee :
        attendance = get_object_or_404(Attendance, employee_id = selected_employee)

    if request.method == "POST":
        
                attendance_id = request.POST.get('attendance_id')
        
                attendance = get_object_or_404(Attendance, id =attendance_id)
    
                attendance.delete()
    
                return redirect('attendance_delete')


    return render(request, "Admin/Attendance/Attendance_Delete.html", {'Attendance_Data' : Attendance_Data , 'attendance' : attendance, 'Employee_Data': Employee_Data, 'selected_employee': selected_employee})


def Department_Report(request):

    department_report = Department.objects.all()

    return render(request, "Admin/Report/Department_Report.html",{'department_report' : department_report})

def Employee_Report(request):

    employee_report = Employee.objects.all()

    return render(request, "Admin/Report/Employee_Report.html", {'employee_report' : employee_report})

def Attendance_Report(request):

    attendance_report = Attendance.objects.all()

    return render(request, "Admin/Report/Attendance_Report.html",{'attendance_report' : attendance_report})


def SubAdmin_Insert(request):

    if not request.user.is_authenticated or not request.user.is_superadmin:
        return redirect('login')

    content_type = ContentType.objects.get_for_model(Account)

    available_permissions = Permission.objects.filter(content_type=content_type)

    if request.method == "POST":
        try:
            first_name = request.POST.get('first_name')
            last_name = request.POST.get('last_name')
            username = request.POST.get('username')
            email = request.POST.get('email')
            password = request.POST.get('password')
            selected_permissions = request.POST.getlist('permissions')

            if not all([first_name, last_name, username, email, password]):
                messages.error(request, "Please fill all required fields.")

            elif Account.objects.filter(email=email).exists():
                messages.error(request, "Email already exists!")

            elif Account.objects.filter(username=username).exists():
                messages.error(request, "Username already exists!")

            else:

                permissions = available_permissions.filter(codename__in=selected_permissions)

                if permissions.count() != len(set(selected_permissions)):
                    messages.error(request, "Invalid permission selected.")

                else :

                    # Insert Sub Admin into Account.Account
                    subadmin = Account.objects.create_user( first_name=first_name, last_name=last_name, username=username, email=email, password=password )
                    subadmin.parent = request.user

                    subadmin.is_admin = False
                    subadmin.is_staff = False
                    subadmin.is_superadmin = False
                    subadmin.is_subadmin = True
                    subadmin.is_active = True

                    subadmin.save()
                    subadmin.user_permissions.set(permissions)

                messages.success( request, "Sub Admin created successfully!" )

                return redirect('subuser_display')

        except Exception as e:
            print("Sub User Insert Error:", e)
            messages.error(request, f"Unable to create Sub Admin: {e}")
            
    return render(request, "Admin/SubAdmin/SubAdmin_Insert.html", {'available_permissions': available_permissions})

def SubAdmin_Display(request):

    subadmin_data = Account.objects.filter(is_subadmin=True).order_by('-date_joined')

    return render(request, "Admin/SubUser/SubUser_Display.html", {'subadmin_data': subadmin_data})


def SubUser_Insert(request):

    if not request.user.is_active or not request.user.is_subadmin:
        return redirect('login')

    available_permissions = request.user.user_permissions.all()

    if request.method == "POST":
        try:
            first_name = request.POST.get('first_name')
            last_name = request.POST.get('last_name')
            username = request.POST.get('username')
            email = request.POST.get('email')
            password = request.POST.get('password')

            selected_permissions = request.POST.getlist('permissions')

            if not all([first_name, last_name, username, email, password]):
                messages.error(request, "Please fill all required fields.")

            elif Account.objects.filter(email=email).exists():
                messages.error(request, "Email already exists!")

            elif Account.objects.filter(username=username).exists():
                messages.error(request, "Username already exists!")

            else:

                permissions = available_permissions.filter(id__in=selected_permissions)

                if permissions.count() != len(set(selected_permissions)):

                    messages.error(
                        request,
                        "You cannot assign permissions that you don't have."
                    )

                else :

                    # Insert Sub Admin into Account.Account
                    subuser = Account.objects.create_user( first_name=first_name, last_name=last_name, username=username, email=email, password=password )
                    subuser.parent = request.user

                    subuser.is_admin = False
                    subuser.is_staff = False
                    subuser.is_superadmin = False
                    subuser.is_subadmin = True
                    subuser.is_active = True

                    subuser.save()
                    subuser.user_permissions.set(request.user.user_permissions.all())

                    messages.success( request, "Sub Admin created successfully!" )

                    return redirect('subuser_display')

        except Exception as e:
            print("Sub User Insert Error:", e)
            messages.error(request, f"Unable to create Sub Admin: {e}")
            
    return render(request, "Admin/SubUser/SubUser_Insert.html", {'available_permissions': available_permissions})


def SubUser_Display(request):

    subuser_data = Account.objects.filter( parent=request.user,is_subadmin=True)

    return render(request, "Admin/SubUser/SubUser_Display.html", {'subuser_data': subuser_data})