#Esempio facile: https://flask.io/U8SmTFppSYfY
#Sito più complesso: https://trello.com/it/guide/trello-101
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Boolean
from flask_bootstrap import Bootstrap

#TODO Crea la base del sito
# Sidebar: https://getbootstrap.com/docs/5.3/examples/sidebars/
app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

#TODO Aggiungi data e ora per legarli ai task

#TODO Database per i task -con data e ora; -con etichetta colorata per la tipologia
# -badges: https://getbootstrap.com/docs/5.3/examples/badges/
# [opzioni: 'upcoming', 'in progress', 'done']

#TODO Opzioni 'Aggiungi', 'Modifica', 'Completato', 'Elimina'



if __name__ == '__main__':
    app.run(debug=True)