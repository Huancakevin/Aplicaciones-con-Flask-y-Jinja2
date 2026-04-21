# 🚀 TechNova 2026 - Plataforma de Eventos

TechNova 2026 es una aplicación web dinámica construida con **Flask** y **Jinja2**. Está diseñada para gestionar la información de una conferencia tecnológica ficticia y permitir el registro de asistentes mediante un formulario interactivo.

## 🛠️ Tecnologías utilizadas

* **Backend:** Python 3.x con [Flask](https://flask.palletsprojects.com/)
* **Frontend:** HTML5, CSS3 (Custom Dark Mode) y Jinja2 (Motor de plantillas)
* **Arquitectura:** Herencia de plantillas (base.html) para modularidad.

## 📁 Estructura del Proyecto

```text
.
├── app.py              # Lógica principal y rutas de Flask
├── static/
│   └── style.css       # Estilos modernos y responsivos
├── templates/
│   ├── base.html       # Estructura maestra del sitio
│   ├── index.html      # Inicio con detalles del evento
│   └── registro.html   # Formulario de inscripción
└── README.md           # Documentación del proyecto
