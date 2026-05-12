from flask import Flask

app = Flask(__name__)

@app.route("/bienvenida/<nombre>")
def bienvenida(nombre):
    return '<p>Hola, {}!</p>'.format(nombre)


@app.route("/calculadora")
def lista():
    return '''
    <p><strong>Esta es una API que crea una calculadora básica</strong><p>
    <p>La siguiente lista contiene las operaciones que puedes solicitar</p>
    <ol>
        <li><code>/calculadora/suma/&lt;num1&gt;/&lt;num2&gt;</code> - Recibe dos números y los suma</li>
        <li><code>/calculadora/resta/&lt;num1&gt;/&lt;num2&gt;</code> - Recibe dos números y resta el segundo al primero</li>
        <li><code>/calculadora/multiplicacion/&lt;num1&gt;/&lt;num2&gt;</code> - Recibe dos números y los multiplica</li>
        <li><code>/calculadora/division/&lt;num1&gt;/&lt;num2&gt;</code> - Recibe dos números y divide el primero entre el segundo</li>
        <li><code>/calculadora/potencia/&lt;num1&gt;/&lt;num2&gt;</code> - Recibe dos números y toma el primero como base y como potencia el segundo</li>
    </ol>
    '''

@app.route("/calculadora/suma/<num1>/<num2>")
def suma(num1, num2):
    result = float(num1) + float(num2)
    return '<p>{} + {} = {}</p>'.format(num1, num2, result)

@app.route("/calculadora/resta/<num1>/<num2>")
def resta(num1, num2):
    result = float(num1) - float(num2)
    return '<p>{} - {} = {}</p>'.format(num1, num2, result)

@app.route("/calculadora/multiplicacion/<num1>/<num2>")
def multiplicacion(num1, num2):
    result = float(num1) * float(num2)
    return '<p>{} * {} = {}</p>'.format(num1, num2, result)

@app.route("/calculadora/division/<num1>/<num2>")
def division(num1, num2):
    if float(num2) == 0:
        return '<p>Error: División entre cero</p>'
    result = float(num1) / float(num2)
    return '<p>{} / {} = {}</p>'.format(num1, num2, result)

@app.route("/calculadora/potencia/<num1>/<num2>")
def potencia(num1, num2):
    result = float(num1) ** float(num2)
    return '<p>{} ^ {} = {}</p>'.format(num1, num2, result)

