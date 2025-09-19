from .views import CustomTokenObtainPairView, CustomRefreshTokenView, logout, is_authenticated, register
from django.urls import path


urlpatterns = [
    path('signup/', register, name='user-signup'),
    path('login/', CustomTokenObtainPairView.as_view(), name='user-login'),
    path('logout/', logout, name='user-logout'),
    path("isauthenticated/", is_authenticated, name="is-authenticated"),
    path("token-refresh/", CustomRefreshTokenView.as_view(), name="token-refresh"),
]