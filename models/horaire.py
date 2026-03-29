from extensions import db

class Horaire(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    jour = db.Column(db.String(20), nullable=False)
    heure_debut = db.Column(db.Time, nullable=False)
    heure_fin = db.Column(db.Time, nullable=False)
    salle = db.Column(db.String(50), nullable=False)
    cours_id = db.Column(db.Integer, db.ForeignKey('cours.id'), nullable=False) 