from django.urls import path
from . import views

#URL config
urlpatterns = [
    #path('workplace/hello/',views.client_hello)
    path('hello/',views.say_hello),
    path('hello/login.html/', views.say_login), 
    path('hello/signup.html/', views.say_signup),
    #path('hello/login/',views.say_login,)
]



# we now no longer needs to add workplace here because we added once in the main url config module so we will simply add hello followed by a forward slash 
#urlpatterns = [
  #  path('bye/',views.say_bye)
#]
#these to be commented as the html template hello wouldnt work then 