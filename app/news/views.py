from django.db import models
from django.db import models
from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin # модуль для ограничения доступа, add в класс
from django.core.paginator import Paginator # пагинатор

from .models import News, Category
from .forms import NewsForm, UserRegisterForm, UserLoginForm
from .utils import MyMixin
# from django.contrib.auth.forms import UserCreationForm - для регистрации и авторизации
from django.contrib import messages
from django.contrib.auth import login, logout


def register(request):
    if request.method == 'POST':
        # form = UserCreationForm(request.POST) # создаем объект формы и заполняем его из
        form = UserRegisterForm(request.POST) # наследование(ручное) из forms.py а выше это автомат
        if form.is_valid(): # если форма проходит валидацию
            user = form.save() # мы сохраняем 
            login(request, user) # и сразу же авторизовываемся
            messages.success(request, 'Вы успешно зарегистрировались')
            return redirect('home')
        else:
            messages.error(request, 'Ошибка регистрации')
    else:
        form = UserRegisterForm
    return render(request, 'news/register.html', {"form": form})


def user_login(request):
    if request.method == 'POST':
        form = UserLoginForm(data=request.POST) # создаем экземпляр формы и связываем его с данными
        if form.is_valid():  # если форма проходит валидацию
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = UserLoginForm()
    return render(request, 'news/login.html', {'form': form})


def user_logout(request):
    logout(request)
    return redirect('login')




def test(request): # функция панинации
    objects = ['john1', 'paul2', 'george3', 'ringo4', 'john5', 'paul6', 'george7']
    paginator = Paginator(objects, 2)
    page_num = request.GET.get('page', 1)
    page_objects = paginator.get_page(page_num)
    return render(request, 'news/test.html', {'page_obj': page_objects})


class HomeNews(MyMixin, ListView):
    model = News                # аналог  news = News.objects.all()
    template_name = 'news/index.html' # указывает путь, и по умолчанию ищет другой путь и шаблон
    context_object_name = 'news' # чтобы не менять в шаблоне имя на object_list
    # extra_context = {'title': 'Главная'} # меняет название страницы
    queryset = News.objects.select_related('category') # -уменьшает количество sql запросов
    # или select_related('category') в def get_quaryset()
    mixin_prop = 'hello, world!'
    paginate_by = 3 # пагинация в классе  = колличество новостей


    def get_context_data(self,  **kwargs):  # меняет название страницы
        context = super().get_context_data(**kwargs)
        context['title'] = 'Главная страница'
        context['mixin_prop'] = self.get_prob()
        return context

    def get_queryset(self):  # эта функия позваляет убирать новость из публикации
         return News.objects.filter(is_published=True)#.select_related('category') # select_related(category) -уменьшает количество sql запросов


class NewsByCategory(MyMixin, ListView):
    model = News
    template_name = 'news/index.html'
    context_object_name = 'news'
    allow_empty = False    # не показывает страницу которой нет 
    paginate_by = 2 

    def get_queryset(self):  # эта функия позваляет убирать новость из публикации
        return News.objects.filter(category_id=self.kwargs['category_id'] ,is_published=True).select_related('category') # select_related(category) -уменьшает количество sql запросов

    def get_context_data(self,  **kwargs):  # меняет название страницы
        context = super().get_context_data(**kwargs)
        context['title'] = Category.objects.get(pk=self.kwargs['category_id'])
        return context



class ViewNews(DetailView):
    model = News
    context_object_name = 'news_item'
    # template_name = 'news/news_detail.html'
    # pk_url_kwarg = 'news_id'
    


class Created_News(LoginRequiredMixin ,CreateView):
    form_class = NewsForm  # связываем с формой из forms.py
    template_name = 'news/add_news.html'
    # success_url = reverse_lazy('home')  # исползуется вместо absolute_url
    login_url = '/admin/' # при попытки добавить новость при входе через url, выкидывает на авторизацию
    # raise_exeption = True # при попытки добавить новость при входе через url - ошибка страницы






    # сюда импортируются модели из models и forms

# def index(request):                               # вместо нее используется класс HomeNews 
#     news = News.objects.all()                
#     context = {
#         'news': news,
#         'title': 'Список новостей',
#     }
#     return render(request, template_name='news/index.html', context=context)


# def get_category(request, category_id):            # вместо нее используется класNewsByCategory
#     news = News.objects.filter(category_id=category_id)  
#     category = Category.objects.get(pk=category_id)
#     return render(request, 'news/category.html', {'news': news, 'category': category})


# def view_news(request, news_id):          # вместо нее используется класс ViewNews
#     # news_item = News.objects.get(pk=news_id)
#     news_item = get_object_or_404(News, pk=news_id)
#     return render(request, 'news/view_news.html', {"news_item": news_item})

def me(request):
    return render(request, 'news/me.html')


        #  # вместо нее используется класс CreatedNews
# def add_news(request): # добавляет объект в таблицу базы данных
#     if  request.method == 'POST': # если объект пришел постом
#         form = NewsForm(request.POST) # мы заполняем его  данными из POST
#         if form.is_valid(): # проверяем валидацию тогда эти данные помещаются в словарь
#             # print(form.cleaned_data)
#             # news = News.objects.create(**form.cleaned_data) # ** распаковка словаря в питоне
#             # сохраняет эти данные в базе данных, используя формы связанные с моделями это не нужно
#             # return redirect('home')  возвращает на указанную страницу
#             news = form.save()
#             return redirect(news) # возвращает на созданную новость
#     else:
#         form = NewsForm() # если данные прошли не POST, тогда создаем форму с несвязанными данными(пуст)
#     return render(request, 'news/add_news.html', {'form': form})

    
