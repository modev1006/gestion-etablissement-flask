from extensions import db

class Classe(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(100), unique=True, nullable=False)
    etudiants = db.relationship('Etudiant', backref='classe', lazy=True)
    cours = db.relationship('Cours', backref='classe', lazy=True) 