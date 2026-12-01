from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager,PermissionsMixin
# Create your models here.

class MyAccountManager(BaseUserManager):
    def create_user(self, first_name, last_name, username, email, password=None):
        if not email :
            raise ValueError('User must have an email address')

        if not username:
            raise ValueError('User must have an username')

        user = self.model(
            email = self.normalize_email(email),
            username = username,
            first_name = first_name,
            last_name = last_name,
        )

        user.set_password(password)
        user.is_active = True
        user.save(using=self._db)
        return user

    def create_superuser(self, first_name, last_name, email, username, password):
        user = self.create_user(
            email = self.normalize_email(email),
            username = username,
            password = password,
            first_name = first_name,
            last_name = last_name,
        )
        user.is_admin = True
        user.is_active = True
        user.is_staff = True
        user.is_superadmin = True
        user.is_subadmin = False
        user.save(using=self._db)
        return user

class Account(AbstractBaseUser, PermissionsMixin):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    username = models.CharField(max_length=50)
    email = models.EmailField(max_length=50, unique=True)
    phone_number = models.CharField(max_length=50)

    parent = models.ForeignKey('self', on_delete=models.PROTECT, null=True, blank=True, related_name='children' )

    # required
    date_joined = models.DateTimeField(auto_now_add=True)
    last_login = models.DateTimeField(auto_now_add=True)
    is_admin = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=False)
    is_superadmin = models.BooleanField(default=False)
    is_subadmin = models.BooleanField(default=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username','first_name', 'last_name']

    objects = MyAccountManager()

    class Meta:

        permissions = [

            # 1. Dashboard Permissions
            ("access_dashboard", "Can access dashboard"),
            ("view_dashboard", "Can view dashboard"),

            # 2. Employee Permissions
            ("add_employee", "Can add employee"),
            ("view_employee", "Can view employee"),
            ("change_employee", "Can update employee"),
            ("delete_employee", "Can delete employee"),

            # 3. Attendance Permissions
            ("add_attendance", "Can add attendance"),
            ("view_attendance", "Can view attendance"),
            ("change_attendance", "Can update attendance"),
            ("delete_attendance", "Can delete attendance"),

            # 4. Department Permissions
            ("add_department", "Can add department"),
            ("view_department", "Can view department"),
            ("change_department", "Can update department"),
            ("delete_department", "Can delete department"),

            # 5. Project Permissions
            ("add_project", "Can add project"),
            ("view_project", "Can view project"),
            ("change_project", "Can update project"),
            ("delete_project", "Can delete project"),

            # 6. Task Permissions
            ("add_task", "Can add task"),
            ("view_task", "Can view task"),
            ("change_task", "Can update task"),
            ("delete_task", "Can delete task"),

            # 7. Report Permissions
            ("view_reports", "Can view reports"),
            ("manage_reports", "Can manage reports"),

            # 8. Sub Admin Permissions
            ("add_subadmin", "Can add sub admin"),
            ("view_subadmin", "Can view sub admin"),
            ("change_subadmin", "Can update sub admin"),
            ("delete_subadmin", "Can delete sub admin"),

            # 9. Sub User Permissions
            ("add_subuser", "Can add sub user"),
            ("manage_subusers", "Can manage sub users"),
        ]

    def __str__(self):
        return self.email

    def has_perm(self, perm, obj=None):
        return self.is_admin

    def has_module_perms(self, add_label):
        return True
