# 🛡️ KrasCTF Platform

**Образовательная CTF-платформа для Красноярского колледжа отраслевых технологий и предпринимательства**

## 🎯 Цель проекта
Создание практической платформы для обучения студентов основам информационной безопасности через интерактивные лабораторные работы.

## 🚀 Быстрый старт

### Вариант 1: Docker (рекомендуется)
```bash
# Собрать и запустить все сервисы
docker-compose up -d --build

# Проверить статус
docker-compose ps

# Остановить
docker-compose down
```

### Вариант 2: Локальный запуск
```bash
# Лаборатория шифра Цезаря (консоль)
python challenges/crypto/caesar/caesar_lab.py

# Веб-интерфейс лаборатории
python challenges/crypto/caesar/web_interface.py
# Открыть http://localhost:8080

# FastAPI бэкенд
cd backend
uvicorn app:app --reload
# Открыть http://localhost:8000/docs
```
