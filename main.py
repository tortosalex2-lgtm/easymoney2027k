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
    background:
        radial-gradient(ellipse at top, #49330d 0%, #171006 35%, #050505 75%);
    color: white;
    min-height: 100vh;
}

.container {
    width: 100%;
    max-width: 760px;
    margin: auto;
    padding: 35px 20px;
}

.hero {
    text-align: center;
    padding: 45px 25px;
    border: 1px solid rgba(238, 190, 75, 0.55);
    border-radius: 24px;
    background: linear-gradient(145deg, #211a0d, #090909 65%);
    box-shadow: 0 0 45px rgba(218, 164, 48, 0.12);
}

.symbol {
    color: #f3c65e;
    font-size: 38px;
    margin-bottom: 12px;
}

.logo {
    font-size: clamp(35px, 8vw, 58px);
    font-weight: 900;
    letter-spacing: 2px;
    color: #f5d477;
    text-shadow: 0 3px 20px rgba(240, 183, 53, 0.3);
}

.year {
    font-size: clamp(48px, 10vw, 75px);
    font-weight: 900;
    color: #d99d25;
    line-height: 1;
    margin-bottom: 20px;
}

.line {
    width: 90px;
    height: 3px;
    background: #e8b94f;
    margin: 20px auto;
    border-radius: 5px;
}

.subtitle {
    color: #f0d38b;
    font-size: 15px;
    letter-spacing: 2px;
    line-height: 1.7;
}

.description {
    color: #c9c4b8;
    font-size: 16px;
    line-height: 1.7;
    margin: 22px auto;
    max-width: 500px;
}

.features {
    display: flex;
    justify-content: center;
    gap: 25px;
    flex-wrap: wrap;
    margin: 32px 0;
}

.feature {
    width: 125px;
    color: #e8c66f;
    font-size: 14px;
    line-height: 1.5;
}

.feature-icon {
    font-size: 30px;
    margin-bottom: 9px;
}

.form-box {
    max-width: 440px;
    margin: 25px auto 0;
}

input[type="text"],
input[type="tel"] {
    width: 100%;
    padding: 17px;
    margin: 8px 0;
    background: #171717;
    border: 1px solid #80652e;
    border-radius: 12px;
    color: white;
    font-size: 16px;
    outline: none;
}

input:focus {
    border-color: #f4ca64;
    box-shadow: 0 0 12px rgba(244, 202, 100, 0.15);
}

label {
    display: block;
    text-align: left;
    color: #aaa;
    font-size: 12px;
    margin: 12px 0;
}

button {
    width: 100%;
    padding: 18px;
    margin-top: 12px;
    border: none;
    border-radius: 13px;
    background: linear-gradient(90deg, #bd8420, #ffe18a, #dba52e);
    color: #171006;
    font-size: 17px;
    font-weight: 900;
    letter-spacing: 1px;
    cursor: pointer;
    box-shadow: 0 5px 25px rgba(226, 173, 55, 0.2);
    transition: 0.2s;
}

button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 30px rgba(226, 173, 55, 0.35);
}

.footer {
    text-align: center;
    color: #777;
    font-size: 11px;
    line-height: 1.7;
    margin-top: 28px;
}

@media (max-width: 480px) {
    .container {
        padding: 18px 12px;
    }

    .hero {
        padding: 35px 17px;
    }

    .features {
        gap: 12px;
    }

    .feature {
        width: 95px;
        font-size: 12px;
    }
}
</style>
</head>

<body>
<div class="container">
    <main class="hero">

        <div class="symbol">✦</div>

        <div class="logo">EASY MONEY</div>
        <div class="year">2027</div>

        <div class="line"></div>

        <div class="subtitle">
            DESCUBRE NUEVAS OPORTUNIDADES
        </div>

        <p class="description">
            Conoce diferentes propuestas y oportunidades.
            Infórmate de cómo funciona cada una y descubre
            si alguna encaja contigo.
        </p>

        <div class="features">
            <div class="feature">
                <div class="feature-icon">✧</div>
                Información clara
            </div>

            <div class="feature">
                <div class="feature-icon">◈</div>
                Nuevas propuestas
            </div>

            <div class="feature">
                <div class="feature-icon">➤</div>
                Acceso a Telegram
            </div>
        </div>

        <div class="line"></div>

        <form class="form-box" action="/contacto" method="POST">

            <input type="text"
                   name="nombre"
                   placeholder="Tu nombre"
                   required
                   maxlength="80">

            <input type="tel"
                   name="telefono"
                   placeholder="Tu teléfono"
                   required
                   maxlength="20">

            <label>
                <input type="checkbox" required>
                Acepto continuar para conocer las oportunidades.
            </label>

            <button type="submit">
                DESCUBRIR OPORTUNIDADES&nbsp; →
            </button>
        </form>

    </main>

    <footer class="footer">
        EASY MONEY 2027<br>
        Las oportunidades y sus condiciones pueden variar.
        No se garantizan ingresos.
    </footer>
</div>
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
