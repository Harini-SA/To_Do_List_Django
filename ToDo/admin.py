from django.contrib import admin
from .models import Task

# Register your models here.
class taskAdmin(admin.ModelAdmin):
    list_display=('title','description','completed','created_at',)
    list_filter=('completed',)
    search_fields=("title",'created_at')
admin.site.register(Task,taskAdmin)    
