#!/bin/bash
echo "Installing dependencies for Web-based TikTok Game..."
sudo apt update
sudo apt install -y python3 python3-pip python3-venv

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

echo "Install complete! Copy .env.example to .env and run ./start.sh"
