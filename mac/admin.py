from django.contrib import admin

# Register your models here.

from .models import Blog,Contact,ClientInfo,User

admin.site.register(Blog)
admin.site.register(Contact)
admin.site.register(ClientInfo)
admin.site.register(User)
# admin.site.register(register_details)
