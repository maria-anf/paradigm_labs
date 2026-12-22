import asyncio  # озволяет обрабатывать сообщения разных пользователей, не блокируя работу бота.
from getpass import getpass  # позволяет вводить токен так, чтобы его не было видно.
from aiogram import Bot, Dispatcher  # Bot отвечает за взаимодействие с Telegram. Dispatcher принимает сообщения и направляет их на обработку.
from aiogram.types import Message  # содержит информацию о сообщении пользователя.

# Лабораторная работа №6 Анфиногеновой Марии

dp = Dispatcher()

# Хранение данных пользователей (словарь)
users = {}

# Список зарегистрированных участников (список)
participants = []

# Список секций
sections = {
    "1": "Программирование",
    "2": "Робототехника",
    "3": "Дизайн"
}


# Обработчик сообщений
@dp.message()
async def handle(message: Message):
    user_id = message.from_user.id
    text = (message.text or "").strip()  # .strip() — удаляет лишние пробелы в начале и конце текста.

    # Создание записи для нового пользователя
    if user_id not in users:
        users[user_id] = {"state": "S1"}

    user = users[user_id]

    # Команда начала регистрации
    if text == "/start":
        users[user_id] = {"state": "S1"}
        await message.answer(  # отправка ответа пользователю с ожиданием завершения отправки.
            "Здравствуйте! Добро пожаловать на мероприятие!\n"
            "Введите ваше ФИО:"
        )
        return

    # Команда помощи
    if text == "/help":
        await message.answer(
            "Для регистрации введите ФИО, выберите секцию "
            "и подтвердите регистрацию.\n\n"
            "/start — начать заново\n"
            "/help — помощь\n"
            "/list — список участников"
        )
        return

    # Вывод списка участников
    if text == "/list":
        if not participants:
            await message.answer("Список участников пуст.")
        else:
            result = "Список участников:\n\n"

            for i, person in enumerate(participants, 1):  # нумерует участников начиная с единицы.
                result += (  # += — добавляет текст к уже существующему.
                    f"{i}. {person['fio']} — "
                    f"{person['section']}\n"
                )

            await message.answer(result)
        return

    # S1 — ввод ФИО
    if user["state"] == "S1":
        words = text.split()

        if len(words) != 3 or not all(  # all() — проверяет выполнение условия для всех слов.
            word.replace("-", "").isalpha() for word in words
        ):
            await message.answer(
                "Ошибка! Введите фамилию, имя и отчество.\n"
                "Например: Иванов Иван Иванович"
            )
            return

        user["fio"] = text
        user["state"] = "S2"  # этап

        await message.answer(
            "Выберите секцию:\n"
            "1. Программирование\n"
            "2. Робототехника\n"
            "3. Дизайн\n\n"
            "Введите номер секции:"
        )

    # S2 — выбор секции (Программа проверяет, ввёл ли пользователь существующий номер секции.)
    elif user["state"] == "S2":
        if text not in sections:
            await message.answer(
                "Ошибка! Введите число от 1 до 3."
            )
            return

        user["section"] = sections[text]
        user["state"] = "S3"

        await message.answer(
            "Проверьте ваши данные:\n\n"
            f"ФИО: {user['fio']}\n"
            f"Секция: {user['section']}\n\n"
            "Введите «Подтвердить» или «Заново»."
        )

    # S3 — подтверждение регистрации
    elif user["state"] == "S3":

        if text.lower() == "подтвердить":
            participants.append({
                "fio": user["fio"],
                "section": user["section"]
            })

            users[user_id] = {"state": "S1"}

            await message.answer(
                "✅ Вы успешно зарегистрированы!\n"
                "Для новой регистрации введите ФИО."
            )

        elif text.lower() == "заново":
            users[user_id] = {"state": "S1"}

            await message.answer(
                "Регистрация начата заново.\n"
                "Введите ваше ФИО:"
            )

        else:
            await message.answer(
                "Ошибка! Введите «Подтвердить» или «Заново»."
            )


# Запуск бота
async def main():
    token = getpass("Введите токен бота: ").strip()  # getpass() — запрашивает токен со скрытым вводом.
    bot = Bot(token=token)  # создаёт объект бота с указанным токеном.
    print("Бот запускается...")
    await dp.start_polling(bot)  # запускает постоянное получение новых сообщений из Telegram.


if __name__ == "__main__":
    asyncio.run(main())
