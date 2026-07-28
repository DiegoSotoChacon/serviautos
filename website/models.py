from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Curso(models.Model):
    
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    precio = models.DecimalField(
        max_digits=10,
        decimal_places=0,
        default=0
    )
    creador = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    
    fecha_creacion = models.DateField(auto_now_add=True)
    
    class Meta:
        ordering = ["fecha_creacion"]
    
    def __str__(self):
        return self.titulo
    
    
class Capitulo(models.Model):
    curso = models.ForeignKey(
        Curso,
        on_delete=models.CASCADE,
        related_name="capitulos")
    
    titulo= models.CharField(max_length=150)
    descripcion= models.TextField(blank=True, null=True)
    orden = models.PositiveIntegerField(default=1)
    
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    
    class Meta:
            ordering = ["orden"]
            
    def __str__(self):
            return self.titulo
        
class Video(models.Model):
    capitulo=models.ForeignKey(
    Capitulo,
    on_delete=models.CASCADE,
    related_name="videos")
        
    titulo= models.CharField(max_length=150)
    orden = models.PositiveIntegerField(default=1)
    archivo=models.FileField(upload_to="videos/", blank=True, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    
    class Meta:
            ordering = ["orden"]

    def __str__(self):
        return self.titulo
    

class Inscripcion(models.Model):

    ESTADOS = (
        ("pendiente", "Pendiente"),
        ("pagado", "Pagado"),
        ("cancelado", "Cancelado"),
    )


    curso = models.ForeignKey(
        "Curso",
        on_delete=models.CASCADE,
        related_name="inscripciones"
    )


    usuario = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )


    nombre = models.CharField(
        max_length=100
    )


    correo = models.EmailField()



    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default="pendiente"
    )


    id_pago = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )


    fecha = models.DateTimeField(
        auto_now_add=True
    )



    def __str__(self):

        return f"{self.nombre} - {self.curso.titulo}"