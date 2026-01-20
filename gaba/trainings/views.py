from django.shortcuts import render, get_object_or_404, redirect
from .models import Evenement, Formation, Abonnement
from django.contrib.auth.decorators import login_required
import requests, json
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse

@login_required
def suivre_formation(request, formation_id):
    formation = get_object_or_404(Formation, id=formation_id)

    # Vérifier si l'utilisateur est abonné à cette formation
    is_abonne = Abonnement.objects.filter(user=request.user, formation=formation).exists()

    if not is_abonne:
        return redirect('paiement_page', formation_id=formation.id)

    modules = formation.modules.all()  # Assurez-vous d'avoir un related_name sur le modèle Module

    return render(request, 'trainings/suivi.html', {
        'formation': formation,
        'modules': modules
    })
    
@login_required
def paiement_page(request, formation_id):
    formation = get_object_or_404(Formation, id=formation_id)

    if request.method == 'POST':
        # Lancer le paiement ici (exemple avec CinetPay API)
        payload = {
            "amount": formation.prix,
            "currency": "XAF",
            "transaction_id": f"{request.user.id}_{formation.id}",
            "designation": f"Abonnement à {formation.titre}",
            "notify_url": "https://votre-site.com/paiement/callback/",
            "return_url": "https://votre-site.com/merci/",
            "customer_name": request.user.username,
            "customer_email": request.user.email,
        }

        headers = {
            'Authorization': f'Token {settings.CINETPAY_API_KEY}',
            'Content-Type': 'application/json',
        }

        response = requests.post("https://api-checkout.cinetpay.com/v2/payment", json=payload, headers=headers)

        if response.status_code == 200:
            data = response.json()
            payment_url = data.get("payment_url")
            return redirect(payment_url)
        else:
            return render(request, "trainings/erreur.html")

    return render(request, "trainings/paiement_page.html", {"formation": formation})

@csrf_exempt
def paiement_callback(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        transaction_id = data.get("transaction_id")

        # extraire user et formation depuis transaction_id
        user_id, formation_id = transaction_id.split("_")
        Abonnement.objects.get_or_create(
            user_id=user_id,
            formation_id=formation_id
        )
        return JsonResponse({"status": "abonnement_cree"})

def accueil(request):
    formations = Formation.objects.all()[:3]
    evenements = Evenement.objects.all()[:3]
    return render(request, 'trainings/accueil.html', {
        'formations': formations,
        'evenements': evenements,
    })

def liste_formations(request):
    formations = Formation.objects.all()
    return render(request, 'trainings/formation.html', {'formations': formations})

def detail_formation(request, id):
    formation = get_object_or_404(Formation, id=id)
    return render(request, 'trainings/formation_detail.html', {'formation': formation})


def liste_evenements(request):
    evenements = Evenement.objects.all().order_by('-date')
    return render(request, 'trainings/liste_evenement.html', {'evenements': evenements})

def detail_evenement(request, pk):
    evenement = get_object_or_404(Evenement, pk=pk)
    return render(request, 'trainings/detail_evenement.html', {'evenement': evenement})

def a_propos(request):
    return render(request, "trainings/apropos.html")



