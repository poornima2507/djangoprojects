from django.urls import path
from book import views
app_name="book"
urlpatterns = [
    path('', views.Home.as_view(),name="home"),
# path('addbooks', views.addbooks,name="addbooks"),
path('addbooks', views.Addbooks.as_view(),name="addbooks"),
path('viewbooks', views.Viewbooks.as_view(),name="viewbooks"),
path('bookdetail/<int:i>', views.Bookdetail.as_view(),name="bookdetail"),
path('editbook/<int:i>', views.Editbook.as_view(),name="editbook"),
path('deletebook/<int:i>', views.Deletebook.as_view(),name="deletebook"),
path('search', views.SearchView.as_view(),name="search"),
]