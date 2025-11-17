from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
db = SQLAlchemy(app)
app = Flask(__name__)

class Book(db.Model):
    id = db.Column(db.Interger, primary_key=True)
    name= db.Column(db.String(80), nullable=False)
    description = db.Column(db.string(120))

    def __repr__(self):
        return f"{self.name} - {self.description}"

@app.route('/')
def index():
    return 'Hello!'

@app.route('/books')
def get_books():
    return {"Books": "Book data"}

