#!/bin/bash

lsof -i :8000
PID=$(lsof -ti :8000)
if [ -n "$PID" ]; then
	echo "Killing process on port 8000: $PID"
	kill -9 $PID
else
	echo "No process found on port 8000."
fi