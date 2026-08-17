from django.shortcuts import render, redirect, get_object_or_404
from .models import Customer, TableCategory, Table, ReservationStatus, Reservation, Payment, AuditLog
from .forms import (
    CustomerForm, TableCategoryForm, TableForm,
    ReservationStatusForm, ReservationForm, PaymentForm
)


# ---------- CUSTOMER ----------

def customer_list(request):
    customers = Customer.objects.all()
    return render(request, 'reservation_app/customer_list.html', {'customers': customers})

def customer_detail(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    return render(request, 'reservation_app/customer_detail.html', {'customer': customer})

def customer_create(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('reservation_app:customer_list')
    else:
        form = CustomerForm()
    return render(request, 'reservation_app/customer_form.html', {'form': form})

def customer_update(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == 'POST':
        form = CustomerForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            return redirect('reservation_app:customer_list')
    else:
        form = CustomerForm(instance=customer)
    return render(request, 'reservation_app/customer_form.html', {'form': form})

def customer_delete(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == 'POST':
        customer.delete()
        return redirect('reservation_app:customer_list')
    return render(request, 'reservation_app/customer_confirm_delete.html', {'customer': customer})


# ---------- TABLE CATEGORY ----------

def tablecategory_list(request):
    categories = TableCategory.objects.all()
    return render(request, 'reservation_app/tablecategory_list.html', {'categories': categories})

def tablecategory_detail(request, pk):
    category = get_object_or_404(TableCategory, pk=pk)
    return render(request, 'reservation_app/tablecategory_detail.html', {'category': category})

def tablecategory_create(request):
    if request.method == 'POST':
        form = TableCategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('reservation_app:tablecategory_list')
    else:
        form = TableCategoryForm()
    return render(request, 'reservation_app/tablecategory_form.html', {'form': form})

def tablecategory_update(request, pk):
    category = get_object_or_404(TableCategory, pk=pk)
    if request.method == 'POST':
        form = TableCategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect('reservation_app:tablecategory_list')
    else:
        form = TableCategoryForm(instance=category)
    return render(request, 'reservation_app/tablecategory_form.html', {'form': form})

def tablecategory_delete(request, pk):
    category = get_object_or_404(TableCategory, pk=pk)
    if request.method == 'POST':
        category.delete()
        return redirect('reservation_app:tablecategory_list')
    return render(request, 'reservation_app/tablecategory_confirm_delete.html', {'category': category})


# ---------- TABLE ----------

def table_list(request):
    tables = Table.objects.all()
    return render(request, 'reservation_app/table_list.html', {'tables': tables})

def table_detail(request, pk):
    table = get_object_or_404(Table, pk=pk)
    return render(request, 'reservation_app/table_detail.html', {'table': table})

def table_create(request):
    if request.method == 'POST':
        form = TableForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('reservation_app:table_list')
    else:
        form = TableForm()
    return render(request, 'reservation_app/table_form.html', {'form': form})

def table_update(request, pk):
    table = get_object_or_404(Table, pk=pk)
    if request.method == 'POST':
        form = TableForm(request.POST, instance=table)
        if form.is_valid():
            form.save()
            return redirect('reservation_app:table_list')
    else:
        form = TableForm(instance=table)
    return render(request, 'reservation_app/table_form.html', {'form': form})

def table_delete(request, pk):
    table = get_object_or_404(Table, pk=pk)
    if request.method == 'POST':
        table.delete()
        return redirect('reservation_app:table_list')
    return render(request, 'reservation_app/table_confirm_delete.html', {'table': table})


# ---------- RESERVATION STATUS ----------

def reservationstatus_list(request):
    statuses = ReservationStatus.objects.all()
    return render(request, 'reservation_app/reservationstatus_list.html', {'statuses': statuses})

def reservationstatus_create(request):
    if request.method == 'POST':
        form = ReservationStatusForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('reservation_app:reservationstatus_list')
    else:
        form = ReservationStatusForm()
    return render(request, 'reservation_app/reservationstatus_form.html', {'form': form})

def reservationstatus_update(request, pk):
    status = get_object_or_404(ReservationStatus, pk=pk)
    if request.method == 'POST':
        form = ReservationStatusForm(request.POST, instance=status)
        if form.is_valid():
            form.save()
            return redirect('reservation_app:reservationstatus_list')
    else:
        form = ReservationStatusForm(instance=status)
    return render(request, 'reservation_app/reservationstatus_form.html', {'form': form})

def reservationstatus_delete(request, pk):
    status = get_object_or_404(ReservationStatus, pk=pk)
    if request.method == 'POST':
        status.delete()
        return redirect('reservation_app:reservationstatus_list')
    return render(request, 'reservation_app/reservationstatus_confirm_delete.html', {'status': status})


# ---------- RESERVATION ----------

def reservation_list(request):
    reservations = Reservation.objects.all()

    # Filter by customer (checklist requirement)
    customer_id = request.GET.get('customer')
    if customer_id:
        reservations = reservations.filter(customer_id=customer_id)

    # Filter by date (checklist requirement)
    date = request.GET.get('date')
    if date:
        reservations = reservations.filter(reservation_date=date)

    return render(request, 'reservation_app/reservation_list.html', {'reservations': reservations})

def reservation_detail(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk)
    return render(request, 'reservation_app/reservation_detail.html', {'reservation': reservation})

def reservation_create(request):
    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            reservation = form.save()
            # Audit log entry for creation
            AuditLog.objects.create(
                reservation=reservation,
                action='CREATED',
                performed_by=str(request.user) if request.user.is_authenticated else 'system',
                details=f'Reservation created for {reservation.customer}.'
            )
            return redirect('reservation_app:reservation_list')
    else:
        form = ReservationForm()
    return render(request, 'reservation_app/reservation_form.html', {'form': form})

def reservation_update(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk)
    if request.method == 'POST':
        form = ReservationForm(request.POST, instance=reservation)
        if form.is_valid():
            reservation = form.save()
            AuditLog.objects.create(
                reservation=reservation,
                action='UPDATED',
                performed_by=str(request.user) if request.user.is_authenticated else 'system',
                details='Reservation details updated.'
            )
            return redirect('reservation_app:reservation_list')
    else:
        form = ReservationForm(instance=reservation)
    return render(request, 'reservation_app/reservation_form.html', {'form': form})

def reservation_cancel(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk)
    if request.method == 'POST':
        cancelled_status, _ = ReservationStatus.objects.get_or_create(
            name='CANCELLED',
            defaults={'description': 'Reservation was cancelled.'}
        )
        reservation.status = cancelled_status
        reservation.save()
        AuditLog.objects.create(
            reservation=reservation,
            action='CANCELLED',
            performed_by=str(request.user) if request.user.is_authenticated else 'system',
            details='Reservation was cancelled.'
        )
        return redirect('reservation_app:reservation_list')
    return render(request, 'reservation_app/reservation_confirm_cancel.html', {'reservation': reservation})


# ---------- PAYMENT ----------

def payment_list(request):
    payments = Payment.objects.all()
    return render(request, 'reservation_app/payment_list.html', {'payments': payments})

def payment_detail(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    return render(request, 'reservation_app/payment_detail.html', {'payment': payment})

def payment_create(request):
    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('reservation_app:payment_list')
    else:
        form = PaymentForm()
    return render(request, 'reservation_app/payment_form.html', {'form': form})

def payment_update(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    if request.method == 'POST':
        form = PaymentForm(request.POST, instance=payment)
        if form.is_valid():
            form.save()
            return redirect('reservation_app:payment_list')
    else:
        form = PaymentForm(instance=payment)
    return render(request, 'reservation_app/payment_form.html', {'form': form})

def payment_by_reservation(request, reservation_pk):
    reservation = get_object_or_404(Reservation, pk=reservation_pk)
    payment = getattr(reservation, 'payment', None)
    return render(request, 'reservation_app/payment_detail.html', {'payment': payment, 'reservation': reservation})


# ---------- AUDIT LOG ----------

def auditlog_list(request):
    logs = AuditLog.objects.all()

    # Filter by reservation (checklist requirement)
    reservation_id = request.GET.get('reservation')
    if reservation_id:
        logs = logs.filter(reservation_id=reservation_id)

    return render(request, 'reservation_app/auditlog_list.html', {'logs': logs})

def auditlog_detail(request, pk):
    log = get_object_or_404(AuditLog, pk=pk)
    return render(request, 'reservation_app/auditlog_detail.html', {'log': log})