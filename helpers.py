import csv
import datetime
import pytz
import subprocess
import urllib
import uuid

from flask import redirect, render_template, session, Flask
from functools import wraps

app = Flask(__name__)


def login_required(f):
    """
    Decorate routes to require login.

    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get("user_id") is None:
            return redirect("/login")
        return f(*args, **kwargs)
    return decorated_function


def not_logged_in_required(func):
    """
    Decorate routes to require unlogin.

    """
    @wraps(func)
    def decorated_function(*args, **kwargs):
        if 'user_id' in session:
            return redirect('/homepage')  # Redirect to a dashboard page if logged in
        return func(*args, **kwargs)
    return decorated_function


@app.route("/apology")
def apology(message, code=400):
    """Render message as an apology to user."""
    
    return render_template("apology.html", top=code, bottom=message), code

def dict_to_list(temp):
    tasks = []
    for task in temp:
        key = list(task.keys())[0]
        tasks.append(task[key])
    return tasks