#!/bin/bash

echo "=== Message 1: Starting conversation ==="
RESPONSE=$(curl -s -X POST http://localhost:8000/api/channels/api/messages \
  -H "Content-Type: application/json" \
  -d '{"body": "Hi! I need help with my order"}')

echo "$RESPONSE" | python3 -m json.tool

THREAD_ID=$(echo "$RESPONSE" | python3 -c "import sys,json; print(json.load(sys.stdin)['thread_id'])")
echo -e "\n--- Thread ID: $THREAD_ID ---\n"

echo "=== Message 2: Follow-up ==="
curl -s -X POST http://localhost:8000/api/channels/api/messages \
  -H "Content-Type: application/json" \
  -d "{\"body\": \"My order number is 12345\", \"thread_id\": \"$THREAD_ID\"}" | python3 -m json.tool

echo ""

echo "=== Message 3: Another follow-up ==="
curl -s -X POST http://localhost:8000/api/channels/api/messages \
  -H "Content-Type: application/json" \
  -d "{\"body\": \"Can you check the delivery status?\", \"thread_id\": \"$THREAD_ID\"}" | python3 -m json.tool

echo -e "\n=== Full thread ==="
curl -s http://localhost:8000/api/threads/$THREAD_ID | python3 -m json.tool
