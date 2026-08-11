import pygame
import sys
import queue
from config import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, COMMANDS, LIKE_THRESHOLD

class GameEngine:
    def __init__(self, event_queue, test_mode):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("TikTok Battle Arena")
        self.clock = pygame.time.Clock()
        self.event_queue = event_queue
        self.test_mode = test_mode
        self.font = pygame.font.SysFont("Arial", 36)
        
        # Game State
        self.score = 0
        self.likes = 0
        self.followers = 0
        self.like_combo = 0
        self.events_log = []
        
        # Player (Placeholder Rectangle)
        self.player_rect = pygame.Rect(SCREEN_WIDTH//2 - 50, SCREEN_HEIGHT//2 - 50, 100, 100)
        self.player_color = (0, 255, 0)
        
        # Entities (Enemies/Coins)
        self.entities = []

    def process_tiktok_events(self):
        # Proses max 10 event per frame agar tidak freeze
        for _ in range(10):
            try:
                priority, event = self.event_queue.get_nowait()
                self.handle_event(event)
            except queue.Empty:
                break

    def handle_event(self, event):
        etype = event["type"]
        user = event["username"]
        
        if etype == "like":
            self.likes += event["count"]
            self.like_combo += event["count"]
            if self.like_combo >= LIKE_THRESHOLD:
                self.score += 10
                self.like_combo = 0
                self.log_event(f"❤️ {user} triggered LIKE COMBO!")
                self.player_color = (255, 255, 0) # Flash yellow
                
        elif etype == "follow":
            self.followers += 1
            self.score += 100
            self.log_event(f"🎉 {user} FOLLOWED! (+100 Score)")
            
        elif etype == "comment":
            cmd = event["text"]
            if cmd in COMMANDS:
                action = COMMANDS[cmd]
                self.execute_command(action, user)
                
        elif etype == "gift":
            self.score += (event["count"] * 100)
            self.log_event(f"🎁 {user} sent {event['gift_name']}! [{event['level']}]")
            if event["action"] == "spawn_boss":
                self.entities.append({"type": "boss", "rect": pygame.Rect(100, 100, 200, 200), "color": (255, 0, 0)})

    def execute_command(self, action, user):
        self.log_event(f"💬 {user} used {action}")
        if action == "player_attack":
            self.player_color = (255, 100, 100)
        elif action == "move_left":
            self.player_rect.x -= 50
        elif action == "move_right":
            self.player_rect.x += 50
        elif action == "spawn_boss":
            self.entities.append({"type": "boss", "rect": pygame.Rect(100, 100, 200, 200), "color": (255, 0, 0)})

    def log_event(self, msg):
        self.events_log.insert(0, msg)
        if len(self.events_log) > 5:
            self.events_log.pop()

    def handle_test_input(self, event):
        if event.key == pygame.K_l:
            self.event_queue.put((6, {"type": "like", "username": "Tester", "count": 10}))
        elif event.key == pygame.K_f:
            self.event_queue.put((4, {"type": "follow", "username": "Tester"}))
        elif event.key == pygame.K_c:
            self.event_queue.put((5, {"type": "comment", "username": "Tester", "text": "left"}))
        elif event.key == pygame.K_g:
            self.event_queue.put((2, {"type": "gift", "username": "Tester", "gift_name": "Galaxy", "count": 1, "action": "spawn_boss", "level": "Mythic"}))

    def draw(self):
        self.screen.fill((30, 30, 40)) # Background color
        
        # Draw Player
        pygame.draw.rect(self.screen, self.player_color, self.player_rect)
        self.player_color = (0, 255, 0) # Reset color
        
        # Draw Entities
        for e in self.entities:
            pygame.draw.rect(self.screen, e["color"], e["rect"])
            
        # UI HUD
        stats_text = f"❤️ Likes: {self.likes} | 👥 Followers: {self.followers} | ⭐ Score: {self.score}"
        text_surf = self.font.render(stats_text, True, (255, 255, 255))
        self.screen.blit(text_surf, (20, 20))
        
        # Event Log
        for i, log in enumerate(self.events_log):
            log_surf = self.font.render(log, True, (200, 200, 200))
            self.screen.blit(log_surf, (20, 80 + (i * 40)))

        pygame.display.flip()

    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.KEYDOWN and self.test_mode:
                    self.handle_test_input(event)
            
            self.process_tiktok_events()
            self.draw()
            self.clock.tick(FPS)
            
        pygame.quit()
        sys.exit()
