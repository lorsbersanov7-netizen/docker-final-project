# Docker Final Project — Order System

## Описание
Микросервисная система заказов. Пользователь создаёт заказ через order-service,
который проверяет остатки в inventory-service и уведомляет notification-service.
Данные заказов сохраняются в PostgreSQL.

## Сервисы
- order-service (порт 5001) — создание и список заказов
- inventory-service (порт 5002) — проверка остатков
- notification-service (порт 5003) — уведомления
- db — PostgreSQL 16, volume db_data

## Запуск
docker compose up --build -d

## Проверка
curl http://localhost:5001/health
curl -X POST http://localhost:5001/orders -H "Content-Type: application/json" -d '{"product":"apple","qty":2}'
curl http://localhost:5001/orders
curl http://localhost:5003/notifications

## Технологии
Python 3.12, Flask, PostgreSQL 16, Docker, Docker Compose.
