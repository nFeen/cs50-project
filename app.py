from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session, jsonify
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash
from datetime import datetime
import json

from helpers import login_required, apology, not_logged_in_required, dict_to_list

app = Flask(__name__)

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

db = SQL("sqlite:///project.db")

@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
@not_logged_in_required
def index():
    return render_template("index.html")


@app.route("/homepage", methods=["GET", "POST"])
@login_required
def homepage():
    if request.method == "POST":

        username = db.execute("SELECT username FROM users WHERE id = ?", session["user_id"])[0]['username']

        action = 'None'

        task_complete = request.form.get("task_complete")
        task_restore = request.form.get("task_restore")
        task_focus = request.form.get("task_focus")
        task_removefocus = request.form.get("task_removefocus")
        task_delete = request.form.get("task_delete")
        task_deletedid = request.form.get("task_deletedid")
        task_completefocus = request.form.get("task_completefocus")
        task_deletefocus = request.form.get("task_deletefocus")
        task_description = request.form.get("task_description")

        if task_complete:
            db.execute("UPDATE tasks SET is_active = 0 WHERE task = ? AND username = ?", task_complete, username)
            action = 'Complete'
        elif task_restore:
            db.execute("UPDATE tasks SET is_active = 1 WHERE task = ? AND username = ?", task_restore, username)
            action = 'Restore'
        elif task_focus:
            db.execute("UPDATE tasks SET is_focus = 1 WHERE task = ? AND username = ?", task_focus, username)
            action = 'Focus'
        elif task_removefocus:
            db.execute("UPDATE tasks SET is_focus = 0 WHERE task = ? AND username = ?", task_removefocus, username)
            action = 'RemoveFocus'
        elif task_delete:
            db.execute("DELETE FROM tasks WHERE task = ? AND username = ?", task_delete, username)
            action = 'Delete'
        elif task_deletedid:
            db.execute("DELETE FROM tasks WHERE task = ? AND username = ?", task_deletedid, username)
            action = 'DeleteToDid'
        elif task_completefocus:
            db.execute("UPDATE tasks SET is_active = 0, is_focus = 0 WHERE task = ? AND username = ?", task_completefocus, username)
            action = 'CompleteFocus'
        elif task_deletefocus:
            db.execute("DELETE FROM tasks WHERE task = ? AND username = ?", task_deletefocus, username)
            action = 'DeleteFocus'
        elif task_description:
            description = db.execute("SELECT description FROM tasks WHERE task = ? AND username = ?", task_description, username)[0]['description']
            return {'task': task_description, 'description': description}
        
        return action
    
    else:

        username = db.execute("SELECT username FROM users WHERE id = ?", session["user_id"])[0]['username']
        do_tasks = db.execute("SELECT task, description FROM tasks WHERE username = ? AND is_active = 1 AND is_focus = 0", username)
        did_tasks = db.execute("SELECT task, description FROM tasks WHERE username = ? AND is_active = 0", username)
        focus_tasks = db.execute("SELECT task, description FROM tasks WHERE username = ? AND is_focus = 1", username)

        return render_template("homepage.html", username=username, do_tasks=do_tasks, did_tasks=did_tasks, focus_tasks=focus_tasks)
    

@app.route("/register", methods=["GET", "POST"])
def register():
    
    session.clear()

    if request.method == "POST":
        usernames = []
        users = db.execute("SELECT username FROM users")
        for user in users:
            usernames.append(user["username"])
        if not request.form.get("username"):
            return apology("No username was entered")
        if request.form.get("username") in usernames:
            return apology("This username already exists")
        if not request.form.get("password"):
            return apology("No password was entered")
        if not request.form.get("confirmation"):
            return apology("No confirmation password was entered")
        if request.form.get("password") != request.form.get("confirmation"):
            return apology("Password and confirmation don't match")

        username = request.form.get("username")
        password_hash = generate_password_hash(request.form.get("password"))

        db.execute("INSERT INTO users (username, hash) VALUES(?, ?)", username, password_hash)

        session["user_id"] = db.execute("SELECT * FROM users WHERE username = ?", username)[0]["id"]

        return redirect("/")
    else:
        return render_template("register.html")
    

@app.route("/login", methods=["GET", "POST"])
def login():

    session.clear()

    if request.method == "POST":

        if not request.form.get("username"):
            return apology("must provide username", 403)

        elif not request.form.get("password"):
            return apology("must provide password", 403)

        rows = db.execute("SELECT * FROM users WHERE username = ?", request.form.get("username"))

        if len(rows) != 1 or not check_password_hash(rows[0]["hash"], request.form.get("password")):
            return apology("invalid username and/or password", 403)

        session["user_id"] = rows[0]["id"]

        return redirect("/")

    else:
        return render_template("login.html")


@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")


@app.route("/create", methods=["GET", "POST"])
@login_required
def create():
    username = db.execute("SELECT username FROM users WHERE id = ?", session["user_id"])[0]['username']
    if request.method == "GET":

        return render_template("create.html", username=username)
    
    else:

        task = request.form.get("task").strip()
        description = request.form.get("description").strip()

        if not task:
            return apology("missing task", 403)
        
        if description:
            db.execute("INSERT INTO tasks (username, task, description, is_active, is_focus) VALUES (?, ?, ?, ?, ?)", username, task, description, 1, 0)
        else:
            db.execute("INSERT INTO tasks (username, task, is_active, is_focus) VALUES (?, ?, ?, ?)", username, task, 1, 0)

        return redirect("/")
    

TASK_UPDATE = 'nothing'
DESCRIPTION = 'nothing'

@app.route("/update", methods=["GET", "POST"])
@login_required
def update():
    global TASK_UPDATE
    global DESCRIPTION
    username = db.execute("SELECT username FROM users WHERE id = ?", session["user_id"])[0]['username']
    if request.method == "POST":

        task_new = request.form.get("task")
        description_new = request.form.get("description")
        
        db.execute("UPDATE tasks SET task = ?, description = ? WHERE task = ? AND username = ? AND description = ?", task_new, description_new, TASK_UPDATE, username, DESCRIPTION)

        return redirect("/homepage")
    else:

        TASK_UPDATE = request.args.get("task_update")
        DESCRIPTION = db.execute("SELECT description FROM tasks WHERE task = ? AND username = ?", TASK_UPDATE, username)[0]['description']

        return render_template("update.html", task_update=TASK_UPDATE, description=DESCRIPTION)

    
if __name__ == '__main__':
    app.run(debug=True)