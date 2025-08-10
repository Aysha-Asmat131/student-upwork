from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_protect

# Create your views here.
#takes request and returns a response
#a request handler
#its framework is called action and in django its called view
#a view is often associated with something that a user sees and that part in django is called template

def say_login(request):
    return render(request, 'workplace/login.html')

def say_signup(request):
    return render(request, 'workplace/signup.html')



def say_hello(request):
    #pull data from db
    #transform data
    #send email
      #return HttpResponse('Hello Client')
    return render(request, 'workplace/home.html', {'name': 'Aysha Asmat'})



#def say_bye(request):
#    return HttpResponse('What you doing client? any progress')
#this to be commented bcz of html hello template