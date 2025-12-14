#!/bin/bash
# Set API_TOKEN from .env (Linux / Git Bash / WSL)
# Usage: source exports/scripts/set_api_token.sh

if [ ! -f .env ]; then
  echo ".env not found in project root"
  return 1 2>/dev/null || exit 1
fi

export API_TOKEN=$(sed -n 's/^NOCOBASE_API_TOKEN=//p' .env | tr -d '"')
echo "API_TOKEN set (first 20 chars): ${API_TOKEN:0:20}..."