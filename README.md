# Alke Web Base

Proyecto base Django con una aplicacion `core` que incluye una vista de bienvenida, templates y archivos estaticos.

## Estructura del Proyecto

```
alke_web_base/
├── manage.py                    # Script de administracion Django
├── pyproject.toml               # Dependencias del proyecto
├── alke_web_base/               # Configuracion principal del proyecto
│   ├── __init__.py
│   ├── settings.py              # Configuracion de Django
│   ├── urls.py                  # URLs principales
│   ├── wsgi.py                  # Punto de entrada WSGI
│   └── asgi.py                  # Punto de entrada ASGI
└── core/                        # Aplicacion Core
    ├── __init__.py
    ├── apps.py                  # Configuracion de la app
    ├── views.py                 # Vistas
    ├── urls.py                  # URLs de la app
    ├── models.py                # Modelos
    ├── admin.py                 # Configuracion del admin
    ├── tests.py                 # Tests
    ├── templates/
    │   └── core/
    │       └── home.html        # Template de bienvenida
    └── static/
        └── core/
            └── style.css        # Estilos CSS
```

## Requisitos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

## Instalacion

### 1. Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/alke_web_base.git
cd alke_web_base
```

### 2. Crear entorno virtual

```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# En Windows:
venv\Scripts\activate

# En macOS/Linux:
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install django whitenoise
```

### 4. Ejecutar migraciones

```bash
python manage.py migrate
```

### 5. Iniciar el servidor de desarrollo

```bash
python manage.py runserver
```

### 6. Acceder a la aplicacion

Abre tu navegador y visita:
- http://127.0.0.1:8000/home/

## Rutas Disponibles

| Ruta | Descripcion |
|------|-------------|
| `/` | Redirige a `/home/` |
| `/home/` | Pagina de bienvenida |

## Comandos Utiles

```bash
# Crear superusuario para acceder al admin
python manage.py createsuperuser

# Acceder al panel de administracion
# http://127.0.0.1:8000/admin/

# Ejecutar tests
python manage.py test

# Detener el servidor
Ctrl + C
```

## Tecnologias Utilizadas

- **Django 5.1** - Framework web de Python
- **WhiteNoise** - Servir archivos estaticos
- **HTML5/CSS3** - Frontend

## Agregar Nuevas Vistas

Para agregar una nueva vista:

1. Crear la funcion en `core/views.py`:
```python
def mi_vista(request):
    return render(request, 'core/mi_template.html')
```

2. Agregar la URL en `core/urls.py`:
```python
path('mi-ruta/', views.mi_vista, name='mi_vista'),
```

3. Crear el template en `core/templates/core/mi_template.html`

## Licencia

Este proyecto es de uso libre para fines educativos y de desarrollo.
