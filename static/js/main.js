document.addEventListener("DOMContentLoaded", function(){


    const botones = document.querySelectorAll(".btn-inscripcion");


    botones.forEach(function(boton){


        boton.addEventListener("click", function(){


            let cursoId = this.dataset.cursoId;

            let cursoTitulo = this.dataset.cursoTitulo;



            document.getElementById("cursoId").value = cursoId;


            document.getElementById("tituloCursoModal").innerHTML = cursoTitulo;



        });


    });


});

document.addEventListener("DOMContentLoaded", () => {

    const modal = document.getElementById("modalPassword");

    modal.addEventListener("show.bs.modal", (event) => {

        const boton = event.relatedTarget;

        document.getElementById("usuarioId").value = boton.dataset.id;

        document.getElementById("nombreUsuarioPassword").textContent =
            boton.dataset.usuario;

    });

});

const galeriaSwiper = document.querySelector(".galeriaSwiper");

if (galeriaSwiper) {

    new Swiper(".galeriaSwiper", {

        loop: true,

        autoplay: {
            delay: 3000,
            disableOnInteraction: false,
        },

        pagination: {
            el: ".swiper-pagination",
            clickable: true,
        },

        navigation: {
            nextEl: ".swiper-button-next",
            prevEl: ".swiper-button-prev",
        },

        slidesPerView: 1,

        spaceBetween: 20,

        breakpoints: {

            768: {
                slidesPerView: 2,
            },

            992: {
                slidesPerView: 3,
            }

        }

    });

}

const modalEliminar = document.getElementById("modalEliminar");

if (modalEliminar) {

    modalEliminar.addEventListener("show.bs.modal", function (event) {

        const button = event.relatedTarget;

        const id = button.getAttribute("data-id");
        const usuario = button.getAttribute("data-usuario");

        document.getElementById("nombreUsuarioEliminar").textContent = usuario;

        document.getElementById("formEliminar").action =
            "/usuarios/eliminarusuario/" + id + "/";

    });

}