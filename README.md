# Django Shop

Учебный проект интернет-магазина на Django. Проект развивается от урока к уроку.

## Технологии

- Python 3.14
- Django 5.2
- PostgreSQL
- Bootstrap 5 (CDN)
- Pillow, psycopg2-binary, python-dotenv, ipython

## Функциональность

- Главная страница и страница контактов с формой обратной связи.
- Модели `Category` и `Product` со связью `ForeignKey`.
- Настроенная админка: списки, фильтр по категории, поиск по названию и описанию.
- Работа с медиафайлами (`MEDIA_URL`, `MEDIA_ROOT`).
- Фикстуры `categories.json` и `products.json`.
- Кастомная management-команда `load_test_products` для очистки продуктов и загрузки тестовых данных из фикстур.

## Запуск проекта

1. Клонировать репозиторий и перейти в папку проекта.
2. Создать и активировать виртуальное окружение:
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   source venv/bin/activate   # Linux / macOS