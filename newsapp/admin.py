from django.contrib import admin
from . models import Categories,News

# Register your models here.
class Newsadmin(admin.ModelAdmin):
    prepopulated_fields={'slug':['title']}
    list_display=('id','title','category')
    search_fields=('title','category__category')



admin.site.register(Categories)
admin.site.register(News,Newsadmin)