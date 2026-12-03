from django.http import  HttpResponseBadRequest, FileResponse
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import CatPhoto
from PIL import Image, UnidentifiedImageError
from django.contrib.auth.hashers import make_password, check_password
from django.db import connection

import logging

# Create your views here.


logger = logging.getLogger("django.security")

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
    query = request.GET.get("q","")
    
    with connection.cursor() as cursor:
        #A03 vunerability:
        cursor.execute(f"SELECT id FROM pages_catphoto WHERE owner_id = {request.user.id} and title LIKE '%{query}%'")
        #remove or change the line above into a comment
        
        
        #A03 Injection
        #The fix:
        #cursor.execute("SELECT id FROM pages_catphoto WHERE owner_id = %s and title LIKE %s",[request.user.id, f"%{query}%"])
        #switching to a parameterizer query to prevent an SQL injection
        results = cursor.fetchall()
        
        image_ids=[]
        
        for i in results:
            image_ids.append(i[0])
    images = CatPhoto.objects.filter(id__in=image_ids)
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
    
    #A02 Cryptographic failures 
    #solution is to check that hashed password is the same as the one given
    #The to fix uncomment the following:
    if password != photo.secret_delete_password:  #comment this
    #if not check_password(password, photo.secret_delete_password):  #uncomment this

        #A09  Security Logging and Monitoring Failures 
        # solution is to start a logger
        #Fix:
        #logger.warning("Failed delete attempt: user=%s photo=%s", request.user.id, photo.id) #uncomment this line
        
        return redirect("/")

    #A02 Cryptographic failures 
    #solution is to check that hashed password is the same as the one given
    #The to fix uncomment the following:
    #if not check_password(password, photo.secret_delete_password):


    
    
    photo.delete()
    return redirect("/")