from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('form.html')

@app.route('/submit_form', methods=['POST'])
def submit_form():
    # Recibir variables del formulario
    name = request.form.get('name')
    email = request.form.get('email')
    address = request.form.get('address')
    date = request.form.get('date')

    # Guardar en un archivo .txt
    with open('form.txt', 'a', encoding='utf-8') as f:
        f.write(f"Nombre: {name}\n")
        f.write(f"Correo: {email}\n")
        f.write(f"Dirección: {address}\n")
        f.write(f"Fecha: {date}\n")
        f.write("-----------------------------\n")

    # Enviar a la página form_result.html
    return render_template(
        'form_result.html',
        name=name,
        email=email,
        address=address,
        date=date
    )

if __name__ == '__main__':
    app.run(debug=True)

print("Hola, este es un mensaje de prueba para verificar que el código se ejecuta correctamente.")