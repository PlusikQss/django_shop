from django.shortcuts import render


def home(request):
    return render(request, "home.html")


def contacts(request):
    success_message = None
    if request.method == "POST":
        # Получаем данные из формы
        name = request.POST.get("name")
        message = request.POST.get("message")

        # Выводим в консоль (как в прошлой домашке, по желанию)
        print(f"Получено сообщение от {name}: {message}")

        success_message = "Спасибо! Ваше сообщение отправлено."

    return render(request, "contacts.html", {"success_message": success_message})
# Verified

