from django.shortcuts import render


def home(request):
    """
    Vista principal que muestra la página de inicio.
    """
    context = {
        'mensaje': '¡Bienvenido a Alke Web Base!',
        'descripcion': 'Este es un proyecto Django con la aplicación Core configurada correctamente.',
        'caracteristicas': [
            'Django 5.0+',
            'Aplicación Core integrada',
            'Templates configurados',
            'Archivos estáticos con WhiteNoise',
            'Estilos CSS personalizados',
        ]
    }
    return render(request, 'core/home.html', context)
