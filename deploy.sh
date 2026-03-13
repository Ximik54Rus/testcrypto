#!/bin/bash
cd crypto-footprint || { echo "Создайте папку crypto-footprint"; exit 1; }
docker-compose up -d
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000 --reload &
echo "✅ Сервер запущен на http://localhost:8000"
echo "🔥 Live Footprint BTC/USDT готов!"
