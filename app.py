
from flask import Flask, render_template, request
from calculadora import suma, resta, multiplicacion, dividir

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def inicio():
    resultado = None
    error = None

    if request.method == "POST":
        try:
            numero1 = float(request.form["numero1"])
            numero2 = float(request.form["numero2"])
            operacion = request.form["operacion"]

            if operacion == "suma":
                resultado = suma(numero1, numero2)

            elif operacion == "resta":
                resultado = resta(numero1, numero2)

            elif operacion == "multiplicacion":
                resultado = multiplicacion(numero1, numero2)

            elif operacion == "division":
                resultado = dividir(numero1, numero2)

            else:
                error = "Operacion no valida"

        except ValueError as e:
            if "numero1" in request.form and "numero2" in request.form:
                error = str(e)
            else:
                error = "Ingrese numeros validos"

    return render_template(
        "index.html",
        resultado=resultado,
        error=error
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
