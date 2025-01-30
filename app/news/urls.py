from django.urls import path
from django.views.decorators.cache import cache_page

from .views import *

urlpatterns = [
    path('register/', register, name='register'),
    path('login/', user_login, name='login'),
    path('logout/', user_logout, name='logout'),
    path('test/', test, name='test'),
    # path('', index, name='home'), для пустой строки отрабатывается функция index из контроллера views
    path('', cache_page(60 * 15)(HomeNews.as_view()), name='home'),# для пустой строки отрабатывается class HomeNews из views кэш пэйдж - декоратор который кэширует страницу
    # path('category/<int:category_id>/', get_category, name='category'),
    path('category/<int:category_id>/', NewsByCategory.as_view(), name='category'),
    # path('news/<int:news_id>/', view_news, name='view_news'),
    path('news/<int:pk>/', ViewNews.as_view(), name='view_news'),
    path('me', me, name='me'),
    # path('news/add-news', add_news, name='add_news'),
    path('news/add-news', Created_News.as_view(), name='add_news'),
]




