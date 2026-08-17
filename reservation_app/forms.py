from django import forms
from .models import Customer, TableCategory, Table, ReservationStatus, Reservation, Payment


class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['first_name', 'last_name', 'email', 'phone']
        labels = {
            'first_name': 'First Name',
            'last_name': 'Last Name',
            'email': 'Email Address',
            'phone': 'Phone Number',
        }


class TableCategoryForm(forms.ModelForm):
    class Meta:
        model = TableCategory
        fields = ['name', 'description']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }


class TableForm(forms.ModelForm):
    class Meta:
        model = Table
        fields = ['table_number', 'capacity', 'location', 'is_active', 'category']
        labels = {
            'table_number': 'Table Number',
            'is_active': 'Active',
        }
        widgets = {
            'capacity': forms.NumberInput(attrs={'min': 1}),
        }

    def clean_capacity(self):
        capacity = self.cleaned_data.get('capacity')
        if capacity is not None and capacity <= 0:
            raise forms.ValidationError('Capacity must be a positive number.')
        return capacity


class ReservationStatusForm(forms.ModelForm):
    class Meta:
        model = ReservationStatus
        fields = ['name', 'description', 'is_active']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }


class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = [
            'customer', 'table', 'status',
            'reservation_date', 'start_time', 'end_time',
            'guests', 'notes',
        ]
        labels = {
            'reservation_date': 'Reservation Date',
            'start_time': 'Start Time',
            'end_time': 'End Time',
            'guests': 'Number of Guests',
        }
        widgets = {
            'reservation_date': forms.DateInput(attrs={'type': 'date'}),
            'start_time': forms.TimeInput(attrs={'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'type': 'time'}),
            'guests': forms.NumberInput(attrs={'min': 1}),
            'notes': forms.Textarea(attrs={'rows': 3}),
        }

    def clean_guests(self):
        guests = self.cleaned_data.get('guests')
        if guests is not None and guests <= 0:
            raise forms.ValidationError('Number of guests must be positive.')
        return guests

    def clean(self):
        cleaned_data = super().clean()
        start_time = cleaned_data.get('start_time')
        end_time = cleaned_data.get('end_time')
        table = cleaned_data.get('table')
        guests = cleaned_data.get('guests')

        # Validate end_time is after start_time
        if start_time and end_time and end_time <= start_time:
            raise forms.ValidationError('End time must be later than start time.')

        # Validate guest count against table capacity
        if table and guests:
            if guests > table.capacity:
                raise forms.ValidationError(
                    f'This table only seats {table.capacity} guests, but {guests} were requested.'
                )

        return cleaned_data


class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['reservation', 'payment_method', 'amount', 'payment_status', 'transaction_ref']
        labels = {
            'payment_method': 'Payment Method',
            'payment_status': 'Payment Status',
            'transaction_ref': 'Transaction Reference',
        }
        widgets = {
            'amount': forms.NumberInput(attrs={'min': 0, 'step': '0.01'}),
        }

    def clean_amount(self):
        amount = self.cleaned_data.get('amount')
        if amount is not None and amount < 0:
            raise forms.ValidationError('Amount cannot be negative.')
        return amount