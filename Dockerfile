FROM python:3.12-slim

# Ім'я папки проекту - прізвище студента
WORKDIR /Khodakivskiy

# Встановлюємо pip
RUN pip install --upgrade pip

# Встановлюємо бібліотеки для Module 2
RUN pip install deep-translator==1.8.3

# Копіюємо всі файли
COPY . .

# Запускаємо скрипт 2
CMD ["python", "gtrans3.py"]