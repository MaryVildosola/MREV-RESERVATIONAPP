from django.urls import path
from . import views

app_name = 'reservation_app'  # enables namespacing, e.g. {% url 'reservation_app:customer_list' %}

urlpatterns = [
    # ---------- CUSTOMER ----------
    path('customers/', views.customer_list, name='customer_list'),
    path('customers/add/', views.customer_create, name='customer_create'),
    path('customers/<int:pk>/', views.customer_detail, name='customer_detail'),
    path('customers/<int:pk>/edit/', views.customer_update, name='customer_update'),
    path('customers/<int:pk>/delete/', views.customer_delete, name='customer_delete'),

    # ---------- TABLE CATEGORY ----------
    path('table-categories/', views.tablecategory_list, name='tablecategory_list'),
    path('table-categories/add/', views.tablecategory_create, name='tablecategory_create'),
    path('table-categories/<int:pk>/', views.tablecategory_detail, name='tablecategory_detail'),
    path('table-categories/<int:pk>/edit/', views.tablecategory_update, name='tablecategory_update'),
    path('table-categories/<int:pk>/delete/', views.tablecategory_delete, name='tablecategory_delete'),

    # ---------- TABLE ----------
    path('tables/', views.table_list, name='table_list'),
    path('tables/add/', views.table_create, name='table_create'),
    path('tables/<int:pk>/', views.table_detail, name='table_detail'),
    path('tables/<int:pk>/edit/', views.table_update, name='table_update'),
    path('tables/<int:pk>/delete/', views.table_delete, name='table_delete'),

    # ---------- RESERVATION STATUS ----------
    path('reservation-statuses/', views.reservationstatus_list, name='reservationstatus_list'),
    path('reservation-statuses/add/', views.reservationstatus_create, name='reservationstatus_create'),
    path('reservation-statuses/<int:pk>/edit/', views.reservationstatus_update, name='reservationstatus_update'),
    path('reservation-statuses/<int:pk>/delete/', views.reservationstatus_delete, name='reservationstatus_delete'),

    # ---------- RESERVATION ----------
    path('reservations/', views.reservation_list, name='reservation_list'),
    path('reservations/add/', views.reservation_create, name='reservation_create'),
    path('reservations/<int:pk>/', views.reservation_detail, name='reservation_detail'),
    path('reservations/<int:pk>/edit/', views.reservation_update, name='reservation_update'),
    path('reservations/<int:pk>/cancel/', views.reservation_cancel, name='reservation_cancel'),

    # ---------- PAYMENT ----------
    path('payments/', views.payment_list, name='payment_list'),
    path('payments/add/', views.payment_create, name='payment_create'),
    path('payments/<int:pk>/', views.payment_detail, name='payment_detail'),
    path('payments/<int:pk>/edit/', views.payment_update, name='payment_update'),
    path('reservations/<int:reservation_pk>/payment/', views.payment_by_reservation, name='payment_by_reservation'),

    # ---------- AUDIT LOG ----------
    path('audit-logs/', views.auditlog_list, name='auditlog_list'),
    path('audit-logs/<int:pk>/', views.auditlog_detail, name='auditlog_detail'),
]