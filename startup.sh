
#!/bin/bash

# Create a folder for scheduler logs
mkdir -p /home/LogFiles

# Start automatic data collection in the background
python -u services/data_scheduler.py \
    >> /home/LogFiles/data_scheduler.log 2>&1 &

# Start the TeamPulse dashboard
exec python -m streamlit run app.py \
    --server.port 8000 \
    --server.address 0.0.0.0 \
    --server.headless true
