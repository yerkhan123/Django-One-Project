from django.db import models



class Category(models.Model):
    name = models.CharField(
        max_length=150, 
        verbose_name="Категория",
        help_text="Выберите категорию для продукта"
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"


class Product(models.Model):
    name = models.CharField(
        max_length=150, 
        verbose_name="Названия",
        help_text="Это названия продукта для отображения"
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        verbose_name="Категория",
        help_text="Выберите категорию для продукта"
    )
    price = models.PositiveIntegerField(
        verbose_name="Цена",
        help_text="Напишите цену в позитивный числах"
    )
    in_stock = models.BooleanField(
        default=True, 
        verbose_name="Есть в наличии",
        help_text="Если True то есть в наличии"
    )

    def __str__(self):
        return f"{self.name} | {self.price} тенге за кг"

    class Meta:
        verbose_name = "Продукт"
        verbose_name_plural = "Продукты"

# create table product (
#     id serial primary key,
#     name varchar(150),
#     category varchar(150),
#     price INT,
#     in_stock bool default False
# )



class Users(models.Model):
    name = models.CharField(
        max_length=150,
        verbose_name="Имя"
    )

    surname = models.CharField(
        max_length=150,
        verbose_name="Фамилия"
    )

    age = models.PositiveIntegerField(
        verbose_name="Возраст"
    )

    phone = models.CharField(
        max_length=20,
        verbose_name="Телефон"
    )

    email = models.EmailField(
        verbose_name="Email"
    )

    birth_date = models.DateField(
        verbose_name="Дата рождения"
    )

    def __str__(self):
        return f"{self.name} {self.surname}"

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"


class House(models.Model):
    user = models.ForeignKey(
        Users,
        on_delete=models.CASCADE,
        related_name="houses",
        verbose_name="Пользователь"
    )

    name = models.CharField(
        max_length=150,
        verbose_name="Название дома"
    )

    address = models.CharField(
        max_length=255,
        verbose_name="Адрес"
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Дом"
        verbose_name_plural = "Дома"