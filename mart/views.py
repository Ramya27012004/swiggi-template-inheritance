from django.shortcuts import render

# Create your views here.
def mart(request):
    return render(request,'mart.html')

def dummy(request):
    return render(request,'dummy.html')