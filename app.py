import os
from flask import Flask, render_template, redirect, url_for, flash, session, request, abort
from extensions import db, csrf, login_manager
from flask_login import login_user, logout_user, login_required, current_user
from models.user import User
from models.etudiant import Etudiant
from models.enseignant import Enseignant
from models.cours import Cours
from models.note import Note
from models.paiement import Paiement
from models.horaire import Horaire
from models.classe import Classe
from forms import (LoginForm, RegisterForm, EtudiantForm, EnseignantForm, CoursForm, NoteForm, PaiementForm, HoraireForm, SearchForm, ClasseForm)
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'default_secret_key_for_dev')
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'postgresql://postgres:postgres@localhost:5432/ecole_db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialisation extensions
csrf.init_app(app)
db.init_app(app)
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.before_request
def create_tables():
    if not hasattr(app, 'db_created'):
        db.create_all()
        app.db_created = True

@app.route('/')
@login_required
def dashboard():
    nb_etudiants = Etudiant.query.count()
    nb_enseignants = Enseignant.query.count()
    paiements_recents = Paiement.query.order_by(Paiement.date_paiement.desc()).limit(5).all()
    return render_template('dashboard.html', nb_etudiants=nb_etudiants, nb_enseignants=nb_enseignants, paiements_recents=paiements_recents)

# Authentification
@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        if User.query.filter_by(username=form.username.data).first():
            flash('Nom d\'utilisateur déjà pris.', 'danger')
            return redirect(url_for('register'))
        hashed_password = generate_password_hash(form.password.data)
        user = User(username=form.username.data, password=hashed_password)
        db.session.add(user)
        db.session.commit()
        flash('Inscription réussie. Connectez-vous.', 'success')
        return redirect(url_for('login'))
    return render_template('register.html', form=form)

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and check_password_hash(user.password, form.password.data):
            login_user(user)
            flash('Connexion réussie.', 'success')
            return redirect(url_for('dashboard'))
        flash('Identifiants invalides.', 'danger')
    return render_template('login.html', form=form)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Déconnexion réussie.', 'success')
    return redirect(url_for('login'))

# Gestion des étudiants
@app.route('/etudiants', methods=['GET', 'POST'])
@login_required
def etudiants():
    form = SearchForm()
    query = Etudiant.query
    if form.validate_on_submit() and form.search.data:
        query = query.filter(Etudiant.nom.ilike(f"%{form.search.data}%"))
    page = request.args.get('page', 1, type=int)
    etudiants = query.order_by(Etudiant.nom).paginate(page=page, per_page=10)
    return render_template('etudiants.html', etudiants=etudiants, form=form)

@app.route('/etudiants/ajouter', methods=['GET', 'POST'])
@login_required
def ajouter_etudiant():
    form = EtudiantForm()
    form.classe_id.choices = [(c.id, c.nom) for c in Classe.query.order_by(Classe.nom)]
    if form.validate_on_submit():
        etudiant = Etudiant(
            nom=form.nom.data,
            prenom=form.prenom.data,
            date_naissance=form.date_naissance.data,
            email=form.email.data,
            telephone=form.telephone.data,
            classe_id=form.classe_id.data
        )
        db.session.add(etudiant)
        db.session.commit()
        flash('Étudiant ajouté.', 'success')
        return redirect(url_for('etudiants'))
    return render_template('etudiant_form.html', form=form)

@app.route('/etudiants/<int:id>/modifier', methods=['GET', 'POST'])
@login_required
def modifier_etudiant(id):
    etudiant = Etudiant.query.get_or_404(id)
    form = EtudiantForm(obj=etudiant)
    form.classe_id.choices = [(c.id, c.nom) for c in Classe.query.order_by(Classe.nom)]
    if form.validate_on_submit():
        form.populate_obj(etudiant)
        db.session.commit()
        flash('Étudiant modifié.', 'success')
        return redirect(url_for('etudiants'))
    return render_template('etudiant_form.html', form=form, etudiant=etudiant)

@app.route('/etudiants/<int:id>/supprimer', methods=['POST'])
@login_required
def supprimer_etudiant(id):
    etudiant = Etudiant.query.get_or_404(id)
    db.session.delete(etudiant)
    db.session.commit()
    flash('Étudiant supprimé.', 'success')
    return redirect(url_for('etudiants'))

# Gestion des enseignants
@app.route('/enseignants', methods=['GET', 'POST'])
@login_required
def enseignants():
    form = SearchForm()
    query = Enseignant.query
    if form.validate_on_submit() and form.search.data:
        query = query.filter(Enseignant.nom.ilike(f"%{form.search.data}%"))
    page = request.args.get('page', 1, type=int)
    enseignants = query.order_by(Enseignant.nom).paginate(page=page, per_page=10)
    return render_template('enseignants.html', enseignants=enseignants, form=form)

@app.route('/enseignants/ajouter', methods=['GET', 'POST'])
@login_required
def ajouter_enseignant():
    form = EnseignantForm()
    if form.validate_on_submit():
        enseignant = Enseignant(
            nom=form.nom.data,
            prenom=form.prenom.data,
            email=form.email.data,
            telephone=form.telephone.data
        )
        db.session.add(enseignant)
        db.session.commit()
        flash('Enseignant ajouté.', 'success')
        return redirect(url_for('enseignants'))
    return render_template('enseignant_form.html', form=form)

@app.route('/enseignants/<int:id>/modifier', methods=['GET', 'POST'])
@login_required
def modifier_enseignant(id):
    enseignant = Enseignant.query.get_or_404(id)
    form = EnseignantForm(obj=enseignant)
    if form.validate_on_submit():
        form.populate_obj(enseignant)
        db.session.commit()
        flash('Enseignant modifié.', 'success')
        return redirect(url_for('enseignants'))
    return render_template('enseignant_form.html', form=form, enseignant=enseignant)

@app.route('/enseignants/<int:id>/supprimer', methods=['POST'])
@login_required
def supprimer_enseignant(id):
    enseignant = Enseignant.query.get_or_404(id)
    db.session.delete(enseignant)
    db.session.commit()
    flash('Enseignant supprimé.', 'success')
    return redirect(url_for('enseignants'))

# Gestion des cours
@app.route('/cours', methods=['GET', 'POST'])
@login_required
def cours():
    form = SearchForm()
    query = Cours.query
    if form.validate_on_submit() and form.search.data:
        query = query.filter(Cours.nom.ilike(f"%{form.search.data}%"))
    page = request.args.get('page', 1, type=int)
    cours = query.order_by(Cours.nom).paginate(page=page, per_page=10)
    return render_template('cours.html', cours=cours, form=form)

@app.route('/cours/ajouter', methods=['GET', 'POST'])
@login_required
def ajouter_cours():
    form = CoursForm()
    form.enseignant_id.choices = [(e.id, e.nom) for e in Enseignant.query.order_by(Enseignant.nom)]
    form.classe_id.choices = [(c.id, c.nom) for c in Classe.query.order_by(Classe.nom)]
    if form.validate_on_submit():
        cours = Cours(
            nom=form.nom.data,
            enseignant_id=form.enseignant_id.data,
            classe_id=form.classe_id.data
        )
        db.session.add(cours)
        db.session.commit()
        flash('Cours ajouté.', 'success')
        return redirect(url_for('cours'))
    return render_template('cours_form.html', form=form)

@app.route('/cours/<int:id>/modifier', methods=['GET', 'POST'])
@login_required
def modifier_cours(id):
    cours = Cours.query.get_or_404(id)
    form = CoursForm(obj=cours)
    form.enseignant_id.choices = [(e.id, e.nom) for e in Enseignant.query.order_by(Enseignant.nom)]
    form.classe_id.choices = [(c.id, c.nom) for c in Classe.query.order_by(Classe.nom)]
    if form.validate_on_submit():
        form.populate_obj(cours)
        db.session.commit()
        flash('Cours modifié.', 'success')
        return redirect(url_for('cours'))
    return render_template('cours_form.html', form=form, cours=cours)

@app.route('/cours/<int:id>/supprimer', methods=['POST'])
@login_required
def supprimer_cours(id):
    cours = Cours.query.get_or_404(id)
    db.session.delete(cours)
    db.session.commit()
    flash('Cours supprimé.', 'success')
    return redirect(url_for('cours'))

# Gestion des notes
@app.route('/notes', methods=['GET', 'POST'])
@login_required
def notes():
    form = NoteForm()
    form.etudiant_id.choices = [(e.id, e.nom) for e in Etudiant.query.order_by(Etudiant.nom)]
    form.cours_id.choices = [(c.id, c.nom) for c in Cours.query.order_by(Cours.nom)]
    if form.validate_on_submit():
        note = Note(
            etudiant_id=form.etudiant_id.data,
            cours_id=form.cours_id.data,
            valeur=form.valeur.data
        )
        db.session.add(note)
        db.session.commit()
        flash('Note ajoutée.', 'success')
        return redirect(url_for('notes'))
    notes = Note.query.order_by(Note.id.desc()).all()
    return render_template('notes.html', notes=notes, form=form)

@app.route('/notes/<int:id>/modifier', methods=['GET', 'POST'])
@login_required
def modifier_note(id):
    note = Note.query.get_or_404(id)
    form = NoteForm(obj=note)
    form.etudiant_id.choices = [(e.id, e.nom) for e in Etudiant.query.order_by(Etudiant.nom)]
    form.cours_id.choices = [(c.id, c.nom) for c in Cours.query.order_by(Cours.nom)]
    if form.validate_on_submit():
        form.populate_obj(note)
        db.session.commit()
        flash('Note modifiée.', 'success')
        return redirect(url_for('notes'))
    return render_template('note_form.html', form=form, note=note)

@app.route('/notes/<int:id>/supprimer', methods=['POST'])
@login_required
def supprimer_note(id):
    note = Note.query.get_or_404(id)
    db.session.delete(note)
    db.session.commit()
    flash('Note supprimée.', 'success')
    return redirect(url_for('notes'))

# Gestion des horaires
@app.route('/horaires', methods=['GET', 'POST'])
@login_required
def horaires():
    form = HoraireForm()
    form.cours_id.choices = [(c.id, c.nom) for c in Cours.query.order_by(Cours.nom)]
    if form.validate_on_submit():
        horaire = Horaire(
            cours_id=form.cours_id.data,
            jour=form.jour.data,
            heure_debut=form.heure_debut.data,
            heure_fin=form.heure_fin.data,
            salle=form.salle.data
        )
        db.session.add(horaire)
        db.session.commit()
        flash('Horaire ajouté.', 'success')
        return redirect(url_for('horaires'))
    horaires = Horaire.query.order_by(Horaire.jour, Horaire.heure_debut).all()
    return render_template('horaires.html', horaires=horaires, form=form)

@app.route('/horaires/<int:id>/modifier', methods=['GET', 'POST'])
@login_required
def modifier_horaire(id):
    horaire = Horaire.query.get_or_404(id)
    form = HoraireForm(obj=horaire)
    form.cours_id.choices = [(c.id, c.nom) for c in Cours.query.order_by(Cours.nom)]
    if form.validate_on_submit():
        form.populate_obj(horaire)
        db.session.commit()
        flash('Horaire modifié.', 'success')
        return redirect(url_for('horaires'))
    return render_template('horaire_form.html', form=form, horaire=horaire)

@app.route('/horaires/<int:id>/supprimer', methods=['POST'])
@login_required
def supprimer_horaire(id):
    horaire = Horaire.query.get_or_404(id)
    db.session.delete(horaire)
    db.session.commit()
    flash('Horaire supprimé.', 'success')
    return redirect(url_for('horaires'))

# Gestion des paiements
@app.route('/paiements', methods=['GET', 'POST'])
@login_required
def paiements():
    form = PaiementForm()
    form.etudiant_id.choices = [(e.id, e.nom) for e in Etudiant.query.order_by(Etudiant.nom)]
    if form.validate_on_submit():
        paiement = Paiement(
            etudiant_id=form.etudiant_id.data,
            montant=form.montant.data,
            mois=form.mois.data,
            date_paiement=datetime.utcnow()
        )
        db.session.add(paiement)
        db.session.commit()
        flash('Paiement ajouté.', 'success')
        return redirect(url_for('paiements'))
    mois = request.args.get('mois')
    query = Paiement.query
    if mois:
        query = query.filter_by(mois=mois)
    paiements = query.order_by(Paiement.date_paiement.desc()).all()
    return render_template('paiements.html', paiements=paiements, form=form)

@app.route('/paiements/<int:id>/supprimer', methods=['POST'])
@login_required
def supprimer_paiement(id):
    paiement = Paiement.query.get_or_404(id)
    db.session.delete(paiement)
    db.session.commit()
    flash('Paiement supprimé.', 'success')
    return redirect(url_for('paiements'))

# Gestion des classes
@app.route('/classes', methods=['GET', 'POST'])
@login_required
def classes():
    form = ClasseForm()
    if form.validate_on_submit():
        classe = Classe(nom=form.nom.data)
        db.session.add(classe)
        db.session.commit()
        flash('Classe ajoutée.', 'success')
        return redirect(url_for('classes'))
    classes = Classe.query.order_by(Classe.nom).all()
    return render_template('classes.html', classes=classes, form=form)

@app.route('/classes/<int:id>/modifier', methods=['GET', 'POST'])
@login_required
def modifier_classe(id):
    classe = Classe.query.get_or_404(id)
    form = ClasseForm(obj=classe)
    if form.validate_on_submit():
        form.populate_obj(classe)
        db.session.commit()
        flash('Classe modifiée.', 'success')
        return redirect(url_for('classes'))
    return render_template('classe_form.html', form=form, classe=classe)

@app.route('/classes/<int:id>/supprimer', methods=['POST'])
@login_required
def supprimer_classe(id):
    classe = Classe.query.get_or_404(id)
    db.session.delete(classe)
    db.session.commit()
    flash('Classe supprimée.', 'success')
    return redirect(url_for('classes'))

# Erreurs
@app.errorhandler(404)
def not_found(e):
    return render_template('404.html'), 404

@app.errorhandler(403)
def forbidden(e):
    return render_template('403.html'), 403

@app.errorhandler(500)
def server_error(e):
    return render_template('500.html'), 500

if __name__ == '__main__':
    app.run(debug=True) 