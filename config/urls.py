"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from website import views
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from website.forms import PasswordResetBootstrapForm
from website.forms import PasswordResetBootstrapForm, SetPasswordBootstrapForm

urlpatterns = [
    
    path('admin/', admin.site.urls),
    
    path("",views.index,name="index"),
    path("lobby",views.lobby,name="lobby"),
    path("salir/",views.salir,name="salir"),
    path("listarcursos",views.listarcursos,name="listarcursos"),
    path("cursos/crear/",views.crearcursos,name="crearcursos"),
    path("cursos/administrar/<int:id>/",views.administrarcurso,name="administrarcursos"),
    path("cursos/eliminar/<int:id>/",views.eliminarcurso,name="eliminarcursos"),
    path("cursos/administrar/<int:id>/capitulo/crear/",views.crearcapitulo,name="crearcapitulo"),
    path("cursos/capitulo/<int:id>/editar/",views.editarcapitulo,name="editarcapitulo"),
    path("cursos/capitulo/<int:id>/eliminar/",views.eliminarcapitulo,name="eliminarcapitulo"),
    path("cursos/",views.vercursosindex,name="vercursosindex"),
    path("inscribirse",views.inscribirse,name="inscribirse"),
    path("usuarios",views.mostrarusuarios,name="mostrarusuarios"),
    path("password",views.cambiarclave,name="cambiarclave"),
    path("usuarios/estado/<int:id>/",views.cambiaestadousuario,name="cambiaestadousuario"),
    path("usuarios/eliminarusuario/<int:id>/",views.eliminarusuario,name="eliminarusuario"),
    path("usuarios/crearusuario/",views.crearusuario,name="crearusuario"),
    path(
        "password-reset/",
        auth_views.PasswordResetView.as_view(
            template_name="registration/password_reset_form.html",form_class=PasswordResetBootstrapForm
        ),
        name="password_reset",
    ),

    path(
        "password-reset/done/",
        auth_views.PasswordResetDoneView.as_view(
            template_name="registration/password_reset_done.html"
        ),
        name="password_reset_done",
    ),

    path(
        "reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="registration/password_reset_confirm.html",form_class=SetPasswordBootstrapForm
        ),
        name="password_reset_confirm",
    ),

    path(
        "reset/done/",
        auth_views.PasswordResetCompleteView.as_view(
            template_name="registration/password_reset_complete.html"
        ),
        name="password_reset_complete",
    ),
    
    path(
    "webhook/mercadopago/",
    views.webhook_mercadopago,
    name="webhook_mercadopago",
),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
