# API тесты для jsonplaceholder

Небольшой проект с автотестами на REST API. Писал для практики и портфолио.

## Что внутри

Три теста на публичный API [jsonplaceholder.typicode.com](https://jsonplaceholder.typicode.com/):
- Получение списка постов (10 штук)
- Получение одного поста по id
- Проверка, что несуществующий пост возвращает 404

## Стек

- Python 3.11
- pytest
- requests

## Как запустить

```bash
git clone https://github.com/ТВОЙ-ЛОГИН/api-test.git
cd api-test
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
pytest -v