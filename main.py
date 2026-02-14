from flask import Flask, render_template, request, redirect, url_for
from db import *

app = Flask(__name__)

@app.route("/")
def index():
    sections = get_blog_sections()
    return render_template("index.html", sections=sections)


@app.route("/<section_slug>")
def section_page(section_slug):
    sections = get_blog_sections()
    section = get_section_by_slug(section_slug)

    if not section:
        return "Розділ не знайдено", 404

    posts = get_section_posts(section["id"])

    return render_template("section.html", sections=sections, section=section,
                           posts=posts)


@app.route("/add", methods=["GET", "POST"])
def add_post():
    sections = get_blog_sections()

    if request.method == "POST":
        text = request.form["text"]
        image = request.form["image"]
        section_id = int(request.form["section"])
        create_new_post(text, image, section_id)
        section = get_section_by_id(section_id)
        return redirect(url_for("section_page", section_slug=section["slug"]))

    return render_template("add_post.html", sections=sections)

@app.route("/delete/<int:post_id>")
def delete_post(post_id):
    # Отримуємо пост, щоб знати, в який розділ повернутися після видалення
    with get_db() as db:
        post = db.execute("SELECT section_id FROM posts WHERE id = ?", (post_id,)).fetchone()
        if post:
            section = get_section_by_id(post["section_id"])
            delete_post_by_id(post_id)
            return redirect(url_for("section_page", section_slug=section["slug"]))
    return redirect(url_for("index"))





app.run()


