#!/bin/bash

echo "Starting AI Oversight Experiment..."
echo

# Start ollama serve in a new Terminal window
echo "Starting Ollama server..."
osascript -e 'tell application "Terminal" to do script "ollama serve"'

# Wait a few seconds for the server to start
echo "Waiting for Ollama server to start..."
sleep 5

# Run the Python experiment in another Terminal window
echo "Starting experiment..."
osascript -e 'tell application "Terminal" to do script "cd \"'$(pwd)'\" && python oversight_experiment.py"'

echo
echo "Both terminals opened:"
echo "1. Ollama Server (keep this running)"
echo "2. AI Oversight Experiment"
echo
echo "Press any key to exit this launcher..."
read -n 1 -s