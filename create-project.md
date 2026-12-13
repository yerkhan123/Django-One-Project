Как создать Django проект 
правильно
1. Создаем папку для проекта
bash
mkdir Django-One-Project
Заходим в папку проекта и создаем 
корневую папку проекта core (точка в конце 
значит "создай прямо здесь", без лишней 
вложенной папки)
bash
cd Django-One-Project

django-admin startproject core .
После открываем ее в VS Code командой
bash
code .
2. Меняем язык и часовой пояс
Сразу открываем core/settings.py и 
меняем язык проекта на русский, а часовой 
пояс на Asia/Almaty
python
LANGUAGE_CODE = 'ru'

TIME_ZONE = 'Asia/Almaty'
3. Виртуальное окружение и 
библиотеки
Создаем venv (виртуальное окружение) и 
скачиваем нужные библиотеки: django, 
Pillow и django-jazzmin (красивая тема 
для админки)
Для fish:
bash
python3 -m venv venv

source venv/bin/activate.fish

pip install django Pillow 
django-jazzmin

pip freeze > requirements.txt
Для bash / zsh активация такая:
bash
source venv/bin/activate
requirements.txt нужен, чтобы другой 
человек (или вы на другом компьютере) мог 
поставить все библиотеки одной командой:
bash
pip install -r requirements.txt
4. Создаем приложение
Создаем приложение, например main
bash
python3 manage.py startapp main
После создания любого приложения его 
обязательно нужно зарегистрировать в 
INSTALLED_APPS (core/settings.py). 
Если приложение называется main, то 
дописываем его в конец списка.
А jazzmin нужно написать в самом начале 
списка, обязательно выше 
django.contrib.admin, иначе тема 
админки не применится.
python
INSTALLED_APPS = [

    'jazzmin',

    'django.contrib.admin',

    ...

    'main',

]
5. Создаем модель (таблицу для 
базы данных)
После создания приложения в первую 
очередь нужно создать таблицы для базы 
данных. Делается это в приложении, а 
именно в файле main/models.py. Создаете 
модельку — вскоре она станет таблицей в 
базе данных.
Сначала простой вариант:
python
class Product(models.Model):

    name = 
models.CharField(max_length=150)

    category = 
models.CharField(max_length=150)

    price = 
models.IntegerField()

    in_stock = 
models.BooleanField(default=True
)
Потом можно сделать ее удобнее для 
админки:
verbose_name — как поле будет 
называться на русском в админке
help_text — подсказка под полем
PositiveIntegerField — вместо 
IntegerField, чтобы цена не могла быть 
отрицательной
__str__ — как запись будет показываться
в списке (иначе будет Product object 
(1))
class Meta — название самой таблицы в 
админке в единственном и 
множественном числе
python
class Product(models.Model):

    name = models.CharField(

        max_length=150,

        verbose_name="Название",

        help_text="Это название 
продукта для отображения"

    )

    category = models.CharField(

        max_length=150,

        
verbose_name="Категория",

        help_text="Выберите 
категорию для продукта"

    )

    price = 
models.PositiveIntegerField(

        verbose_name="Цена",

        help_text="Напишите цену
положительным числом"

    )

    in_stock = 
models.BooleanField(

        default=True,

        verbose_name="Есть в 
наличии",

        help_text="Если True, то
есть в наличии"

    )


    def __str__(self):

        return f"{self.name} | 
{self.price} тенге за кг"


    class Meta:

        verbose_name = "Продукт"

        verbose_name_plural = 
"Продукты"
Для понимания: эта модель — то же самое, 
что вот такой SQL
sql
create table product (

    id serial primary key,

    name varchar(150),

    category varchar(150),

    price INT,

    in_stock bool default True

)
id Django создает сам, его писать не нужно.
6. Миграции
Фиксируем изменения (Django создает 
файлы в папке main/migrations)
bash
python3 manage.py makemigrations
Создаем таблицы в базе данных
bash
python3 manage.py migrate
⚠️ ГЛАВНОЕ ПРАВИЛО

ЕСЛИ В МОДЕЛЬКЕ ПОМЕНЯЛАСЬ ХОТЬ 
ОДНА БУКВА — ОБЯЗАТЕЛЬНО ЗАНОВО 
ДЕЛАЙ makemigrations И migrate!

python3 manage.py makemigrations

python3 manage.py migrate

Добавил поле, удалил поле, 
переименовал, поменял verbose_name, 
help_text, max_length, default, Meta 
— неважно что. Поменял models.py → 
сразу эти две команды.
7. Админка
Создаем суперпользователя (админа), чтобы
зайти в админку
bash
python3 manage.py 
createsuperuser
Чтобы модель появилась в админке, ее 
нужно зарегистрировать в main/admin.py
python
from django.contrib import admin


from main.models import Product



@admin.register(Product)

class 
ProductAdmin(admin.ModelAdmin):

    list_display = ["name", 
"category", "price", "in_stock"]

    list_editable = ["price", 
"in_stock"]

    search_fields = ["id", 
"name", "category"]

    list_filter = ["category", 
"in_stock"]
Что значит каждая строчка:
list_display — какие колонки 
показывать в списке продуктов
list_editable — какие колонки можно 
менять прямо в списке, не заходя в сам 
продукт
search_fields — по каким полям 
работает поиск
list_filter — фильтры справа (по 
категории, по наличию)
8. Запуск
Все, проект готов к запуску
bash
python3 manage.py runserver
Сайт: http://127.0.0.1:8000/ Админка: http://
127.0.0.1:8000/admin/





