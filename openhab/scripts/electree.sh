#!/bin/bash
 
RESULT=$(python3 /etc/openhab/scripts/electree_price.py)

echo "$RESULT" | tr '\n' ' '
