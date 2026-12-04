from django.urls import path, include
from .views import poll_list, Pollview, POllList, PollVote, PollCreate

urlpatterns = [
    # path("", poll_list), #空路徑對應poll list funtion
    path("", POllList.as_view(), name = "pl"),
    path("<int:pk>/", Pollview.as_view(), name = "pv"),
    path("vote/<int:oid>", PollVote.as_view(), name = "vote"),
    path( "new/", PollCreate.as_view(), name = "pc" ) #poll_create
]
