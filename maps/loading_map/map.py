import pygame
import os
import pygame

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class LoadingMap:
    def __init__(self, change_map_callback):
        self.change_map_callback = change_map_callback
        self.alpha_ratio = -0.3
        self.screen_size = pygame.display.get_surface().get_size()
        # print(f"{self.screen_size}") 
        self.bg_color = (0, 0, 0)

    def handle_events(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.change_map_callback("Start")

    def update(self, screen):
        if self.alpha_ratio < 1.0:
            self.alpha_ratio += 0.01
        else:
            pygame.time.delay(2000)
            self.change_map_callback("Start")

    def draw(self, screen):
        screen.fill(self.bg_color)
        logo_path = os.path.join(BASE_DIR, "assets", "logo.png")
        logo = pygame.image.load(logo_path)
        logo.set_alpha(int(255 * self.alpha_ratio)) # 10%
        screen.blit(logo, (self.screen_size[0] // 2 - logo.get_width() // 2,
                self.screen_size[1] // 2 - logo.get_height() // 2))