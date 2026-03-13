import json
from django.shortcuts import render
from django.http import Http404
from .snowflake_utils import get_regions


def accueil(request):
    """Page d'accueil avec statistiques."""
    regions = get_regions()
    context = {
        'nb_regions': len(regions),
        'nb_lignes':  len(regions),
    }
    return render(request, 'opendata_maroc/accueil.html', context)


def liste_datasets(request):
    """Page Datasets : affiche toutes les regions avec filtre."""
    filtre  = request.GET.get('region', '')
    regions = get_regions(filtre) if filtre else get_regions()
    toutes  = get_regions()

    context = {
        'regions':       regions,
        'toutes_regions': toutes,
        'filtre':        filtre,
    }
    return render(request, 'opendata_maroc/liste_datasets.html', context)


def comparaison(request):
    """Page Comparaison avec graphiques Chart.js."""
    regions    = get_regions()
    noms       = [r['region']               for r in regions]
    population = [r['population_2024']      for r in regions]
    pib        = [r['pib_milliards']        for r in regions]
    alphab     = [r['taux_alphabetisation'] for r in regions]
    chomage    = [r['taux_chomage']         for r in regions]

    context = {
        'regions':         regions,
        'noms_json':       json.dumps(noms),
        'population_json': json.dumps(population),
        'pib_json':        json.dumps(pib),
        'alphab_json':     json.dumps(alphab),
        'chomage_json':    json.dumps(chomage),
    }
    return render(request, 'opendata_maroc/comparaison.html', context)


def detail_region(request, nom):
    """Page detail d'une region."""
    data = get_regions(filtre=nom)
    if not data:
        raise Http404("Region non trouvee")
    return render(request, 'opendata_maroc/detail.html', {'region': data[0]})
