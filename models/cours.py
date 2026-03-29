from extensions import db

class Cours(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(100), nullable=False)
    enseignant_id = db.Column(db.Integer, db.ForeignKey('enseignant.id'), nullable=False)
    classe_id = db.Column(db.Integer, db.ForeignKey('classe.id'), nullable=True)
    notes = db.relationship('Note', backref='cours', lazy=True)
    horaires = db.relationship('Horaire', backref='cours', lazy=True) 