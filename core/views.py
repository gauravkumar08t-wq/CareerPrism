from django.shortcuts import render
from django.contrib.auth.decorators import login_required


def index(request):
    return render(request, "core/index.html")


@login_required
def index2(request):

    full_name = request.user.first_name.strip()

    if not full_name:
        full_name = request.user.username

    first_name = full_name.split()[0]

    initials = "".join(word[0].upper() for word in full_name.split())

    context = {
        "first_name": first_name,
        "full_name": full_name,
        "initials": initials,
    }

    return render(request, "dashboard/index2.html", context)


def about(request):
    return render(request, "core/about.html")


def privacy(request):
    return render(request, "core/privacy.html")


def terms(request):
    return render(request, "core/terms.html")
    

def splash(request):
    return render(request, "splash.html")