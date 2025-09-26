from django.urls import path
from mac.views import Client_info, ClientInfo_get, ClientInfo_update, RegisterView, LoginView, DeveloperList, DeveloperUpdate

urlpatterns  = [
    path('clientinfo/',Client_info,name = 'Client_info'),
    path('getProfiles/',ClientInfo_get,name="ClientInfo_get"),
    path('updatedProfile/<int:pk>/', ClientInfo_update, name="ClientInfo_update"),
    path("register/", RegisterView.as_view(), name="register"),
    path("login/", LoginView.as_view(), name="login"),
    path("developers/", DeveloperList, name="developers"),
    path("developers/<int:pk>/", DeveloperUpdate, name="developer_update"),
]
