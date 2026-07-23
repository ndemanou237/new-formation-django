from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from django.contrib import messages
from django.utils.translation import gettext_lazy as _


def index(request):
    # return HttpResponse("Bienvenue sue mon site")
    context = {
        'message': 'hello word'
    }
    # template = loader.get_template('mangalib/index.html')
    # return HttpResponse(template.render(context,request))
    return render(request, 'mangalib/index.html', context)

def my_view(request):
     messages.success(request, _("Votre profil à été mis à jour avec succès."))
     return render(request, 'index.html')   