# backend/app.py

import os # Necesario para manejar rutas de directorios
from flask import Flask, render_template, request, redirect, url_for, flash
from conexion import obtener_conexion
import pyodbc
from datetime import datetime
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user

# --- CÁLCULO DE RUTAS PERSONALIZADAS ---
# 1. Obtener la ruta base del directorio actual (Backend/)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 2. Calcular la ruta a la carpeta 'templates': Subir un nivel (..) y entrar a Frontend/templates
TEMPLATES_FOLDER = os.path.join(BASE_DIR, '..', 'Frontend', 'templates')

# 3. Calcular la ruta a la carpeta 'static': Subir un nivel (..) y entrar a Frontend/static
STATIC_FOLDER = os.path.join(BASE_DIR, '..', 'Frontend', 'static')

# 4. Inicialización de Flask con las rutas personalizadas
app = Flask(__name__, 
            template_folder=TEMPLATES_FOLDER,
            static_folder=STATIC_FOLDER)

app.secret_key = "cambiala_por_una_muy_segura" 

# --- CONFIGURACIÓN FLASK-LOGIN ---
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login' 
login_manager.login_message = "Por favor, inicie sesión para acceder a esta página."
login_manager.login_message_category = "warning"

class Usuario(UserMixin):
    def __init__(self, id, username, tipo_perfil):
        self.id = id
        self.username = username
        self.tipo_perfil = tipo_perfil
        
    def get_id(self):
        return str(self.id)

@login_manager.user_loader
def load_user(user_id):
    conn = obtener_conexion()
    if not conn:
        return None
    try:
        cur = conn.cursor()
        cur.execute("SELECT idUsuario, Username, TipoPerfil FROM catequesis.Usuario WHERE idUsuario = ?", (int(user_id),))
        user_data = dict_fetch_one(cur)
        if user_data:
            return Usuario(id=user_data['idUsuario'], username=user_data['Username'], tipo_perfil=user_data['TipoPerfil'])
        return None
    except Exception as e:
        print(f"Error al cargar usuario: {e}")
        return None
    finally:
        try:
            conn.close()
        except:
            pass

# --- HELPERS (Utilidades) ---
def dict_fetch_all(cursor):
    columns = [col[0] for col in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]

def dict_fetch_one(cursor):
    row = cursor.fetchone()
    if not row:
        return None
    columns = [col[0] for col in cursor.description]
    return dict(zip(columns, row))

# --- RUTAS DE AUTENTICACIÓN ---

@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
        
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        
        conn = obtener_conexion()
        if not conn:
            flash("Error de conexión al intentar iniciar sesión.", "danger")
            return redirect(url_for('login'))
            
        try:
            cur = conn.cursor()
            cur.execute("""
                SELECT idUsuario, Username, TipoPerfil 
                FROM catequesis.Usuario 
                WHERE Username = ? AND Password = ?
            """, (username, password))
            
            user_data = dict_fetch_one(cur)
            
            if user_data:
                user = Usuario(id=user_data['idUsuario'], username=user_data['Username'], tipo_perfil=user_data['TipoPerfil'])
                login_user(user)
                flash(f"Bienvenido, {user.username}! Perfil: {user.tipo_perfil}", "success")
                next_page = request.args.get('next')
                return redirect(next_page or url_for('index'))
            else:
                flash("Nombre de usuario o contraseña incorrectos.", "danger")
        except Exception as e:
            flash(f"Error en el login: {e}", "danger")
        finally:
            try:
                conn.close()
            except:
                pass
            
    return render_template("login.html")

@app.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Sesión cerrada correctamente.", "success")
    return redirect(url_for('login'))

# --- RUTAS CRUD (Protegidas) ---

# LISTAR
@app.route("/")
@login_required
def index():
    conn = obtener_conexion()
    if not conn:
        flash("Error al conectar a la base de datos.", "danger")
        return render_template("lista_catequizandos.html", catequizandos=[])
    try:
        cur = conn.cursor()
        cur.execute("""
            SELECT c.idCatequizando, c.Nombres, c.Apellidos, c.FechaNacimiento, c.DocumentoIdentidad,
                   c.CasoEspecial, c.idRepresentante, c.idPadrino
            FROM catequesis.Catequizando c
            ORDER BY c.idCatequizando
        """)
        rows = dict_fetch_all(cur)
        for r in rows:
            if r.get("FechaNacimiento"):
                r["FechaNacimiento"] = r["FechaNacimiento"].strftime("%Y-%m-%d")
        return render_template("lista_catequizandos.html", catequizandos=rows)
    except Exception as e:
        flash(f"Error al consultar: {e}", "danger")
        return render_template("lista_catequizandos.html", catequizandos=[])
    finally:
        try:
            conn.close()
        except:
            pass

# CREAR
@app.route("/crear", methods=["GET", "POST"])
@login_required
def crear():
    if request.method == "POST":
        nombres = request.form.get("nombres")
        apellidos = request.form.get("apellidos")
        fecha_nac = request.form.get("fecha_nac")
        documento = request.form.get("documento")
        caso = request.form.get("caso") or None
        idRepresentante = request.form.get("idRepresentante")
        idPadrino = request.form.get("idPadrino") or None

        if not all([nombres, apellidos, fecha_nac, documento, idRepresentante]):
            flash("Por favor complete los campos obligatorios.", "warning")
            return redirect(url_for("crear"))

        try:
            conn = obtener_conexion()
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO catequesis.Catequizando
                (Nombres, Apellidos, FechaNacimiento, DocumentoIdentidad, CasoEspecial, idRepresentante, idPadrino)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (nombres, apellidos, fecha_nac, documento, caso, int(idRepresentante), (int(idPadrino) if idPadrino else None)))
            conn.commit()
            flash("✔ Registro creado con éxito", "success")
            return redirect(url_for("index"))
        except Exception as e:
            flash(f"Error al crear: {e}", "danger")
            return redirect(url_for("crear"))
        finally:
            try:
                conn.close()
            except:
                pass

    return render_template("form_catequizando.html", accion="Crear", datos=None)

# DETALLE
@app.route("/detalle/<int:id>")
@login_required
def detalle(id):
    conn = obtener_conexion()
    if not conn:
        flash("Error al conectar a la base de datos.", "danger")
        return redirect(url_for("index"))
    try:
        cur = conn.cursor()
        cur.execute("SELECT * FROM catequesis.Catequizando WHERE idCatequizando = ?", (id,))
        registro = dict_fetch_one(cur)
        if registro and registro.get("FechaNacimiento"):
            registro["FechaNacimiento"] = registro["FechaNacimiento"].strftime("%Y-%m-%d")
        if not registro:
            flash("Registro no encontrado.", "warning")
            return redirect(url_for("index"))
        return render_template("detalle_catequizando.html", r=registro)
    except Exception as e:
        flash(f"Error al obtener detalle: {e}", "danger")
        return redirect(url_for("index"))
    finally:
        try:
            conn.close()
        except:
            pass

# EDITAR
@app.route("/editar/<int:id>", methods=["GET", "POST"])
@login_required
def editar(id):
    conn = obtener_conexion()
    if not conn:
        flash("Error al conectar a la base de datos.", "danger")
        return redirect(url_for("index"))

    if request.method == "POST":
        nuevos_nombres = request.form.get("nombres")
        nuevos_apellidos = request.form.get("apellidos")
        try:
            cur = conn.cursor()
            cur.execute("""
                UPDATE catequesis.Catequizando
                SET Nombres = ?, Apellidos = ?
                WHERE idCatequizando = ?
            """, (nuevos_nombres, nuevos_apellidos, id))
            conn.commit()
            if cur.rowcount > 0:
                flash("✔ Registro actualizado", "success")
            else:
                flash("❌ No se encontró el ID o no hubo cambios.", "warning")
            return redirect(url_for("detalle", id=id))
        except Exception as e:
            flash(f"Error al actualizar: {e}", "danger")
            return redirect(url_for("editar", id=id))
        finally:
            try:
                conn.close()
            except:
                pass

    # GET -> mostrar formulario con datos
    try:
        cur = conn.cursor()
        cur.execute("SELECT * FROM catequesis.Catequizando WHERE idCatequizando = ?", (id,))
        registro = dict_fetch_one(cur)
        if registro and registro.get("FechaNacimiento"):
            registro["FechaNacimiento"] = registro["FechaNacimiento"].strftime("%Y-%m-%d")
        if not registro:
            flash("Registro no encontrado.", "warning")
            return redirect(url_for("index"))
        return render_template("form_catequizando.html", accion="Editar", datos=registro)
    except Exception as e:
        flash(f"Error al cargar formulario: {e}", "danger")
        return redirect(url_for("index"))
    finally:
        try:
            conn.close()
        except:
            pass

# ELIMINAR
@app.route("/eliminar/<int:id>", methods=["POST"])
@login_required
def eliminar(id):
    try:
        conn = obtener_conexion()
        cur = conn.cursor()
        cur.execute("DELETE FROM catequesis.Catequizando WHERE idCatequizando = ?", (id,))
        conn.commit()
        if cur.rowcount > 0:
            flash("✔ Registro eliminado", "success")
        else:
            flash("❌ No se encontró el ID para eliminar.", "warning")
    except Exception as e:
        flash(f"Error al eliminar: {e}", "danger")
    finally:
        try:
            conn.close()
        except:
            pass
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)