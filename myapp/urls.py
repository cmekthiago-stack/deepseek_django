from django.urls import path,include
from myapp import views
urlpatterns = [
    path('',views.home,name='my_home'),
    path('about/',views.about,name='my_about'),
    path('cars/',views.cars,name='my_cars'),
    path('services/',views.services,name='my_services'),
    path('products/',views.products,name='my_products'),
    path('contact/',views.contact,name='my_contact')

]