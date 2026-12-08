from flask import Flask, render_template, request, jsonify
from datetime import datetime
import math
from database import init_db, get_connection

app = Flask(__name__)

# Inicializa o banco de dados SQLite e insere artigos iniciais se estiver vazio
init_db()

MONTHS_PT = [
    "Jan", "Fev", "Mar", "Abr", "Mai", "Jun",
    "Jul", "Ago", "Set", "Out", "Nov", "Dez"
]


def format_date_pt(dt: datetime) -> str:
    return f"{dt.day:02d} {MONTHS_PT[dt.month - 1]} {dt.year}"


def estimate_reading_time(text: str) -> int:
    words = len(text.split())
    return max(1, math.ceil(words / 180))


# --- ROTAS DE PÁGINAS (FRONT-END) ---

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/artigo/<int:post_id>")
def view_post(post_id):
    return render_template("post.html", post_id=post_id)


@app.route("/novo")
def new_post():
    return render_template("novo.html")


# --- ROTAS DA API REST (BACK-END + BANCO DE DADOS) ---

@app.route("/api/posts", methods=["GET"])
def api_get_posts():
    category = request.args.get("category", "").strip()
    search = request.args.get("search", "").strip().lower()

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM posts ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()

    posts = [dict(row) for row in rows]

    if category and category.lower() != "todos":
        posts = [p for p in posts if p["category"].lower() == category.lower()]

    if search:
        posts = [
            p for p in posts
            if search in p["title"].lower()
            or search in p["summary"].lower()
            or search in p["content"].lower()
        ]

    return jsonify(posts)


@app.route("/api/posts/<int:post_id>", methods=["GET"])
def api_get_post(post_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM posts WHERE id = ?", (post_id,))
    row = cursor.fetchone()
    conn.close()

    if row is None:
        return jsonify({"error": "Artigo não encontrado."}), 404

    return jsonify(dict(row))


@app.route("/api/posts", methods=["POST"])
def api_create_post():
    data = request.get_json(silent=True) or {}

    title = (data.get("title") or "").strip()
    category = (data.get("category") or "Artigo").strip()
    author = (data.get("author") or "Autor do Blog").strip()
    summary = (data.get("summary") or "").strip()
    content = (data.get("content") or "").strip()
    cover_url = (data.get("cover_url") or "").strip()

    if not title or not summary or not content:
        return jsonify({
            "error": "Os campos Título, Resumo e Conteúdo são obrigatórios."
        }), 400

    if not cover_url:
        cover_url = "https://images.unsplash.com/photo-1486312338219-ce68d2c6f44d?auto=format&fit=crop&w=1000&q=80"

    reading_time = estimate_reading_time(content)
    created_at = format_date_pt(datetime.now())

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO posts (title, category, author, summary, content, cover_url, reading_time, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (title, category, author, summary, content, cover_url, reading_time, created_at))
    new_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return jsonify({
        "message": "Publicação criada com sucesso!",
        "id": new_id
    }), 201


@app.route("/api/posts/<int:post_id>", methods=["DELETE"])
def api_delete_post(post_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM posts WHERE id = ?", (post_id,))
    deleted = cursor.rowcount
    conn.commit()
    conn.close()

    if deleted == 0:
        return jsonify({"error": "Artigo não encontrado."}), 404

    return jsonify({"message": "Artigo removido com sucesso."})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
