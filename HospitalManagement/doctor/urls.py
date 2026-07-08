from django.urls import path
from . import views

urlpatterns = [
    path('add/',views.add_doctor),
    path('',views.get_doctors),
    path('update/<int:id>/',views.update_doctor),
    path('delete/<int:id>/',views.delete_doctor),
]