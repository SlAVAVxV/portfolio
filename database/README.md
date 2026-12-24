<div align="center">

# 🗄 Проектирование реляционной базы данных «Туризм»

![SQL](https://img.shields.io/badge/SQL-DDL_%26_DML-4479A1?style=for-the-badge&logo=postgresql&logoColor=white)
![Normalization](https://img.shields.io/badge/Normal_Form-3NF-2EA44F?style=for-the-badge)

**Нормализованная архитектура реляционной БД для учета клиентов, туристических пакетов, заказов и дополнительных услуг.**

</div>

---

## 🏗 Схема данных и сущности

База данных спроектирована в третьей нормальной форме (**3NF**) для исключения избыточности данных и обеспечения ссылочной целостности:

| Таблица | Назначение | Ключи и связи |
| :--- | :--- | :--- |
| **`Clients`** | Справочник клиентов (ФИО, контакты, паспортные данные) | `PRIMARY KEY (client_id)` |
| **`Tours`** | Каталог туристических направлений, дат и базовой стоимости | `PRIMARY KEY (tour_id)` |
| **`Orders`** | Регистрация бронирований и заказов клиентов | `PRIMARY KEY (order_id)`, `FOREIGN KEY (client_id, tour_id)` |
| **`Services`** | Справочник дополнительных услуг (трансфер, страховка, экскурсии) | `PRIMARY KEY (service_id)` |
| **`Ordered_Services`** | Связующая таблица (многие-ко-многим) между заказами и услугами | `FOREIGN KEY (order_id, service_id)` |

---

## 📂 Состав директории

* [`tourism_schema.sql`](./tourism_schema.sql) — полный SQL-скрипт развертывания структуры таблиц, первичных/внешних ключей и ограничений целостности (`NOT NULL`, `UNIQUE`, `CHECK`).

---

## 🚀 Развертывание схемы

```bash
# Пример развертывания в PostgreSQL или SQLite
psql -U postgres -d tourism_db -f tourism_schema.sql
# или для SQLite:
sqlite3 tourism.db < tourism_schema.sql
```

---
<div align="center">
Автор: Вячеслав Саранчин (<a href="https://github.com/SIAVAVxV">SIAVAVxV</a>) · <a href="https://t.me/AIGenesiss">Telegram</a>
</div>
