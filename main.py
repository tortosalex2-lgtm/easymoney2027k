from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>EASY MONEY 2027</title>
<style>
* { box-sizing: border-box; }
body {
    margin: 0;
    font-family: Arial, sans-serif;
    background: #090909;
    color: white;
}
.container {
    max-width: 440px;
    margin: auto;
    padding: 28px 22px;
}
.logo {
    text-align: center;
    color: #e7bd56;
    font-size: 30px;
    font-weight: 900;
    margin-top: 20px;
}
.tag {
    text-align: center;
    color: #c9a74b;
    letter-spacing: 3px;
    font-size: 11px;
    margin-top: 8px;
}
.hero {
    margin-top: 35px;
    padding: 30px 20px;
    border: 1px solid #a98535;
    border-radius: 20px;
    background: linear-gradient(145deg,#222018,#0d0d0d);
    text-align: center;
}
h1 {
    font-size: 32px;
    line-height: 1.15;
}
h1 span { color: #e7bd56; }
p {
    color: #c8c8c8;
    line-height: 1.6;
}
input {
    width: 100%;
    padding: 16px;
    margin: 9px 0;
    border-radius: 10px;
    border: 1px solid #8e7338;
    background: #181818;
    color: white;
    font-size: 16px;
}
button {
    width: 100%;
    padding: 17px;
    margin-top: 15px;
    background: linear-gradient(90deg,#bd9135,#f4d77e);
    color: #111;
    border: none;
    border-radius: 12px;
    font-weight: bold;
    font-size: 16px;
    cursor: pointer;
}
.note {
    font-size: 11px;
    color: #888;
    text-align: center;
    margin-top: 20px;
}
</style>
</head>
<body>
<div class="container">
    <div class="logo">EASY MONEY 2027</div>
    <div class="tag">NUEVAS OPORTUNIDADES CADA DÍA</div>

    <div class="hero">
        <h1>DESCUBRE NUEVAS
        <span>OPORTUNIDADES</span></h1>

        <p>
        Conoce tareas y oportunidades para
        generar ingresos desde casa.
        Infórmate de las condiciones de cada propuesta.
        </p>

        <form action="/contacto" method="POST">
            <input name="nombre" placeholder="Tu nombre"
                   required maxlength="80">
            <input name="telefono" type="tel"
                   placeholder="Tu teléfono"
                   required maxlength="20">
            <label style="font-size:12px;color:#ccc">
                <input type="checkbox" required
                       style="width:auto">
                He leído y acepto la política de privacidad.
            </label>
            <button type="submit">DESCUBRIR OPORTUNIDADES</button>
        </form>
    </div>

    <div class="note">
        EASY MONEY 2027 · Las oportunidades pueden variar.
        No se garantizan ingresos.
    </div>
</div>
</body>
</html>
"""

@app.route("/")
def inicio():
    return render_template_string(HTML)

@app.route("/contacto", methods=["POST"])
def contacto():
    from flask import request, redirect
    nombre = request.form.get("nombre", "").strip()
    telefono = request.form.get("telefono", "").strip()

    if not nombre or not telefono:
        return "Completa los datos correctamente.", 400

    return redirect(
        "https://t.me/Easymoney2027k",
        code=303
    )

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
