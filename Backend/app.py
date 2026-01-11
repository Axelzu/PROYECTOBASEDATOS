import os
from flask import Flask, render_template, request, redirect, url_for, session
from catequizando_manager import CatequizandoManager
from auth_manager import AuthManager

# =====================================================
# CONFIGURACIÓN DE RUTAS (IMPORTANTE EN TU PROYECTO)
# =====================================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

TEMPLATES_FOLDER = os.path.join(BASE_DIR, '..', 'Frontend', 'templates')
STATIC_FOLDER = os.path.join(BASE_DIR, '..', 'Frontend', 'static')

app = Flask(
    __name__,
    template_folder=TEMPLATES_FOLDER,
    static_folder=STATIC_FOLDER
)

app.secret_key = "clave_secreta"

# =====================================================
# MANAGERS (MongoDB Atlas)
# =====================================================
cateq = CatequizandoManager()
auth = AuthManager()

# =====================================================
# LOGIN
# =====================================================
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = auth.validar(
            request.form.get("usuario"),
            request.form.get("clave")
        )
        if user:
            session["usuario"] = user.get("usuario")
            return redirect(url_for("index"))
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

# =====================================================
# CRUD CATEQUIZANDOS
# =====================================================
@app.route("/")
def index():
    if "usuario" not in session:
        return redirect(url_for("login"))

    return render_template(
        "lista_catequizandos.html",
        catequizandos=cateq.listar()
    )

@app.route("/crear", methods=["GET", "POST"])
def crear():
    if "usuario" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        cateq.crear(request.form)
        return redirect(url_for("index"))

    return render_template("form_catequizando.html")

@app.route("/detalle/<id>")
def detalle(id):
    if "usuario" not in session:
        return redirect(url_for("login"))

    return render_template(
        "detalle_catequizando.html",
        catequizando=cateq.obtener(id)
    )

@app.route("/editar/<id>", methods=["GET", "POST"])
def editar(id):
    if "usuario" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        cateq.actualizar(id, request.form)
        return redirect(url_for("index"))

    return render_template(
        "form_catequizando.html",
        catequizando=cateq.obtener(id)
    )

@app.route("/eliminar/<id>")
def eliminar(id):
    if "usuario" not in session:
        return redirect(url_for("login"))

    cateq.eliminar(id)
    return redirect(url_for("index"))

# =====================================================
# EJECUCIÓN
# =====================================================
if __name__ == "__main__":
    app.run(debug=True)
