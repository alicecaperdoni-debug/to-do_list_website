#Esempio facile: https://flask.io/U8SmTFppSYfY
#Sito più complesso: https://trello.com/it/guide/trello-101
from flask import Flask, render_template, request, redirect, url_for
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Boolean
from flask_bootstrap import Bootstrap
import os
import datetime

#TODO RISOLVI IL PROBLEMA DI BOOTSTRAP5!!!
#TODO --->Aggiungi data e ora per legarli ai task<---

#TODO Database per i task -con data e ora; -con etichetta colorata per la tipologia
# -badges: https://getbootstrap.com/docs/5.3/examples/badges/
# [opzioni: 'upcoming', 'in progress', 'done']

#TODO Opzioni 'Aggiungi', 'Modifica', 'Completato', 'Elimina'

app = Flask(__name__)

SECRET_KEY = os.urandom(32)
app.config['SECRET_KEY'] = SECRET_KEY

Bootstrap(app)

class NewTask(FlaskForm):
    name = StringField('Name of the task', validators=[DataRequired()])
    notes = StringField('Notes')
    date = StringField('Date', validators=[DataRequired()])
    time = StringField('Time', validators=[DataRequired()])
    submit = SubmitField('Submit')

class Base(DeclarativeBase):
    pass
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///to_do_list.db"
db = SQLAlchemy(model_class=Base)
db.init_app(app)

class Tasks(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(250), nullable=False)
    notes: Mapped[str] = mapped_column(String(500))
    date: Mapped[str] = mapped_column(String(250), nullable=False)
    time: Mapped[str] = mapped_column(String(250), nullable=False)

with app.app_context():
    db.create_all()

@app.route('/', methods=['GET', 'POST'])
def home():
    result = db.session.execute(db.select(Tasks))
    tasks = result.scalars().all()
    return render_template('index.html', all_tasks=tasks)

@app.route('/add', methods=['GET', 'POST'])
def add_task():
    task_form = NewTask()
    if task_form.validate_on_submit():
        redirect(url_for('home'))
    else:
        pass
    return render_template('add_task.html', form=task_form)


if __name__ == '__main__':
    app.run(debug=True)