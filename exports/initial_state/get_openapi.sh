#!/bin/bash
# Скрипт для получения OpenAPI документации с NocoBase сервера
# Использование: ./exports/initial_state/get_openapi.sh

API_URL="http://127.0.0.1:13001"
OUTPUT_FILE="exports/initial_state/openapi.json"

if [ -z "$API_TOKEN" ]; then
  echo "ERROR: API_TOKEN not set"
  echo "Run: source exports/scripts/set_api_token.sh"
  exit 1
fi

echo "Fetching OpenAPI documentation from $API_URL..."

curl -sS \
  -H "Authorization: Bearer $API_TOKEN" \
  "$API_URL/api/__openapi" \
  > "$OUTPUT_FILE"

if [ $? -eq 0 ]; then
  SIZE=$(wc -c < "$OUTPUT_FILE")
  echo "✓ Saved to $OUTPUT_FILE ($SIZE bytes)"
else
  echo "✗ Failed to fetch OpenAPI"
  exit 1
fi
