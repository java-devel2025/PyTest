# я не стал устанавливать Django приложение, просто опишу здесь последовательность
# и прикреплю нужные файлы для работы

python manage.py startapp search

# добавляем созданное приложение в settings.py на Django

INSTALLED_APPS = [
  ...
  "search",
]

# имитируем файловую систему Django путем создания каталога search
# и в него помещаем готовые файлы


# запускаем скрипт из файла init_index.py

docker-compose exec django python manage.py init_index


# проверяем

http://localhost:8000/search/?q=python&content_type=article


# ответ будет

[
  {
    "title": "Python tutorial",
    "snippet": "Learn Python step by step"
  }
]

