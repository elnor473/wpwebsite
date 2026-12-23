from django.shortcuts import render, redirect, reverse

visitor_name=""
# Create your views here.

def about(request):
    return render(request,'website/about.html')

def contact(request):
    global visitor_name
    if request.method=="POST":
        visitor_name= request.POST.get("name")
        return redirect("/website/")
    return render(request,"website/contact.html")

def index(request):
    return render(request,'website/index.html', {"visitor_name": visitor_name})
