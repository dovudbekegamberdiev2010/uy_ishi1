from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('' , views.Home.as_view() , name = 'home'),
    path('register/' , views.UserRegister.as_view() , name = 'register'),
    path('login/' , views.UserLogin.as_view() , name = 'login'),
    path('user/<int:pk>/', views.UserDetailView.as_view(), name='detail'),
    path('user/<int:pk>/', views.UserUpdateView.as_view(), name='update'),
    path('logout/' , views.LogoutView.as_view()  , name = 'logout')
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
