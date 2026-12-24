<div align="center">

# 🤖 Информационный Telegram-бот Университета «Синергия»

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Telegram API](https://img.shields.io/badge/Telegram_Bot_API-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?style=for-the-badge&logo=docker&logoColor=white)

**Автоматизированный ассистент для абитуриентов с административной панелью, аналитикой обращений и полным развертыванием в Docker.**

</div>

---

## 🎯 Решаемая задача

В период приемной кампании сотрудники приемной комиссии получают сотни однотипных вопросов о документах, сроках подачи, факультетах и контактах. Бот берет на себя первичную консультацию 24/7, маршрутизирует сложные обращения и собирает статистику активности пользователей.

---

## ⚡ Ключевой функционал

* **Навигация для абитуриентов:** Интерактивное меню с выдачей актуальной информации по документам, направлениям подготовки, адресам корпусов и контактам приемной комиссии.
* **Консультация и маршрутизация:** Сценарии диалогов для ответа на частые вопросы поступающих.
* **Административная панель:** Закрытый раздел для модераторов с просмотром статистики пользователей, количества запросов и выгрузкой аналитики.
* **Надежное хранение данных:** Использование **SQLite** для учета пользователей и логирования событий.

---

## 📂 Структура проекта

```text
tg-bot/
├── bot/                 # Исходный код бота, обработчики команд и работа с БД
├── Dockerfile           # Инструкция сборки изолированного образа
├── docker-compose.yml   # Оркестрация контейнера и проброс переменных окружения
├── requirements.txt     # Зависимости Python
└── README.md            # Документация проекта
```

---

## 🚀 Установка и запуск

### Вариант 1. Запуск через Docker Compose (рекомендуемый)

```bash
# 1. Перейдите в директорию проекта
cd portfolio/tg-bot

# 2. Укажите токен бота в файле .env (BOT_TOKEN=ваш_токен)
echo "BOT_TOKEN=your_telegram_bot_token" > .env

# 3. Соберите и запустите контейнер в фоновом режиме
docker-compose up -d --build
```

### Вариант 2. Локальный запуск на Python

```bash
pip install -r requirements.txt
export BOT_TOKEN="your_telegram_bot_token"
python bot/main.py
```

---
<div align="center">
Автор: Вячеслав Саранчин (<a href="https://github.com/SIAVAVxV">SIAVAVxV</a>) · <a href="https://t.me/AIGenesiss">Telegram</a>
</div>
