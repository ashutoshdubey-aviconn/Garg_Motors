from django.urls import path
from .views import login_api, job_list, create_job

urlpatterns = [
    path('login/', login_api),
    path('jobs/', job_list),
    path('jobs/create/', create_job),
]