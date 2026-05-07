from django.contrib import admin
from .models import GroupEvent, EventCollaborator, EventSubTask

admin.site.register(GroupEvent)
admin.site.register(EventCollaborator)
admin.site.register(EventSubTask)
