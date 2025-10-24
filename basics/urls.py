from django.urls import path
from . import views


urlpatterns = [
    # path('hello/', views.HelloView.as_view(), name='hello'),
    # path('hello/<str:ism>/', views.HelloView.as_view(), name='hello'),
    # path('', views.HomePageView.as_view(), name='home'),
    path('book/', views.BookListView.as_view(), name="book"),
    path('author/', views.BookListFilterView.as_view(), name='author')
]
