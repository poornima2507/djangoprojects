from django.urls import path
from book import views
app_name="book"
urlpatterns = [
    path('', views.Home.as_view(),name="home"),
# path('addbooks', views.addbooks,name="addbooks"),
path('addbooks', views.Addbooks.as_view(),name="addbooks"),
path('viewbooks', views.viewbooks,name="viewbooks"),
path('bookdetail/<int:i>', views.bookdetail,name="bookdetail"),
path('editbook/<int:i>', views.editbook,name="editbook"),
path('deletebook/<int:i>', views.deletebook,name="deletebook"),
]