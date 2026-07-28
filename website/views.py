from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Curso, Capitulo, Video, Inscripcion
import os
import mercadopago 
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse
from django.utils.crypto import get_random_string
from django.core.mail import send_mail
# Create your views here.

def index(request):
    return render(request,"website/index.html")

from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.shortcuts import render, redirect

def index(request):
    if request.method == "POST":
        try:
            email = request.POST.get("email")
            password = request.POST.get("password")
            usuario = User.objects.get(email=email)
        
            user = authenticate(
                request,
                username=usuario.username,
                password=password)
            if user is None:
                return redirect("index")
        
            login(request,user)
            return redirect("lobby")
        
        except User.DoesNotExist:
            return redirect("index")
    return render(request, "website/index.html")

@login_required
def lobby(request):
    return render(request,"website/lobby.html")

def salir(request):
    logout(request)
    return redirect('index')

def listarcursos(request):
    if not request.user.is_staff:
        return redirect("lobby")
    
    
    cursos = Curso.objects.all()
    return render(request,"website/cursos/listacursos.html",{"cursos":cursos})

def crearcursos(request):
    if request.method == "POST":
        titulo = request.POST.get("titulo")
        descripcion = request.POST.get("descripcion")
        precio = request.POST.get("precio")
        curso = Curso.objects.create(
            
            titulo=titulo,
            descripcion=descripcion,
            precio=precio,
            creador = request.user
        )
        return redirect('listarcursos')
        
        
    
    return render(request,"website/cursos/crearcursos.html")
    
def administrarcurso(request,id):
    curso = Curso.objects.get(id=id)
    capitulos = Capitulo.objects.filter(curso=curso)
    if request.method == "POST":
        titulo = request.POST.get("titulo")
        precio = request.POST.get("precio")
        descripcion = request.POST.get("descripcion")
        
        
        
        curso.titulo = titulo
        curso.descripcion = descripcion
        curso.precio = precio
        curso.save()
        return redirect('listarcursos')

    return render(request,"website/cursos/administrarcursos.html",{"curso":curso,"capitulos": capitulos})

def eliminarcurso(request,id):
    curso = Curso.objects.get(id=id)
    curso.delete()
    return redirect('listarcursos')

def crearcapitulo(request,id):
    curso = Curso.objects.get(id=id)
    if request.method == "POST":
        titulo = request.POST.get("titulo")
        descripcion = request.POST.get("descripcion")
        orden= request.POST.get("orden")
        archivo = request.FILES.getlist("video")
        cap=Capitulo.objects.create(
        curso = curso,
        titulo = titulo,
        descripcion= descripcion,
        orden= orden
        )
        
        if archivo:
            orden_video = cap.videos.count() + 1
            for archivos in archivo:
                nombrevideo = os.path.splitext(archivos.name)[0]
                Video.objects.create(
                capitulo = cap,
                titulo = nombrevideo,
                archivo = archivos,
                orden = orden_video
                )
                orden_video += 1
        
        return redirect('administrarcursos',id=curso.id)
    
    return redirect('administrarcursos',id=curso.id)
    

def editarcapitulo(request,id):
    capituloseleccionado = Capitulo.objects.get(id=id)
    if request.method == "POST":
            capituloseleccionado.titulo = request.POST.get("titulo")
            capituloseleccionado.descripcion = request.POST.get("descripcion")
            capituloseleccionado.orden = request.POST.get("orden")
            
            capituloseleccionado.save()
            
            videos = request.FILES.getlist("evideo")
            orden_video = capituloseleccionado.videos.count() + 1

            for video in videos:

                nombrevideo = os.path.splitext(video.name)[0]

                Video.objects.create(
                capitulo=capituloseleccionado,
                titulo=nombrevideo,
                archivo=video,
                orden=orden_video
                )

                orden_video += 1
            
            return redirect('administrarcursos',id=capituloseleccionado.curso.id)
        
    return redirect('administrarcursos',id=capituloseleccionado.curso.id)

def eliminarcapitulo(request,id):
    capitulo = Capitulo.objects.get(id=id)
    curso_id = capitulo.curso.id  
    capitulo.delete()
    return redirect('administrarcursos',id=curso_id)

def vercursosindex(request):
    cursos = Curso.objects.all()            
    return render(request,"website/cursos/cursos.html",{"cursos":cursos})

def inscribirse(request):

    if request.method == "POST":

        nombre = request.POST.get("nombre")
        correo = request.POST.get("correo")
        curso = get_object_or_404(Curso, id=request.POST.get("curso"))

        inscripcion = Inscripcion.objects.create(
            nombre=nombre,
            correo=correo,
            curso=curso
        )

        sdk = mercadopago.SDK(settings.MERCADOPAGO_ACCESS_TOKEN)

        preference_data = {
            "items": [
                {
                    "title": curso.titulo,
                    "quantity": 1,
                    "currency_id": "CLP",
                    "unit_price": float(curso.precio),
                }
            ],
            "external_reference": str(inscripcion.id),
            "notification_url": "https://sheep-pried-gopher.ngrok-free.dev/webhook/mercadopago/",
            "back_urls": {
                "success": "https://sheep-pried-gopher.ngrok-free.dev/pago/exitoso/",
                "failure": "https://sheep-pried-gopher.ngrok-free.dev/pago/fallido/",
                "pending": "https://sheep-pried-gopher.ngrok-free.dev/pago/pendiente/",
            },
            "auto_return": "approved",
        }

        preference_response = sdk.preference().create(preference_data)
        preference = preference_response["response"]

        print("===================================")
        print("PREFERENCIA CREADA")
        print("Inscripción:", inscripcion.id)
        print("Curso:", curso.titulo)
        print("Alumno:", nombre)
        print("Correo:", correo)
        print("Precio:", curso.precio)
        print("Preference ID:", preference["id"])
        print("===================================")

        return redirect(preference["init_point"])
    
def mostrarusuarios(request):
    usuarios=User.objects.all()
    return render(request,"website/components/lobby/usuarios/gestionusuarios.html",{"usuarios":usuarios})


def cambiarclave(request):
    if request.method == "POST":
        clave1 = request.POST.get("password1")
        clave2 = request.POST.get("password2")
        usuario = get_object_or_404(User,id=request.POST.get("usuario_id"))
        
        if clave1 != clave2:
            messages.error(request,"Las claves no coinciden")
            return redirect("mostrarusuarios")
        
        usuario.set_password(clave1)
        usuario.save()
        
        messages.success(request,"contraseña actualizada")
        return redirect("mostrarusuarios")
    
def cambiaestadousuario(request,id):
        
    usuario=get_object_or_404(User,id=id)
    if request.user.is_authenticated:
        if usuario == request.user:
            messages.error(request, "No puedes desactivar tu propia cuenta.")
        else:
            if usuario.is_active:
                usuario.is_active = False
            else:
                usuario.is_active = True

            usuario.save()
            messages.success(request, "Estado del usuario actualizado correctamente.")
    return redirect("mostrarusuarios")


def eliminarusuario(request,id):
    
    if request.method == "POST":
        usuario = get_object_or_404(User,id=id)
        if usuario == request.user:
            messages.error(request, "No puedes eliminar tu propia cuenta.")
            return redirect("mostrarusuarios")

        usuario.delete()
        messages.success(request, "Usuario eliminado correctamente.")
    
    return redirect("mostrarusuarios")

def crearusuario(request):
    
    if request.method == "POST":
        
        nombre = request.POST.get("nombre")
        apellido = request.POST.get("apellido")
        nombreusuario = request.POST.get("nombreusuario")
        correo = request.POST.get("correo")
        password = request.POST.get("password")
        tipo = request.POST.get("is_staff")=='on'
        
        if User.objects.filter(username=nombreusuario).exists():
            messages.error(request, "Ese nombre de usuario ya existe.")
            return redirect("mostrarusuarios")

        if User.objects.filter(email=correo).exists():
            messages.error(request, "Ese correo ya está registrado.")
            return redirect("mostrarusuarios")
        
        
        
        usuario= User.objects.create_user(
            username = nombreusuario,
            first_name = nombre,
            last_name = apellido,
            email = correo,
            password = password,
            
        )
        usuario.is_staff = tipo
        usuario.is_active = True
        usuario.save()
        
        return redirect("mostrarusuarios")

    return redirect("mostrarusuarios")




@csrf_exempt
def webhook_mercadopago(request):

    sdk = mercadopago.SDK(settings.MERCADOPAGO_ACCESS_TOKEN)

    payment_id = None

    # Webhook nuevo
    if request.GET.get("data.id"):
        payment_id = request.GET.get("data.id")

    # Webhook antiguo
    elif request.GET.get("id") and request.GET.get("topic") == "payment":
        payment_id = request.GET.get("id")

    # Si no es un pago, lo ignoramos
    if payment_id is None:
        return HttpResponse(status=200)

    payment = sdk.payment().get(payment_id)

    if payment["status"] != 200:
        return HttpResponse(status=200)

    datos = payment["response"]

    # Solo nos interesan los pagos aprobados
    if datos.get("status") != "approved":
        return HttpResponse(status=200)

    # Verificar que exista external_reference
    external_reference = datos.get("external_reference")

    if not external_reference:
        return HttpResponse(status=200)

    # Buscar la inscripción
    try:
        inscripcion = Inscripcion.objects.get(id=external_reference)
    except Inscripcion.DoesNotExist:
        return HttpResponse(status=200)

    # Evitar procesar el mismo pago más de una vez
    if inscripcion.estado == "pagado":
        print("⚠ Pago ya procesado anteriormente.")
        return HttpResponse(status=200)

    # Marcar inscripción como pagada
    inscripcion.estado = "pagado"
    inscripcion.id_pago = str(datos["id"])
    inscripcion.save()

    # ==================================================
    # CREAR USUARIO SI NO EXISTE
    # ==================================================

    usuario = User.objects.filter(email=inscripcion.correo).first()

    if usuario is None:

        # Generar contraseña temporal
        password_temporal = get_random_string(10)

        # El username será el mismo correo
        username = inscripcion.correo

        # Crear usuario
        usuario = User.objects.create_user(
            username=username,
            email=inscripcion.correo,
            password=password_temporal,
            first_name=inscripcion.nombre,
            is_active=True,
        )

        print("✓ Usuario creado correctamente")
        print("Username:", usuario.username)

        # Asociar usuario a la inscripción
        inscripcion.usuario = usuario
        inscripcion.save()

        # Correo de bienvenida
        mensaje = f"""
Hola {inscripcion.nombre},

¡Tu pago fue aprobado correctamente!

Ya puedes acceder a la plataforma.

==================================

Correo:
{inscripcion.correo}

Contraseña temporal:
{password_temporal}

==================================

Puedes iniciar sesión utilizando tu correo electrónico.

Te recomendamos cambiar tu contraseña después del primer inicio de sesión.

¡Bienvenido!
"""

        send_mail(
            subject="Acceso a tu curso",
            message=mensaje,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[inscripcion.correo],
            fail_silently=False,
        )

        print("✓ Correo enviado a:", inscripcion.correo)

    else:

        # Si el usuario ya existe, asociarlo a la inscripción
        if inscripcion.usuario is None:
            inscripcion.usuario = usuario
            inscripcion.save()

        print("✓ El usuario ya existía:", usuario.username)

    print("===================================")
    print("PAGO APROBADO")
    print("Inscripción:", inscripcion.id)
    print("Curso:", inscripcion.curso.titulo)
    print("Alumno:", inscripcion.nombre)
    print("Correo:", inscripcion.correo)
    print("Usuario:", usuario.username)
    print("Estado:", inscripcion.estado)
    print("Pago:", inscripcion.id_pago)
    print("===================================")

    return HttpResponse(status=200)