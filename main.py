from flask import Flask, render_template, request, redirect, url_for
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String
from flask_bootstrap import Bootstrap5
import os
import datetime as dt

app = Flask(__name__)

SECRET_KEY = os.urandom(32)
app.config['SECRET_KEY'] = SECRET_KEY

Bootstrap5(app)

class NewTask(FlaskForm):
    name = StringField('', validators=[DataRequired()])
    submit = SubmitField('Submit')

class Base(DeclarativeBase):
    pass
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///to_do_list.db"
db = SQLAlchemy(model_class=Base)
db.init_app(app)

class Tasks(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(250), nullable=False)
    done: Mapped[bool] = mapped_column(unique=False, default=False)

with app.app_context():
    db.create_all()

@app.route('/', methods=['GET', 'POST'])
def home():
    # Form per inserimento tasks
    task_form = NewTask()
    if task_form.validate_on_submit():
        new_task = Tasks(
            name=request.form.get('name'),
        )
        db.session.add(new_task)
        db.session.commit()
        return redirect(url_for('home'))
    #Data e ora
    today = dt.datetime.today()
    today_strf = today.strftime("%d/%m/%Y")
    #Modifica dello stato di una task
    result = db.session.execute(db.select(Tasks))
    tasks = result.scalars().all()
    task_id = request.args.get("id", type=int)
    if task_id is not None:
        task = db.get_or_404(Tasks, task_id)
        task.done = not task.done
        db.session.commit()

    return render_template('index.html', all_tasks=tasks, day=today_strf, form=task_form)

@app.route('/delete', methods=['GET', 'POST'])
def delete():
    task_id = request.args.get("id", type=int)
    if task_id is not None:
        task = db.get_or_404(Tasks, task_id)
        db.session.delete(task)
        db.session.commit()
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)