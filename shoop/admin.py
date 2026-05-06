from django.contrib import admin
from shoop.models import Material, Supplier, MaterialSupplier

# Register your models here.
admin.site.register(Material)
admin.site.register(Supplier)
admin.site.register(MaterialSupplier)