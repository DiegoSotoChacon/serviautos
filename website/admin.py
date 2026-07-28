from django.contrib import admin
from .models import Curso, Capitulo,Video, Inscripcion
# Register your models here.

admin.site.register(Curso)
admin.site.register(Capitulo)
admin.site.register(Video)
admin.site.register(Inscripcion)