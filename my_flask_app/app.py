from flask import Flask, render_template,redirect,url_for,request
from form import LoginForm
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
db=SQLAlchemy(app)
app.config['SQLALCHEMY_TRACK_MODIFICATION'] = False
app.config['SECRET_KEY'] = '1234'

class User(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    username=db.Column(db.String(80),unique=True,nullable=False)
    password=db.Column(db.String(80),nullable=False)
with app.app_context():
    db.create_all()


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/1")
def home2():
    return render_template("2.html")

@app.route("/login",methods=['GET','POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
       user_repeat = User.query.filter_by(username=form.username.data).first()
       if user_repeat:
        return redirect(url_for("login"))
       new_user = User(
           username=form.username.data,
           password=form.password.data
       )
       db.session.add(new_user)
       db.session.commit()
       print(f"User {new_user.username} logged in")
       return redirect(url_for("home"))
    return render_template("login.html",form=form)
