# Library Management System / Система управления библиотекой

A console-based library management system written in Python. / Консольная система управления библиотекой на Python.

## Features / Возможности

- View all books in the library / Просмотр всех книг в библиотеке
- Add books / Добавление книг из терминала
- Search books by title / Поиск книг по названию
- Borrow books / Выдача книг пользователям
- Return books / Возврат книг
- View user's borrowed books / Просмотр книг, взятых пользователем
- Add new user / Добавление нового пользователя через терминал
- Automatic data persistence with JSON / Автоматическое сохранение данных в JSON

## Technologies / Технологии

- Python 3.6+
- JSON for data storage / JSON для хранения данных

## Installation / Установка

```bash
# Clone the repository / Клонируйте репозиторий
git clone https://github.com/nyanfisa/library-management-system.git

# Navigate to project directory / Перейдите в папку проекта
cd library-cli

# Run the program / Запустите программу
python LIBRARY_CLI.py
```

## Usage / Использование

1. View all books
2. Add books
3. Search for a book by title
4. Borrow a book
5. Return a book
6. View borrowed books
7. Add new User
8. Exit

Data Structure / Структура данных
Data is automatically saved to Library.json. / Данные автоматически сохраняются в файл Library.json.

```
json
{
  "books": [
    {
      "book_id": 1,
      "title": "Example Book",
      "author": "Author Name",
      "quantity": 2
    }
  ],
  "users": [
    {
      "user_id": 1,
      "name": "User Name",
      "borrowed_books_ids": []
    }
  ]
}
```

## Author 

-Telegram: [@nyannyano](https://t.me/nyannyano)
-GitHub: [@nyanfisa](https://github.com/nyanfisa)