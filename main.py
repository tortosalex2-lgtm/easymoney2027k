from flask import Flask, render_template_string, request, redirect

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>EASY MONEY 2027</title>

<style>
* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

body {
    font-family: Arial, sans-serif;
    background: #071b25;
    color: white;
}

.hero {
    min-height: 100vh;
    position: relative;
    display: flex;
    align-items: center;
    padding: 35px 20px;
    background:
        linear-gradient(90deg, rgba(3,18,27,.88), rgba(3,18,27,.35)),
        url("https://images.unsplash.com/photo-1572331165267-854da2b10ccc")
        center/cover no-repeat;
}

.container {
    width: 100%;
    max-width: 1100px;
    margin: auto;
}

nav {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 65px;
}

.logo {
    font-size: 25px;
    font-weight: 900;
    letter-spacing: 2px;
}

.logo span {
    color: #e9c477;
}

.tag {
    font-size: 12px;
    letter-spacing: 2px;
    color: #f0d99e;
}

.content {
    max-width: 590px;
}

.eyebrow {
    color: #e9c477;
    letter-spacing: 4px;
    font-size: 12px;
    font-weight: bold;
    margin-bottom: 20px;
}

h1 {
    font-size: clamp(40px, 7vw, 70px);
    line-height: 1.05;
    margin-bottom: 22px;
}

h1 span {
    color: #e9c477;
}

.description {
    color: #e4e9ec;
    font-size: 17px;
    line-height: 1.7;
    max-width: 490px;
    margin-bottom: 30px;
}

.panel {
    background: rgba(5, 23, 31, .88);
    border: 1px solid rgba(233,196,119,.55);
    border-radius: 20px;
    padding: 25px;
    max-width: 450px;
    backdrop-filter: blur(12px);
    box-shadow: 0 20px 60px rgba(0,0,0,.35);
}

.panel h2 {
    font-size: 21px;
    margin-bottom: 8px;
}

.panel p {
    color: #c5d0d5;
    font-size: 13px;
    line-height: 1.5;
    margin-bottom: 16px;
}

input:not([type="checkbox"]) {
    width: 100%;
    padding: 16px;
    margin-bottom: 12px;
    border-radius: 9px;
    border: 1px solid #53656c;
    background: #102b36;
    color: white;
    font-size: 15px;
}

input::placeholder {
    color: #b6c1c5;
}

label {
    font-size: 12px;
    color: #d7dfe2;
    line-height: 1.5;
}

button {
    width: 100%;
    padding: 17px;
    margin-top: 17px;
    border: none;
    border-radius: 9px;
    background: linear-gradient(100deg, #c69b50, #f3dfa9);
    color: #14232a;
    font-weight: 900;
    font-size: 14px;
    letter-spacing: 1px;
    cursor: pointer;
}

button:hover {
    filter: brightness(1.1);
}

.footer {
    color: #c1cdd1;
    font-size: 11px;
    text-align: center;
    margin-top: 30px;
}

@media (max-width: 600px) {
    nav {
        margin-bottom: 45px;
    }

    .tag {
        display: none;
    }

    .hero {
        padding: 25px 18px;
        background-position: center;
    }

    .panel {
        padding: 21px;
    }

    .description {
        font-size: 15px;
    }
}
</style>
</head>

<body>
<section class="hero">
<div class="container">

<nav>
    <div class="logo">EASY MONEY <span>2027</span></div>
    <div class="tag">NUEVAS OPORTUNIDADES</div>
</nav>

<div class="content">
    <div class="eyebrow">UNA NUEVA FORMA DE DESCUBRIR OPORTUNIDADES</div>

    <h1>
        TU PRÓXIMO<br>
        <span>COMIENZO</span><br>
        EMPIEZA AQUÍ
    </h1>

    <p class="description">
        Descubre propuestas, tareas y oportunidades
        que puedes conocer desde cualquier lugar.
        Infórmate y descubre qué opciones existen para ti.
    </p>

    <div class="panel">
        <h2>Descubre las oportunidades</h2>
        <p>Déjanos tus datos para continuar y conocer más información.</p>

        <form action="/contacto" method="POST">
            <input name="nombre" placeholder="Tu nombre"
                   required maxlength="80">

            <input name="telefono" type="tel"
                   placeholder="Tu teléfono"
                   required maxlength="20">

            <label>
                <input type="checkbox" required>
                Acepto continuar y ser dirigido al canal de Telegram.
            </label>

            <button type="submit">
                DESCUBRIR OPORTUNIDADES →
            </button>
        </form>
    </div>
</div>

<div class="footer">
    EASY MONEY 2027 · Las oportunidades pueden variar.
    No se garantizan ingresos.
</div>

</div>
</section>
</body>
</html>
"""

@app.route("/")
def inicio():
    return render_template_string(HTML)

@app.route("/contacto", methods=["POST"])
def contacto():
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
