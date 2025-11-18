from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def pagina_principal():
    return render_template("paginaPrincipal.html")

@app.route("/ejercicio1", methods=["GET",  "POST"])
def ejercicio1():

    if request.method == "POST":
        nota1 = float(request.form["nota1"])
        nota2 = float(request.form["nota2"])
        nota3 = float(request.form["nota3"])
        asistencia = float(request.form["asistencia"])

        promedio= (nota1 + nota2 + nota3) /3
        mensaje = ""

        if promedio >= 4 and asistencia >= 75:
            mensaje = "Aprobado, Felicidades"
        else:
            mensaje = "Reprobado"

        return render_template("ejercicio1.html",
                               mensaje=mensaje,
                               promedio=promedio)

    return render_template("ejercicio1.html")


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():

    if request.method == "POST":
        nombre1 = request.form["nombre1"]
        nombre2 = request.form["nombre2"]
        nombre3 = request.form["nombre3"]

        largo1 = len(nombre1)
        largo2 = len(nombre2)
        largo3 = len(nombre3)


        if largo1 > largo2 and largo1 > largo3:
            mensaje = f"El nombre con mayor cantidad de caracteres es {nombre1}. El nombre tiene: {largo1} caracteres."
        elif largo2 > largo1 and largo2 > largo3:
            mensaje = f"El nombre con mayor cantidad de caracteres es {nombre2}. El nombre tiene: {largo2} caracteres."
        else:
            mensaje = f"El nombre con mayor cantidad de caracteres es {nombre3}. El nombre tiene: {largo3} caracteres."

        return render_template("ejercicio2.html", mensaje=mensaje)

    return render_template("ejercicio2.html")


if __name__ == "__main__":
    app.run(debug=True)

