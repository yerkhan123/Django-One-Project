from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from accounts.models import User


def register_view(request):
    if request.user.is_authenticated:
        return redirect("/")

    if request.method == "POST":
        username = (request.POST.get("username") or "").lower().strip()
        email = (request.POST.get("email") or "").lower().strip()
        password = request.POST.get("password") or ""
        password2 = request.POST.get("password2") or ""
        image = request.FILES.get("image")
        bio = (request.POST.get("bio") or "").strip()
        gender = request.POST.get("gender") or ""
        number = (request.POST.get("number") or "").strip()

        errors = []

        if not all([username, email, password, image, bio, gender, number]):
            errors.append("Все поля обязательны для заполнения")

        if password != password2:
            errors.append("Пароли не совпадают")

        if User.objects.filter(username=username).exists():
            errors.append("Пользователь с таким именем уже существует")

        if User.objects.filter(email=email).exists():
            errors.append("Пользователь с таким email уже существует")

        if gender not in dict(User.gender_choices):
            errors.append("Выберите корректный пол")

        if len(bio) > 150:
            errors.append("Биография не должна превышать 150 символов")

        if email:
            try:
                validate_email(email)
            except ValidationError:
                errors.append("Введите корректный email")

        if password:
            try:
                validate_password(password)
            except ValidationError as error:
                errors.extend(error.messages)

        if errors:
            context = {"errors": errors, "data": request.POST}
            return render(request, "register.html", context)

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            image=image,
            bio=bio,
            gender=gender,
            number=number,
        )

        login(request, user)
        return redirect("/")

    return render(request, "register.html")


def login_view(request):
    if request.user.is_authenticated:
        return redirect("/")

    if request.method == "POST":
        username = (request.POST.get("username") or "").lower().strip()
        password = request.POST.get("password") or ""
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            next_url = request.GET.get("next")
            if next_url and url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={request.get_host()},
            ):
                return redirect(next_url)
            return redirect("/")

        context = {"error": "Неверное имя пользователя или пароль"}
        return render(request, "login.html", context)

    return render(request, "login.html")


@require_POST
def logout_view(request):
    logout(request)
    return redirect("login")
