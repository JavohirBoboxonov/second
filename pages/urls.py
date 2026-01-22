from django.urls import path
from .views import HomePage, DetailsPageView, CreatePageView ,UpdatePageView, DeletePage

urlpatterns = [
    path('', HomePage.as_view(), name='home'),
    path('detail/<int:pk>/', DetailsPageView.as_view(), name='details'),
    path('create/', CreatePageView.as_view(), name = 'create'),
    path('update/<int:pk>/', UpdatePageView.as_view(), name='update'),
    path('delete/<int:pk>/', DeletePage.as_view(), name='delete')
]