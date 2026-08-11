import asyncio
import threading
import os
import time
import traceback
from flask import Flask, send_from_directory
from flask_socketio import SocketIO
from dotenv import load_dotenv

# TikTok Live
from TikTokLive import TikTokLiveClient
from TikTokLive.events import ConnectEvent, CommentEvent, LikeEvent, GiftEvent, FollowEvent

load_dotenv()
TIKTOK_USERNAME = os.getenv("TIKTOK_USERNAME", "sueb_thunder")
PORT = int(os.getenv("PORT", 8080))

app = Flask(__name__, static_folder='static')
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/panel')
def panel():
    return send_from_directory(app.static_folder, 'panel.html')

@app.route('/<path:path>')
def static_files(path):
    return send_from_directory(app.static_folder, path)

# Endpoint for test panel to trigger events
@socketio.on('test_event')
def handle_test(data):
    event_type = data.get('type')
    if event_type == 'like':
        socketio.emit('like', {'username': 'Tester', 'count': 10})
    elif event_type == 'comment':
        socketio.emit('comment', {'username': 'Tester', 'text': data.get('text', 'attack')})
    elif event_type == 'gift':
        socketio.emit('gift', {'username': 'Tester', 'gift_name': 'Galaxy', 'count': 1})
    elif event_type == 'follow':
        socketio.emit('follow', {'username': 'Tester'})

def start_tiktok():
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    client = TikTokLiveClient(unique_id=TIKTOK_USERNAME)

    @client.on(ConnectEvent)
    async def on_connect(event: ConnectEvent):
        print(f"[TikTok] Connected to {event.room_id}")
        socketio.emit('sys_message', {'msg': f'Connected to {TIKTOK_USERNAME}'})

    @client.on(LikeEvent)
    async def on_like(event: LikeEvent):
        socketio.emit('like', {'username': event.user.unique_id, 'count': event.like_count})

    @client.on(FollowEvent)
    async def on_follow(event: FollowEvent):
        socketio.emit('follow', {'username': event.user.unique_id})

    @client.on(CommentEvent)
    async def on_comment(event: CommentEvent):
        socketio.emit('comment', {'username': event.user.unique_id, 'text': event.comment.lower()})

    @client.on(GiftEvent)
    async def on_gift(event: GiftEvent):
        socketio.emit('gift', {
            'username': event.user.unique_id,
            'gift_name': event.gift.name,
            'count': event.gift.count
        })

    while True:
        try:
            print(f"Connecting to TikTok: {TIKTOK_USERNAME}...")
            client.run()
        except Exception as e:
            print(f"[TikTok Error] {repr(e)}")
            time.sleep(5)

if __name__ == '__main__':
    print(f"==================================================")
    print(f"🚀 GAME RUNNING ON: http://0.0.0.0:{PORT}")
    print(f"🛠️  TEST PANEL   : http://0.0.0.0:{PORT}/panel")
    print(f"==================================================")
    
    tiktok_thread = threading.Thread(target=start_tiktok, daemon=True)
    tiktok_thread.start()
    
    socketio.run(app, host='0.0.0.0', port=PORT, allow_unsafe_werkzeug=True)
