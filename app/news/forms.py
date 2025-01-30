from django import forms
from django.forms.fields import EmailField
from django.forms.widgets import EmailInput
from .models import News
import re
from django.core.exceptions import ValidationError
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User



class UserLoginForm(AuthenticationForm):
    username = forms.CharField(label='Имя пользователя', widget=forms.TextInput(attrs={"class": "form-control"}))
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput(attrs={"class": "form-control",}))


class UserRegisterForm(UserCreationForm):
    username = forms.CharField(label='Имя пользователя', widget=forms.TextInput(attrs={"class": "form-control"}), help_text='Максимум 150 символов')
    password1 = forms.CharField(label='Пароль', widget=forms.PasswordInput(attrs={"class": "form-control"}),help_text='Пароль должен содержать не менее 8 символов')
    password2 = forms.CharField(label='Подтверждение пароля', widget=forms.PasswordInput(attrs={"class": "form-control",}))
    email = forms.EmailField(label='E-mail', widget=forms.EmailInput(attrs={"class": "form-control"}))



    class Meta: # ручная настройка Регистрации, но не работает
        model = User  # связали нашу форму с моделью User (модель Django)
        fields = ('username', 'email', 'password1', 'password2') # и добавили необходимые поля
        # widgets = {
        #     'title' : forms.TextInput(attrs={"class": "form-control"}),
        #     'email' : EmailInput(attrs={"class": "form-control"}),
        #     'password1' : forms.PasswordInput(attrs={"class": "form-control"}),
        #     'password2' : forms.PasswordInput(attrs={"class": "form-control"}),
        # }








# форма связанная с моделями
class NewsForm(forms.ModelForm): # ручная настройка Добавления новости
    class Meta:
        model = News
        # fields = '__all__'  # будут представлены все поля из моделей(News)
        fields = ['title', 'content', 'is_published', 'category' ]
        widgets = {
            'title' : forms.TextInput(attrs={"class": "form-control"}),
            'content' : forms.Textarea(attrs={"class": "form-control", 'rows' : 5}),
            'category' : forms.Select(attrs={"class": "form-control"}), 
        }
    
    def clean_title(self):  # кастомныей валидатор
        title = self.cleaned_data['title'] # title будет очищен
        if re.match(r'\d', title):
            raise ValidationError('Название не должно начинаться с цифры')
        else:
            return title
        






# форма не связанная с моделями
'''class NewsForm(forms.Form):
    title = forms.CharField(max_length=150, label='Тема', widget=forms.TextInput(attrs={"class": "form-control"})) # виджет - изменяет  внешний вид поля
    content = forms.CharField(label='Содержание', required=False, widget=forms.Textarea(attrs={
        "class": "form-control", 
        "rows": 5  # rows изменяет размер поля
    })) # виджет Textarea позволяет писать большой текс т.к CharField не позволяет
    is_published = forms.BooleanField(label='Опубликовано', initial=True) #  читбокс стоит изначально
    category = forms.models.ModelChoiceField(queryset=Category.objects.all(), label='Категория', empty_label= 'Выберите категорию', widget=forms.Select(attrs={"class": "form-control"})) # forms.Select - длч того чтобы категория была выпадающим списком
    # required=False - убирает обязательное заполнение поля'''
    # не забыть импортировать нужные модули Category, models, widgets и т.д
