#!/usr/bin/env bash

# Imperatively requires bash (set -o pipefail).
if [ -z "${BASH_VERSION:-}" ]; then
  echo "This script needs bash (set -o pipefail). Run: bash $0" >&2
  exit 2
else
  echo "Initializing Snowflake connector..."
fi
set -euo pipefail
cd "$(dirname "$0")"
: "${CONNECTOR_NAME:?set CONNECTOR_NAME}"
jq --rawfile pk ./keys/rsa_key.p8 \
  --arg pp "${SNOWFLAKE_PRIVATE_KEY_PASSPHRASE-}" \
  --arg cn "$CONNECTOR_NAME" \
  --arg snf "$SNOWFLAKE_URL" \
  --arg db "$SNOWFLAKE_DATABASE_NAME" \
  --arg schema "$SNOWFLAKE_SCHEMA_NAME" \
  --arg user "$SNOWFLAKE_USER_NAME" \
  .name = $cn
  | .config["name"] = $cn
  | .config["topics"] = ("topic_" + $cn)
  | .config["snowflake.private.key"] = ($pk | gsub("\r"; "") | rtrimstr("\n"))
  | .config["snowflake.private.key.passphrase"] = $pp
  | .config["snowflake.url.name"] = $snf
  | .config["snowflake.database.name"] = $db
  | .config["snowflake.schema.name"] = $schema
  | .config["snowflake.user.name"] = $user
  ' snowflake_connector_data.json \
  | curl -s -S -X POST http://connect:8083/connectors \
      -H 'Content-Type: application/json' -d @-
