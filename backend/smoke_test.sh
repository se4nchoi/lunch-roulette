#!/usr/bin/env bash
set -e

BACKEND_DIR="/mnt/c/Users/user/Documents/antigravity/joyful-mendel/backend"
cd "$BACKEND_DIR"
source .venv/bin/activate

# Start server in background, capture logs
uvicorn app.main:app --port 8000 > /tmp/uvicorn.log 2>&1 &
SERVER_PID=$!

echo "Server PID: $SERVER_PID"

# Wait for server to be ready (up to 20s)
for i in $(seq 1 20); do
  if curl -s http://localhost:8000/api/health > /dev/null 2>&1; then
    echo "Server ready after ${i}s"
    break
  fi
  sleep 1
done

echo "=== Health check ==="
curl -s http://localhost:8000/api/health

echo ""
echo "=== Restaurant search (5km radius, Seoul) ==="
curl -s "http://localhost:8000/api/restaurants/search?lat=37.5700&lng=127.0088&radius=5000" | python3 -m json.tool

echo ""
echo "=== Restaurant detail ==="
curl -s "http://localhost:8000/api/restaurants/1" | python3 -m json.tool

kill $SERVER_PID 2>/dev/null
echo ""
echo "SMOKE TEST DONE"
