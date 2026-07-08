from django.urls import path
from . import views

urlpatterns = [
    path('add/',views.add_patient),
    path('',views.get_patients),
    path('update/<int:id>/',views.update_patient),
    path('delete/<int:id>/',views.delete_patient),
]