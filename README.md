# Gestion des Établissements Scolaires (Flask)

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-2.x-lightgrey.svg)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-13+-blue.svg)

Une application web complète de gestion d'établissements scolaires, développée avec Python, Flask et PostgreSQL. Ce projet offre une architecture professionnelle pour la gestion des entités scolaires telles que les étudiants, les enseignants, les cours, les notes et les paiements.

## 🚀 Fonctionnalités Principales

- **Authentification et Sécurité** : Inscription, connexion et déconnexion sécurisées avec mots de passe hachés. Protection CSRF complète.
- **Gestion des Étudiants et Enseignants** : Création, modification, consultation et suppression de profils (CRUD complet).
- **Organisation Pédagogique** : Gestion des classes, des cours et des horaires.
- **Suivi Scolaire** : Attribution et suivi des notes par étudiant et par cours.
- **Suivi Financier** : Enregistrement et suivi des paiements des frais de scolarité.
- **Tableau de Bord Administratif** : Vue d'ensemble des statistiques de l'établissement (nombre d'étudiants, d'enseignants, derniers paiements).
- **Interface Utilisateur** : Navigation claire, formulaires validés, recherche multicritères et pagination fonctionnelles.

## 🛠️ Technologies Utilisées

- **Backend** : Python, [Flask](https://flask.palletsprojects.com/)
- **Base de Données** : PostgreSQL, Flask-SQLAlchemy (ORM)
- **Formulaires & Sécurité** : Flask-WTF, Werkzeug (Hachage), Flask-Login
- **Frontend** : Flask-Bootstrap, HTML5, CSS3

## 📦 Prérequis

- **Python** 3.8 ou supérieur
- **PostgreSQL** installé et en cours d'exécution

## ⚙️ Installation et Déploiement

### 1. Cloner le dépôt

```bash
git clone <votre-url-de-depot>
cd <le-dossier-du-projet>
```

### 2. Créer un environnement virtuel (Recommandé)

```bash
# Sous Windows
python -m venv venv
venv\Scripts\activate

# Sous Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Configuration

L'application utilise des variables d'environnement pour la configuration. 
Créez une base de données PostgreSQL (par exemple `ecole_db`), puis définissez les variables système :

```bash
# Sous Linux/Mac
export DATABASE_URL="postgresql://utilisateur:mot_de_passe@localhost:5432/ecole_db"
export SECRET_KEY="votre_cle_secrete"

# Sous Windows (Invite de commandes)
set DATABASE_URL="postgresql://utilisateur:mot_de_passe@localhost:5432/ecole_db"
set SECRET_KEY="votre_cle_secrete"

# Sous Windows (PowerShell)
$env:DATABASE_URL="postgresql://utilisateur:mot_de_passe@localhost:5432/ecole_db"
$env:SECRET_KEY="votre_cle_secrete"
```

*(Si `DATABASE_URL` n'est pas définie, l'application tentera de se connecter avec l'utilisateur par défaut `postgres`.)*

### 5. Démarrer l'application

Les tables de la base de données se nettoient/créent automatiquement au lancement grâce à SQLAlchemy.

```bash
python app.py
```

L'application sera accessible sur [http://127.0.0.1:5000/](http://127.0.0.1:5000/).

## 🔒 Sécurité et Bonnes Pratiques

- Les mots de passe ne sont **jamais stockés en clair** en base de données (hachage bcrypt via Werkzeug).
- Des jetons **CSRF** (Cross-Site Request Forgery) protègent les formulaires de l'application.
- Un `.gitignore` professionnel assure que les fichiers locaux (environnements virtuels, caches, fichiers sensibles) ne sont pas inclus dans les commits.

---

*Projet professionnel de gestion d'établissement académique.*