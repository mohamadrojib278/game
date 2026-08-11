import os
from dotenv import load_dotenv

load_dotenv()

TIKTOK_USERNAME = os.getenv("TIKTOK_USERNAME", "test_user")
PORT = int(os.getenv("GAME_PORT", 8080))

# Layar & FPS
SCREEN_WIDTH = 1920
SCREEN_HEIGHT = 1080
FPS = 60

# Like System
LIKE_THRESHOLD = 10

# Comment Commands Mapping
COMMANDS = {
    "attack": "player_attack",
    "jump": "player_jump",
    "left": "move_left",
    "right": "move_right",
    "boss": "spawn_boss",
    "heal": "heal_player"
}

# Gift Rewards Mapping
GIFT_REWARDS = {
    "Rose": {"score": 10, "action": "spawn_coin", "level": "Common"},
    "TikTok": {"score": 100, "action": "spawn_enemy", "level": "Rare"},
    "Galaxy": {"score": 1000, "action": "spawn_boss", "level": "Mythic"}
}

# Event Priorities (Lower number = Higher Priority)
PRIORITY = {
    "Mythic": 1,
    "Legendary": 2,
    "Epic": 3,
    "follow": 4,
    "comment": 5,
    "like": 6,
    "test": 7
}
