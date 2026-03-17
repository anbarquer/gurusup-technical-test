#!/bin/bash

curl -s -X POST http://localhost:8000/api/channels/api/messages \
  -H "Content-Type: application/json" \
  -d '{"body": "Hello! What can you help me with?"}' | python3 -m json.tool
