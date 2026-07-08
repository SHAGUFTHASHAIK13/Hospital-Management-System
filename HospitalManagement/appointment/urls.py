from django.urls import path
from . import views

urlpatterns = [
    path('add/',views.add_appointment),
    path('',views.get_appointments),
    path('update/<int:id>/',views.update_appointment),
    path('delete/<int:id>/',views.delete_appointment),
]