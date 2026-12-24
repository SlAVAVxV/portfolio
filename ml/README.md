<div align="center">

# 🧠 Прикладные AI & ML решения

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![CatBoost](https://img.shields.io/badge/CatBoost-ML-FFCC00?style=for-the-badge&logo=yandex&logoColor=black)

**Модули машинного обучения, компьютерного зрения и обработки естественного языка для автоматизации инженерных и бизнес-задач.**

</div>

---

## 📊 Состав директории

| Модуль | Задача | Стек технологий | Ключевой результат |
| :--- | :--- | :--- | :--- |
| **[`doc-verification/`](./doc-verification)** | Автоматическая проверка проектной документации | `FastAPI`, `OCR`, `NLP`, `Regex` | REST API сервис извлечения и валидации параметров по требованиям ГОСТ |
| **[`predictive-maintenance/`](./predictive-maintenance)** | Предиктивная диагностика оборудования | `PyTorch`, `LSTM Autoencoder`, `NumPy` | Детекция аномалий в многомерных временных рядах телеметрии с датчиков |
| **[`equipment-recommender/`](./equipment-recommender)** | Интеллектуальный подбор оборудования | `CatBoost`, `Scikit-learn`, `Pandas` | ML-модель ранжирования и подбора комплектующих под ТЗ |

---

## 🏗 Архитектура модулей

### 1. 📄 `doc-verification` — Сервис верификации документации
* **Проблема:** Ручная сверка спецификаций, кабельных журналов и проектной документации занимает часы и приводит к ошибкам из-за человеческого фактора.
* **Решение:** Асинхронный микросервис на **FastAPI**, принимающий сканы/PDF-документы, извлекающий текстовые сущности через **OCR** и проверяющий соответствие технических параметров нормативным правилам.
* **Структура:** `doc-verification/src/`

### 2. 📈 `predictive-maintenance` — Поиск аномалий в телеметрии
* **Проблема:** Внезапный выход из строя промышленных агрегатов приводит к дорогостоящим простоям.
* **Решение:** Нейросеть **LSTM Autoencoder** на PyTorch, обученная на нормальных режимах работы оборудования. При росте ошибки реконструкции (MAE/MSE) выше порога система сигнализирует о ранней деградации узла.
* **Структура:** `predictive-maintenance/src/`

### 3. ⚙️ `equipment-recommender` — Рекомендательная система оборудования
* **Проблема:** Сложность быстрого подбора совместимых датчиков и модулей АСУ ТП среди тысяч позиций каталога.
* **Решение:** Модель градиентного бустинга (**CatBoost**), оценивающая совместимость и оптимальность конфигурации под заданные условия эксплуатации.
* **Структура:** `equipment-recommender/src/`

---

## 🚀 Быстрый старт

```bash
# 1. Клонирование репозитория и переход в директорию
git clone https://github.com/SIAVAVxV/portfolio.git
cd portfolio/ml

# 2. Установка зависимостей
pip install torch fastapi uvicorn catboost scikit-learn pandas numpy

# 3. Запуск модуля (пример для сервиса проверки документов)
uvicorn doc-verification.src.main:app --reload
```

---
<div align="center">
Автор: Вячеслав Саранчин (<a href="https://github.com/SIAVAVxV">SIAVAVxV</a>) · <a href="https://t.me/AIGenesiss">Telegram</a>
</div>
