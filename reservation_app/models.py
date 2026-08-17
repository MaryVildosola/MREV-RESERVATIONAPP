from django.db import models

# Create your models here.
class Customer(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.first_name} {self.last_name}'


class TableCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)  # FIX: added unique=True per ERD
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Table Categories"

    def __str__(self):
        return self.name


class Table(models.Model):
    table_number = models.CharField(max_length=10, unique=True)
    capacity = models.PositiveIntegerField()
    location = models.CharField(max_length=50)
    is_active = models.BooleanField(default=True)  # FIX: renamed from is_available to match ERD
    category = models.ForeignKey(TableCategory, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.table_number


class ReservationStatus(models.Model):
    name = models.CharField(max_length=100, unique=True)  # note: added unique here too, makes sense for a status lookup
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Reservation Statuses"

    def __str__(self):
        return self.name


class Reservation(models.Model):  # FIX: renamed from duplicate "ReservationStatus" to "Reservation"
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)       # FIX: lowercase field name
    table = models.ForeignKey(Table, on_delete=models.SET_NULL, null=True)  # FIX: lowercase field name
    reservation_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    guests = models.PositiveIntegerField()
    notes = models.TextField(blank=True, null=True)
    status = models.ForeignKey(ReservationStatus, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'Reservation #{self.id} - {self.customer} on {self.reservation_date}'  


class Payment(models.Model):
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE)
    payment_method = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_status = models.CharField(max_length=100)
    paid_at = models.DateTimeField(null=True, blank=True)  
    transaction_ref = models.CharField(max_length=100, unique=True, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    

    def __str__(self):
        return f'Payment for Reservation #{self.reservation.id} - {self.payment_status}'  # FIX: simplified, original crashed-prone with too many refs


class AuditLog(models.Model):
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE)
    action = models.CharField(max_length=100)
    performed_by = models.CharField(max_length=100)
    action_time = models.DateTimeField(auto_now_add=True)
    details = models.TextField(null=True, blank=True)  

    def __str__(self):
        return f'{self.action} on Reservation #{self.reservation.id} at {self.action_time}'
        