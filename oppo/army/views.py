from django.shortcuts import render,redirect
from .models import Post
from .forms import Contactform
from django.shortcuts import get_object_or_404


# Create your views here.

def home(request):
    if request.method =="POST":
        forms = Contactform(request.POST)
        if forms.is_valid():
            forms.save()
    else:
        forms = Contactform()
    return render(request,'home.html',{"forms":forms})
def service(request):
    blogs=Post.objects.all()
    
    return render(request, 'service.html',{"blogs":blogs})
def about(request):
    return render(request,'about.html')
def contact(request):
    if request.method =="POST":
        forms = Contactform(request.POST)
        if forms.is_valid():
            forms.save()
    else:
        forms = Contactform()

    return render(request,'contact.html',{"forms":forms})

def singlepage(request,pk):
    post=get_object_or_404(Post,pk=pk)
    context={"post":post}
    return render(request,'singlepage.html',context)