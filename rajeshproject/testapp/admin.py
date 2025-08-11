from django.contrib import admin

# Register your models here.
from testapp.models import rajesh
class rajeshAdmin(admin.ModelAdmin):
    list_display=['name','village','state','phoneno']
admin.site.register(rajesh,rajeshAdmin)
