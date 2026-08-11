import asyncio
from TikTokLive import TikTokLiveClient
from TikTokLive.events import ConnectEvent, CommentEvent, LikeEvent, GiftEvent, FollowEvent
from config import TIKTOK_USERNAME, PRIORITY, GIFT_REWARDS
import time

def start_tiktok_client(event_queue):
    # Setup asyncio loop for this thread
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

    client = TikTokLiveClient(unique_id=TIKTOK_USERNAME)

    @client.on(ConnectEvent)
    async def on_connect(event: ConnectEvent):
        print(f"[TikTok] Connected to Room ID: {event.room_id}")

    @client.on(LikeEvent)
    async def on_like(event: LikeEvent):
        event_queue.put((PRIORITY["like"], {
            "type": "like",
            "username": event.user.unique_id,
            "count": event.like_count
        }))

    @client.on(FollowEvent)
    async def on_follow(event: FollowEvent):
        event_queue.put((PRIORITY["follow"], {
            "type": "follow",
            "username": event.user.unique_id
        }))

    @client.on(CommentEvent)
    async def on_comment(event: CommentEvent):
        event_queue.put((PRIORITY["comment"], {
            "type": "comment",
            "username": event.user.unique_id,
            "text": event.comment.lower()
        }))

    @client.on(GiftEvent)
    async def on_gift(event: GiftEvent):
        gift_name = event.gift.name
        gift_data = GIFT_REWARDS.get(gift_name, {"score": 1, "action": "spawn_coin", "level": "Common"})
        prio = PRIORITY.get(gift_data["level"], 3)
        
        event_queue.put((prio, {
            "type": "gift",
            "username": event.user.unique_id,
            "gift_name": gift_name,
            "count": event.gift.count,
            "action": gift_data["action"],
            "level": gift_data["level"]
        }))

    while True:
        try:
            client.run()
        except Exception as e:
            print(f"[TikTok Error] {e}. Reconnecting in 5 seconds...")
            time.sleep(5)
