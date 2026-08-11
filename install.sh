#!/bin/bash
echo "Installing dependencies for TikTok LIVE Game..."
sudo apt update
sudo apt install -y python3 python3-pip python3-venv sqlite3

# Create Virtual Environment
python3 -m venv venv
source venv/bin/activate

# Install requirements
pip install -r requirements.txt

# Create necessary directories
mkdir -p assets/images assets/sounds assets/music database/data logs

echo "Installation complete! Please copy .env.example to .env and edit it."
