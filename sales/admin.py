from django.contrib import admin
from .models import Lead, Account, Contact, Deal

admin.site.register(Lead)
admin.site.register(Account)
admin.site.register(Contact)
admin.site.register(Deal)