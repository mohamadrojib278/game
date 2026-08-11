import argparse
import threading
import queue
import time
from game.engine import GameEngine
from tiktok.client import start_tiktok_client
from server.api import start_server
from database.db import init_db

# Priority Queue untuk memproses event tanpa freeze
event_queue = queue.PriorityQueue()

def run_game(test_mode):
    engine = GameEngine(event_queue, test_mode)
    engine.run()

def main():
    parser = argparse.ArgumentParser(description='TikTok LIVE Interactive Game')
    parser.add_argument('--test', action='store_true', help='Run in test mode without connecting to TikTok')
    args = parser.parse_args()

    # Init Database
    init_db()

    # Start Web Dashboard / Server
    server_thread = threading.Thread(target=start_server, daemon=True)
    server_thread.start()

    # Start TikTok Client
    if not args.test:
        tiktok_thread = threading.Thread(target=start_tiktok_client, args=(event_queue,), daemon=True)
        tiktok_thread.start()
    else:
        print("[TEST MODE] Press L(Like), F(Follow), C(Comment), G(Gift), B(Boss) in Game Window")

    # Start Game Engine (Must run in main thread for Pygame on some OS)
    run_game(args.test)

if __name__ == "__main__":
    main()
