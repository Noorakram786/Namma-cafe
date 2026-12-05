from django.urls import path

from . import views

urlpatterns = [
    path("", views.home ,name="home"),  # http://
    path("about/",views.about, name="about"),
    path("our_menu/", views.menu_page, name="menu"), # http://127.0.0.1:8000/menu/
    path("dish/<int:dish_id>/", views.dish,name='dish'),  #http://127.0.0.1:8000/dish/1/
    path("hello/", views.hello, name='hello'),  # http://127.0.0.1:8000/hello /?name="baboon"
    path("hello/<str:name>/" , views.hello_name, name="hello_name"),
    path("bill/<int:dish_id>/<int:qty>/",views.bill,name="bill"),
    path("services/",views.services,name="services"),
    path("order/",views.order_page,name="order"),
    path("order/<int:order_id>/receipt/",views.receipt,name="receipt"),
    # path("home/",views.home,name="view_menu"),
    path("orders/",views.order_list,name="order_list"),
]
    

