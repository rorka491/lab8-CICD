# Лабораторная работа №8

Проект демонстрирует конвейер непрерывной поставки GitHub Actions. FastAPI предоставляет HTTP-эндпоинт расчёта итоговой цены, а отдельная функция проверяет правила применения скидки.

## Запуск

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

После запуска открой `http://127.0.0.1:8000/discount?amount=5000`.

## Деплой на Render

Файл `render.yaml` настраивает постоянный веб-сервис. После подключения репозитория к Render команда запуска использует переменную `$PORT`, а Swagger-документация будет доступна по пути `/docs`.

## Проверки

```bash
ruff check .
pytest
pip-audit -r requirements.txt
```# lab8-CICD
