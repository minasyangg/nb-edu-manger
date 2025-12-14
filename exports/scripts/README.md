Folder: exports/scripts

Purpose:
- Store helper scripts to call the local NocoBase API and follow encoding rules (UTF-8).
- These scripts are safe templates; edit JSON payloads under exports/initial_state/ before running.

Files:
- set_api_token.sh - loads NOCOBASE_API_TOKEN from .env into $API_TOKEN
- create_field_template.sh - template to POST a field creation to /api/collections/{collection}/fields:create

Usage example:
1) source exports/scripts/set_api_token.sh
2) Create UTF-8 JSON file exports/initial_state/temp_field.json with payload
3) ./exports/scripts/create_field_template.sh courses exports/initial_state/temp_field.json

Notes:
- Ensure files are saved in UTF-8 without BOM.
- If jq is not installed, install it or remove the pipe to jq in the script.
- Always prefer copying the exact request from DevTools (Network) to avoid UI mismatches.