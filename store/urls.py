from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static
app_name = 'store'
urlpatterns = [
    path('', views.home, name='home'),
    path('products/', views.product_list, name='product_list'),
    path('product_detail/<int:pk>/', views.product_detail, name='product_detail'),
    path('product_detail/<int:pk>/reviews/', views.product_review, name='create_product_review'),
    path('cart/', views.cart_view, name='cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('my-orders/', views.my_orders, name='my_orders'),
    path('profile/', views.profile, name='profile'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),
    path('add-to-cart/<int:pk>/', views.add_to_cart, name='add_to_cart'),
    path('about/', views.about_view, name='about'),
    path('contact/', views.contact_view, name='contact'),
    path('add-to-cart/<int:product_id>/',
         views.add_to_cart,
         name='add_to_cart'),

    path('cart/increase/<int:item_id>/',
         views.increase_quantity,
         name='increase_quantity'),

    path('cart/decrease/<int:item_id>/',
         views.decrease_quantity,
         name='decrease_quantity'),

    path('cart/remove/<int:item_id>/',
         views.remove_from_cart,
         name='remove_from_cart'),
] + static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
