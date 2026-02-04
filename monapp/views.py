from django.shortcuts import render

# Create your views here.
def accueil(request):
    """
    Vue Accueil
    - Affiche une page d'accueil avec un message de bienvenue
    - Inclut un menu de navigation (dans le template base.html)
    """
    context = {
        'titre': 'Accueil',
        'message_bienvenue': 'Bienvenue sur notre site Django !',
        'description': 'Découvrez notre application web créée avec Django.',
    }
    return render(request, 'monapp/accueil.html', context)


def a_propos(request):
    """
    Vue À propos
    - Affiche des informations sur le site/application
    - Contient une image
    """
    context = {
        'titre': 'À propos',
        'nom_site': 'MonProjet Django',
        'description': 'Ce site a été développé dans le cadre d\'un TP Django.',
        'informations': [
            'Application web moderne',
            'Développée avec Django',
            'Design responsive',
            'Navigation intuitive',
        ],
        'version': '1.0.0',
    }
    return render(request, 'monapp/a_propos.html', context)


def contact(request):
    """
    Vue Contact
    - Affiche un formulaire de contact (statique pour l'instant)
    - Inclut des informations de contact
    """
    context = {
        'titre': 'Contact',
        'email': 'contact@monprojet.com',
        'telephone': '+221 78 587 68 97',
        'adresse': 'Senegal',
        'horaires': 'Lundi - Vendredi : 9h00 - 18h00',
    }
    return render(request, 'monapp/contact.html', context)