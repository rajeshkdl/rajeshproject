from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'testapp/r.html')
def editing(request):
    return render(request,'testapp/edit.html')
def nonediting(request):
    return render(request,'testapp/nedit.html')
