#!/bin/sh
# Turns on the tiny Linux computer that Docker needs.
export PATH="$HOME/ocp-tools/bin:$PATH"
colima start --cpu 2 --memory 4 --disk 30
