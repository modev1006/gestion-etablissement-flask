from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, DateField, IntegerField, SelectField, FloatField, TimeField
from wtforms.validators import DataRequired, Length, Email, EqualTo, NumberRange

class LoginForm(FlaskForm):
    username = StringField('Nom d\'utilisateur', validators=[DataRequired()])
    password = PasswordField('Mot de passe', validators=[DataRequired()])
    submit = SubmitField('Connexion')

class RegisterForm(FlaskForm):
    username = StringField('Nom d\'utilisateur', validators=[DataRequired(), Length(min=3, max=25)])
    password = PasswordField('Mot de passe', validators=[DataRequired(), Length(min=6)])
    confirm = PasswordField('Confirmer le mot de passe', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Inscription')

class SearchForm(FlaskForm):
    search = StringField('Recherche')
    submit = SubmitField('Rechercher')

class ClasseForm(FlaskForm):
    nom = StringField('Nom de la classe', validators=[DataRequired()])
    submit = SubmitField('Valider')

class EtudiantForm(FlaskForm):
    nom = StringField('Nom', validators=[DataRequired()])
    prenom = StringField('Prénom', validators=[DataRequired()])
    date_naissance = DateField('Date de naissance', validators=[DataRequired()])
    email = StringField('Email', validators=[DataRequired(), Email()])
    telephone = StringField('Téléphone', validators=[DataRequired()])
    classe_id = SelectField('Classe', coerce=int, validators=[DataRequired()])
    submit = SubmitField('Valider')

class EnseignantForm(FlaskForm):
    nom = StringField('Nom', validators=[DataRequired()])
    prenom = StringField('Prénom', validators=[DataRequired()])
    email = StringField('Email', validators=[DataRequired(), Email()])
    telephone = StringField('Téléphone', validators=[DataRequired()])
    submit = SubmitField('Valider')

class CoursForm(FlaskForm):
    nom = StringField('Nom du cours', validators=[DataRequired()])
    enseignant_id = SelectField('Enseignant', coerce=int, validators=[DataRequired()])
    classe_id = SelectField('Classe', coerce=int, validators=[DataRequired()])
    submit = SubmitField('Valider')

class NoteForm(FlaskForm):
    etudiant_id = SelectField('Étudiant', coerce=int, validators=[DataRequired()])
    cours_id = SelectField('Cours', coerce=int, validators=[DataRequired()])
    valeur = FloatField('Note', validators=[DataRequired(), NumberRange(min=0, max=20)])
    submit = SubmitField('Valider')

class HoraireForm(FlaskForm):
    cours_id = SelectField('Cours', coerce=int, validators=[DataRequired()])
    jour = StringField('Jour', validators=[DataRequired()])
    heure_debut = TimeField('Heure de début', validators=[DataRequired()])
    heure_fin = TimeField('Heure de fin', validators=[DataRequired()])
    salle = StringField('Salle', validators=[DataRequired()])
    submit = SubmitField('Valider')

class PaiementForm(FlaskForm):
    etudiant_id = SelectField('Étudiant', coerce=int, validators=[DataRequired()])
    montant = FloatField('Montant', validators=[DataRequired()])
    mois = StringField('Mois', validators=[DataRequired()])
    submit = SubmitField('Valider') 