<div align="center">

# 🚀 Портфолио прикладных и исследовательских проектов

**Специальность:** Прикладная информатика (Искусственный интеллект и большие данные)  
**Автор:** Вячеслав Саранчин ([`SIAVAVxV`](https://github.com/SIAVAVxV))

[![Telegram](https://img.shields.io/badge/Telegram-@AIGenesiss-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/AIGenesiss)
[![Email](https://img.shields.io/badge/Email-svyacheslaw21@gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:svyacheslaw21@gmail.com)
[![Profile](https://img.shields.io/badge/На_главную_профиля-SIAVAVxV-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/SIAVAVxV)

</div>

---

## 📊 Сводная карта проектов

| Проект | Направление | Стек технологий | Ключевой результат |
| :--- | :--- | :--- | :--- |
| **[GPU Optimization](./svyaz-automatika-gpu-optimization)** | Computer Vision / MLOps | `PyTorch`, `FP16`, `torch.compile` | **Ускорение инференса ResNet-50 в 2 раза** для ООО «Связь Автоматика» |
| **[Doc Verification API](./ml)** | Backend / OCR + NLP | `Python`, `FastAPI`, `OCR`, `NLP` | REST API для автоматической проверки проектной документации |
| **[Predictive Maintenance](./ml)** | Industrial AI / Time Series | `PyTorch`, `LSTM Autoencoder` | Поиск аномалий в телеметрии промышленного оборудования |
| **[Equipment Recommender](./ml)** | Machine Learning | `Python`, `CatBoost`, `SQL` | ML-система подбора оборудования под технические требования |
| **[Telegram-бот «Синергия»](./tg-bot)** | Bots / Backend | `Python`, `SQLite`, `Docker` | Бот для абитуриентов с админ-панелью и статистикой в Docker |
| **[Схема БД](./database)** | Data Engineering | `SQL`, `Relational DB` | Нормализованная база данных для учета клиентов и заказов |

---

## 📂 Архитектура и описание решений

### 1. ⚡ Оптимизация GPU для ИИ (проект для ООО «Связь Автоматика»)
* **Код проекта:** [`svyaz-automatika-gpu-optimization/`](./svyaz-automatika-gpu-optimization)
* **Бизнес-задача:** Ускорить обработку видеопотока нейросетью **ResNet-50** на промышленном оборудовании.
* **Инженерное решение:** Перевел вычисления в половинную точность (**FP16**), применил компиляцию вычислительных графов (`torch.compile`) и оптимизировал работу с видеопамятью GPU.
* **Результат:** Двукратное увеличение пропускной способности (FPS) на GPU при сохранении исходных метрик точности.

### 2. 🧠 Искусственный интеллект и прикладные ML-сервисы
* **Код проектов:** [`ml/`](./ml)
* **`Doc Verification API` (`FastAPI` + `OCR` + `NLP`):** Асинхронный REST API сервис для автоматического распознавания текста из сканов документов и валидации полей без ручной сверки.
* **`Predictive Maintenance` (`PyTorch`, `LSTM Autoencoder`):** Рекуррентный автоэнкодер для анализа временных рядов с датчиков и раннего выявления отклонений до возникновения аварийных ситуаций.
* **`Equipment Recommender` (`CatBoost`):** Модель градиентного бустинга для автоматического подбора комплектующих и оборудования под заданные технические параметры.

### 3. 🤖 Telegram-боты и автоматизация бизнес-процессов
* **Код проекта:** [`tg-bot/`](./tg-bot)
* **Проект:** Информационный бот Университета «Синергия».
* **Инженерное решение:** Разработал бота на Python с ролевой моделью, административной панелью, сбором статистики обращений и хранением данных в **SQLite**. Полностью упаковал приложение в **Docker-контейнер** для развертывания одной командой.

### 4. 🗄 Проектирование реляционных баз данных
* **Код проекта:** [`database/`](./database)
* **Суть:** Спроектировал нормализованную схему БД (Клиенты, Туры, Заказы, Услуги) и написал полный SQL-скрипт с настройкой первичных и внешних ключей, ограничений целостности и связей.
