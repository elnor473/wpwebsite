from django import forms
from django.shortcuts import render, redirect

class ContactForm(forms.Form):
    name= forms.CharField(max_length=100)
    email= forms.EmailField()
    subject= forms. CharField(max_length=150)
    message= forms.CharField(widget=forms.Textarea)

# Create your views here.

def about(request):
    return render(request,'website/about.html')

def contact(request):
    #if request.method=="POST":
        #form = ContactForm(request.POST)
       # if form. is_valid():
            form= ContactForm()
            return render(request,"website/contact.html",{"form": form})

    #else:
        #form= ContactForm()

    #return render(request,"website/contact.html", {"form": form})

def index(request):
    return render(request,'website/index.html')
