// frontend/static/js/main.js

document.addEventListener('DOMContentLoaded', function() {
    // 1. Script para el manejo automático de mensajes flash
    
    // Selecciona todos los mensajes flash
    const flashMessages = document.querySelectorAll('.flashes li');

    if (flashMessages.length > 0) {
        // Establece un temporizador para ocultar los mensajes después de 5 segundos
        setTimeout(() => {
            flashMessages.forEach(message => {
                // Aplica una animación o estilo para ocultarlos
                message.style.opacity = '0';
                message.style.transition = 'opacity 0.5s ease-out';
                
                // Opcional: Remover el elemento del DOM después de la transición
                setTimeout(() => {
                    if (message.parentNode) {
                        message.parentNode.removeChild(message);
                    }
                }, 500); // 500ms es el tiempo de la transición
            });
        }, 5000); // 5000ms = 5 segundos
    }

    // 2. Script para la confirmación de formularios de Eliminación
    // Esto es una redundancia ya que la confirmación está en el HTML, 
    // pero es una buena práctica centralizar la lógica aquí.
    const deleteForms = document.querySelectorAll('form[onsubmit*="Eliminar"]');
    
    deleteForms.forEach(form => {
        // Podrías agregar un listener aquí si quisieras reemplazar el 'onsubmit' nativo
        // form.addEventListener('submit', function(event) {
        //     if (!confirm('¿Realmente desea eliminar este registro?')) {
        //         event.preventDefault();
        //     }
        // });
    });
});