from django.db import models
from django.contrib.auth.models import User


# -------------------------------
# 1. Customer
# -------------------------------
class Customer(models.Model):
    name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=15)
    email = models.EmailField(blank=True, null=True)

    state = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    tehsil = models.CharField(max_length=100)
    pin_code = models.CharField(max_length=10)

    def __str__(self):
        return f"{self.name} ({self.mobile})"


# -------------------------------
# 2. Vehicle
# -------------------------------
class Vehicle(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='vehicles')

    registration_no = models.CharField(max_length=20, unique=True)
    chassis_no = models.CharField(max_length=50)
    repair_order_no = models.CharField(max_length=50)

    def __str__(self):
        return self.registration_no


# -------------------------------
# 3. Insurance
# -------------------------------
class Insurance(models.Model):
    vehicle = models.OneToOneField(Vehicle, on_delete=models.CASCADE, related_name='insurance')

    insurance_no = models.CharField(max_length=50)
    company_name = models.CharField(max_length=100)
    renewal_due_date = models.DateField()

    def __str__(self):
        return f"{self.vehicle.registration_no} - {self.company_name}"


# -------------------------------
# 4. Job
# -------------------------------
class Job(models.Model):
    DAMAGE_CHOICES = [
        ('scratch', 'Scratch'),
        ('dent', 'Dents'),
        ('damage', 'Damages'),
        ('accessories', 'Accessories'),
        ('graphine', 'Graphine'),
        ('ppf', 'PPF'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('agreed', 'Customer Agreed'),
        ('not_agreed', 'Not Agreed'),
        ('completed', 'Completed'),
    ]

    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name='jobs')

    damage_type = models.CharField(max_length=20, choices=DAMAGE_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    assigned_to = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Job {self.id} - {self.vehicle.registration_no}"


# -------------------------------
# 5. Checklist (When Agreed)
# -------------------------------
class Checklist(models.Model):
    job = models.OneToOneField(Job, on_delete=models.CASCADE, related_name='checklist')

    parts_amount = models.FloatField()
    labour_charges = models.FloatField()
    discount = models.FloatField(default=0)

    approved_by_admin = models.BooleanField(default=False)

    def total_amount(self):
        return self.parts_amount + self.labour_charges - self.discount


# -------------------------------
# 6. FollowUp (When Not Agreed)
# -------------------------------
class FollowUp(models.Model):
    job = models.OneToOneField(Job, on_delete=models.CASCADE, related_name='followup')

    reason = models.TextField()
    followup_date = models.DateField()

    def __str__(self):
        return f"FollowUp for Job {self.job.id}"