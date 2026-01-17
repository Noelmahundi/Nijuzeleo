from django.urls import path
from . import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('',views.index,name='index'),
    path('contact/', views.contact, name='contact'),
    path('footer/',views.footer,name='footer'),
    path('navbar/',views.navbar,name='navbar'),
    path('detail_page/',views.detail_page,name='detail_page'),
    path('false_page/',views.false_page,name='false_page'),
]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
