# FinWise - Gestor de Finanzas Personales

## Instalación y ejecución

### 1. Crear entorno virtual (recomendado)
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

### 2. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 3. Aplicar migraciones
```bash
cd finwise
python manage.py migrate
```

### 4. Crear superusuario (opcional, para admin)
```bash
python manage.py createsuperuser
```

### 5. Ejecutar el servidor
```bash
python manage.py runserver
```

Abre tu navegador en: http://127.0.0.1:8000

## Módulos disponibles
- **Autenticación**: Registro e inicio de sesión (`/usuarios/register/`, `/usuarios/login/`)
- **Ahorros**: Gestionar metas de ahorro (`/ahorro/ahorros_html/`)
- **Presupuesto**: Registrar y controlar presupuestos por categoría (`/presupuesto/`)
- **Divisas**: Conversor de monedas con 40+ divisas (`/divisas/`)

## Correcciones realizadas
1. `forms.py`: `__init__` estaba fuera de la clase `RegistroForm` (indentación rota)
2. `views.py` usuarios: Conflicto de nombre entre `login` importado y función `login` definida
3. `settings.py`: Faltaban `MEDIA_ROOT` y `MEDIA_URL`; añadidos `divisas` y `presupuesto` a `INSTALLED_APPS`
4. `base_public.html`: Estructura HTML malformada (DOCTYPE/html después del navbar)
5. `LOGIN_URL` apuntaba a URL inexistente (`/usuarios/login_html/`)
