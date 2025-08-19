from django.shortcuts import render

def home (request):
    return render (request,"core/Home.html")

def gallery (request):
    return render (request,"core/Gallery.html")