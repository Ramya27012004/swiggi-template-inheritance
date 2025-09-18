from django.shortcuts import render

# Create your views here.
def food(request):
    return render(request,'food.html')

def dummy(request):
    return render(request,'dummy.html')