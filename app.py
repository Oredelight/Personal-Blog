from functools import wraps
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, session, abort
from utils import get_all_articles, get_article_by_id, save_article, delete_article

app = Flask(__name__, template_folder='templates', static_folder='static', static_url_path='/')
app.secret_key = "you-don't-know-it"

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "password12345"

@app.route("/")
def home():
    articles = get_all_articles()
    return render_template("guest/home.html", articles=articles)

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get("admin_logged_in"):
            return redirect(url_for("admin_login"))
        return f(*args, **kwargs)
    return decorated_function

@app.route("/admin")
@admin_required
def admin_dashboard():
    articles = get_all_articles()
    return render_template("admin/dashboard.html", articles=articles)

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session["admin_logged_in"] = True
            return redirect(url_for("admin_dashboard"))
        
        return "Invalid credentials", 401
    
    return render_template("admin/login.html")

@app.route("/admin/logout")
def admin_logout():
    session.clear()
    return redirect(url_for("admin_login"))

@app.route("/admin/new", methods=["GET", "POST"])
@admin_required
def add_article():
    if request.method == "POST":
        title = request.form["title"]
        date_str = request.form["date"]
        content = request.form["content"]
        
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            abort(400)

        article_id = title.lower().replace(" ", "-")
        save_article(article_id, title, content, date_str)

        return redirect(url_for("admin_dashboard"))
    
    return render_template("admin/add_article.html")

@app.route("/admin/edit/<article_id>", methods=["GET", "POST"])
@admin_required
def edit_article(article_id):
    article = get_article_by_id(article_id)

    if article is None:
        abort(404)

    if request.method == "POST":
        title = request.form["title"]
        date_str = request.form["date"]
        content = request.form["content"]

        try:
            datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            abort(400)

        save_article(article_id, title, content, date_str)

        return redirect(url_for("admin_dashboard"))
    
    return render_template("admin/edit_article.html", article=article)

@app.route("/admin/delete/<article_id>", methods=["POST"])
@admin_required
def delete_article_route(article_id):
    delete_article(article_id)
    return redirect(url_for("admin_dashboard"))

@app.route("/articles/<article_id>")
def article(article_id):
    article = get_article_by_id(article_id)

    if article is None:
        abort(404)

    return render_template("guest/article.html", article=article)


if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)