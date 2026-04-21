from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Ruta principal: Información del evento
@app.route('/')
def index():
    evento = {
        "nombre": "TechNova 2026",
        "fecha": "15 de Octubre, 2026",
        "lugar": "Centro de Convenciones Digital, Ciudad Tech",
        "descripcion": "El evento de innovación más esperado del año."
    }
    return render_template('index.html', evento=evento)

# Ruta de registro: Formulario
@app.route('/registro', methods=['GET', 'POST'])
def registro():
    if request.method == 'POST':
        # Aquí procesarías los datos (guardar en BD, enviar correo, etc.)
        nombre = request.form.get('nombre')
        return f"<h1>¡Gracias, {nombre}! Registro completado con éxito.</h1>"
    
    return render_template('registro.html')

if __name__ == '__main__':
    app.run(debug=True)