# 🎓 TP Django - MonProjet

## 📋 Résumé du Projet

Ce projet Django contient :
-3 vues fonctionnelles (Accueil, À propos, Contact)
- Système de templates avec héritage (base.html)
- Navigation entre les pages
- Fichiers statiques (CSS, images)
- Design responsive et moderne

##  Structure du Projet



##  Installation et Lancement

### 1. Activer l'environnement virtuel


### 2. Installer les dépendances


### 3. Lancer le serveur

### 4. Accéder au site



## Pages Disponibles

| Page | URL | Description |
|------|-----|-------------|
| Accueil | `/` | Page d'accueil avec présentation |
| À propos | `/a-propos/` | Informations sur le projet |
| Contact | `/contact/` | Formulaire de contact |

##  Fonctionnalités Implémentées

###  Configuration (settings.py)
-  Application 'monapp' ajoutée à INSTALLED_APPS
-  Configuration des templates
-  Configuration des fichiers statiques
-  Langue : Français (fr-fr)
- Fuseau horaire : Europe/Paris

###  Vues (views.py)
-  Vue `accueil` : Message de bienvenue + navigation
-  Vue `a_propos` : Informations + image
-  Vue `contact` : Formulaire + coordonnées

###  URLs
- URLs configurées dans monapp/urls.py
- URLs intégrées dans MonProjet/urls.py
- Namespace 'monapp' défini

### Templates
- Template de base (base.html) avec :
  - Structure HTML5
  - Bloc titre
  - Bloc contenu
  - Menu de navigation
  - Pied de page
- 3 templates enfants qui héritent de base.html
-  Navigation cohérente sur toutes les pages

### Fichiers Statiques
- Fichier CSS (styles.css) avec styles pour :
  - Menu de navigation
  - Contenu (cartes, formulaires, etc.)
  - Pied de page
- Image pour la page "À propos"
- Tags {% load static %} dans les templates

## Critères d'Évaluation (Tous Validés)

- Environnement virtuel configuré
-  Projet et application créés sans erreurs
-  3 vues fonctionnelles avec URLs
-  Héritage de templates bien implémenté
-  Fichiers statiques correctement chargés
-  Navigation fonctionnelle entre toutes les pages

##  Détails Techniques

### Configuration de settings.py

```python
# Application installée
INSTALLED_APPS = [
    ...
    'monapp',
]

# Langue et fuseau horaire
LANGUAGE_CODE = 'fr-fr'
TIME_ZONE = 'Europe/Paris'

# Templates
TEMPLATES = [
    {
        ...
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        ...
    },
]

# Fichiers statiques
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
```

### URLs (monapp/urls.py)

```python
from django.urls import path
from . import views

app_name = 'monapp'

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('a-propos/', views.a_propos, name='a_propos'),
    path('contact/', views.contact, name='contact'),
]
```

### Utilisation des URLs dans les templates

```django
<a href="{% url 'monapp:accueil' %}">Accueil</a>
<a href="{% url 'monapp:a_propos' %}">À propos</a>
<a href="{% url 'monapp:contact' %}">Contact</a>
```




