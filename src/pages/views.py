from django.http import HttpResponse, HttpResponseBadRequest, FileResponse
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import CatPhoto
from django.views.decorators.csrf import csrf_exempt
from django.db.models import Q
from PIL import Image, UnidentifiedImageError
# Create your views here.
@login_required
def uploadView(request):
    title = request.POST.get("title","").strip()
    image = request.FILES.get("image")
    if image == None:
        return HttpResponseBadRequest("No image provided")
    try:
        Image.open(image).verify()
    except (UnidentifiedImageError, OSError):
        return HttpResponseBadRequest("Omage is Invalid")
    if not title:
        title = image.name

    CatPhoto.objects.create(owner = request.user, title=title, image=image)
    return redirect("/")

@login_required
def homePageView(request):
    images = CatPhoto.objects.filter(owner=request.user)
    return render(request, 'pages/index.html', {'images':images})


@login_required
def imageView(request, imageid):
    photo = CatPhoto.objects.get(pk=imageid)

    #A01 Broken access control
    #The fix:
    #user = request.user 
    #if photo.owner != user:
    #    return redirect("/")
    #check that the image belongs to the user

    return FileResponse(photo.image.open("rb"))