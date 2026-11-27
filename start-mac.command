#!/bin/bash
cd "$(dirname "$0")"
python3 launch.py
result=$?
if [ "$result" -ne 0 ]; then
  echo 'Could not start. Install Python 3.10+ from python.org and try again.'
  read -r -p 'Press Enter to close.'
fi
exit "$result"
