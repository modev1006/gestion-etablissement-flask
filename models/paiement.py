from extensions import db
from datetime import datetime

class Paiement(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    montant = db.Column(db.Float, nullable=False)
    mois = db.Column(db.String(20), nullable=False)
    date_paiement = db.Column(db.DateTime, default=datetime.utcnow)
    etudiant_id = db.Column(db.Integer, db.ForeignKey('etudiant.id'), nullable=False) 