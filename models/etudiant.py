from extensions import db

class Etudiant(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(100), nullable=False)
    prenom = db.Column(db.String(100), nullable=False)
    date_naissance = db.Column(db.Date, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    telephone = db.Column(db.String(20), nullable=False)
    classe_id = db.Column(db.Integer, db.ForeignKey('classe.id'), nullable=True)
    paiements = db.relationship('Paiement', backref='etudiant', lazy=True)
    notes = db.relationship('Note', backref='etudiant', lazy=True) 