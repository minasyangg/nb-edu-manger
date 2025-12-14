#!/bin/bash
# Template: create a field for a collection using the same API the UI uses
# Usage:
#   1) source exports/scripts/set_api_token.sh
#   2) edit temp_field.json (UTF-8)
#   3) ./exports/scripts/create_field_template.sh courses temp_field.json

API="http://127.0.0.1:13001"
COLLECTION="$1"
JSON_FILE="$2"

if [ -z "$COLLECTION" ] || [ -z "$JSON_FILE" ]; then
  echo "Usage: $0 <collectionName> <jsonFile>"
  exit 1
fi

if [ ! -f "$JSON_FILE" ]; then
  echo "JSON file not found: $JSON_FILE"
  exit 1
fi

if [ -z "$API_TOKEN" ]; then
  echo "API_TOKEN not set. Run: source exports/scripts/set_api_token.sh"
  exit 1
fi

curl -v -sS \
  -H "Authorization: Bearer $API_TOKEN" \
  -H "Content-Type: application/json; charset=utf-8" \
  -d @"$JSON_FILE" \
  "$API/api/collections/$COLLECTION/fields:create" \
  | jq .

# Response saved to stdout; redirect if you need to save to a file
# Example temp_field.json content (UTF-8):
# {
#   "name": "title",
#   "interface": "input",
#   "type": "string",
#   "uiSchema": {"type":"string","x-component":"Input","title":"Название"},
#   "required": true
# }
