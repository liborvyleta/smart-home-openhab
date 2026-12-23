#!/bin/bash
 
RESULT=$(python3 /etc/openhab/scripts/goodwejson.py)

echo "$RESULT" | tr '\n' ' '
