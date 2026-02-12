#!/bin/bash
# Script to start all agents in separate terminal windows (macOS)

echo "🚀 Starting all agents..."

# Check if running on macOS
if [[ "$OSTYPE" == "darwin"* ]]; then
    # macOS - use Terminal app
    osascript <<EOF
tell application "Terminal"
    # Start Research Agent
    do script "cd '$(pwd)' && source ../../../venv/bin/activate && python researcher_agent.py"

    # Wait a bit then start Writer Agent
    delay 2
    do script "cd '$(pwd)' && source ../../../venv/bin/activate && python writer_agent.py"

    # Wait a bit then start Orchestrator Agent
    delay 2
    do script "cd '$(pwd)' && source ../../../venv/bin/activate && python orchestrator_agent.py"

    activate
end tell
EOF
    echo "✅ All agents started in separate terminal windows!"
else
    # Linux/Other - start in background with nohup
    echo "Starting agents in background..."
    source ../../../venv/bin/activate
    nohup python researcher_agent.py > researcher.log 2>&1 &
    sleep 2
    nohup python writer_agent.py > writer.log 2>&1 &
    sleep 2
    nohup python orchestrator_agent.py > orchestrator.log 2>&1 &
    echo "✅ All agents started! Check *.log files for output"
fi
