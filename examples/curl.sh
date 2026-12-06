#!/usr/bin/env bash
# Realtor API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the Realtor API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh property_search "Austin, TX"
#   bash examples/curl.sh property_detail "<listing url>" # listings 结果里的 url / the url from a listings result
#   bash examples/curl.sh search "Austin, TX"             # 城市, 州 或邮编 / a city, state or ZIP
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <property_search|property_detail|search> <value>"}
value=${2:?"value: a city and state, a ZIP code or a listing url"}

case "$action" in
  property_search | search) params="{\"keyword\":\"$value\"}" ;;
  property_detail)          params="{\"url\":\"$value\"}" ;;
  *) echo "unknown action: $action (use property_search, property_detail or search)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"realtor\",\"action\":\"$action\",\"params\":$params}"
echo
