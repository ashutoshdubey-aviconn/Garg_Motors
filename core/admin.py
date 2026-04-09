from django.contrib import admin
from .models import *

admin.site.register(Customer)
admin.site.register(Vehicle)
admin.site.register(Insurance)
admin.site.register(Job)
admin.site.register(Checklist)
admin.site.register(FollowUp)