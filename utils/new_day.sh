#!/usr/bin/env bash
# Usage: ./utils/new_day.sh [year] [day]
# Defaults to today's year and day. Never overwrites an existing file.
set -euo pipefail

year="${1:-$(date +%Y)}"
day="${2:-$(date +%-d)}"

if ! [[ "$year" =~ ^[0-9]{4}$ ]] || (( year < 2015 )); then
    echo "Invalid year: $year" >&2
    exit 1
fi
if ! [[ "$day" =~ ^[0-9]{1,2}$ ]] || (( 10#$day < 1 || 10#$day > 25 )); then
    echo "Invalid day: $day (must be 1-25)" >&2
    exit 1
fi
day=$((10#$day))

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
root="$(dirname "$script_dir")"
template="$script_dir/day_template.py.txt"
target="$root/$year/$(printf 'day_%02d.py' "$day")"

if [[ -e "$target" ]]; then
    echo "Already exists: $target" >&2
    exit 1
fi

mkdir -p "$root/$year"
sed -e "s/{{YEAR}}/$year/g" -e "s/{{DAY}}/$day/g" "$template" > "$target"
echo "Created $target"
