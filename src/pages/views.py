from django.http import HttpResponse, HttpResponseBadRequest, FileResponse
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import CatPhoto
from django.views.decorators.csrf import csrf_exempt
from django.db.models import Q
from PIL import Image, UnidentifiedImageError
from django.contrib.auth.hashers import make_password, check_password
# Create your views here.
@login_required
def uploadView(request):
    title = request.POST.get("title","").strip()
    image = request.FILES.get("image")
    password = request.POST.get("secret_delete_password")
    #A02 Cryptographic failures 
    #The fix:
    #password = make_password(request.POST.get("secret_delete_password"))
    #hash the password instead of storing in plaintext
    if image == None:
        return HttpResponseBadRequest("No image provided")
    try:
        Image.open(image).verify()
    except (UnidentifiedImageError, OSError):
        return HttpResponseBadRequest("Omage is Invalid")
    if not title:
        title = image.name

    CatPhoto.objects.create(owner = request.user, title=title, image=image, 
    secret_delete_password=password)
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


@login_required
def deleteView(request):
    user=request.user
    photo = CatPhoto.objects.get(pk=request.POST.get("id"))
    if photo.owner != user:
        return redirect("/")
    
    password = request.POST.get("secret_delete_password","")
    if password != photo.secret_delete_password:
        return redirect("/")
    #A02 Cryptographic failures 
    #The fix:
    #if not check_password(password, photo.secret_delete_password):
        #return redirect("/")
    #check that hashed password is the same as the one given
    
    
    photo.delete()
    return redirect("/")