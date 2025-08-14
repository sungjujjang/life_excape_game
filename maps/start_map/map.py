import pygame
from scripts.make_dot import draw_dot_rect
import os, sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class StartMap:
    def __init__(self, change_map_callback, GameManager=None):
        self.game_manager = GameManager
        self.change_map_callback = change_map_callback
        self.bg_color = (0, 0, 0)
        self.screen_size = pygame.display.get_surface().get_size()

        font_path = os.path.join(BASE_DIR, "assets", "PF스타더스트 3.0 ExtraBold.ttf")
        
        self.base_font_size = int(48 * self.screen_size[1] / 540)
        self.font = pygame.font.Font(font_path, self.base_font_size)
        
        btntext = "시작하기"
        btn_width, btn_height = (len(btntext) * self.base_font_size * 1.3, self.base_font_size * 1.5)
        btn_x = (self.screen_size[0] - btn_width) // 2
        btn_y = int(self.screen_size[1] * 0.5)
        
        self.button_rect = pygame.Rect(btn_x, btn_y, btn_width, btn_height)
        self.btn_text = self.font.render(btntext, True, (0, 0, 0))
        self.btn_text_rect = self.btn_text.get_rect(center=self.button_rect.center)
        
        self.GRAY = (50, 50, 50)
        
        self.text1 = self.font.render("Life", True, (255, 255, 255))
        self.text2 = self.font.render("Escape", True, (255, 255, 255))

        self.text1_rect = self.text1.get_rect(center=(self.screen_size[0] // 2,
                                            self.screen_size[1] * 0.3 - self.base_font_size // 1.5))
        self.text2_rect = self.text2.get_rect(center=(self.screen_size[0] // 2,
                                            self.screen_size[1] * 0.3 + self.base_font_size // 1.5))
        
        quit_btntext = "종료하기"
        quit_btn_width, quit_btn_height = (len(quit_btntext) * self.base_font_size * 1.3, self.base_font_size * 1.5)
        
        self.quit_button_rect = pygame.Rect(btn_x, btn_y+btn_height*1.2, quit_btn_width, quit_btn_height)
        self.quit_btn_text = self.font.render(quit_btntext, True, (0, 0, 0))
        self.quit_btn_text_rect = self.btn_text.get_rect(center=self.quit_button_rect.center)
        
        self.character = pygame.image.load("./assets/character/animation/run/right/run_right_1.png")

        orig_width, orig_height = self.character.get_size()
        
        target_height = int(self.screen_size[1] * 0.2)
        scale_ratio = target_height / orig_height
        
        target_width = int(orig_width * scale_ratio)
        self.character = pygame.transform.scale(self.character, (target_width, target_height))
        
        self.character_image_rect = self.character.get_rect()
        self.character_image_rect.bottomleft = (-100, self.screen_size[1])
        
        self.image_list = [
            "./assets/character/animation/run/right/run_right_1.png",
            "./assets/character/animation/run/right/run_right_2.png",
            "./assets/character/animation/run/right/run_right_3.png",
            "./assets/character/animation/run/right/run_right_4.png",
            "./assets/character/animation/run/right/run_right_5.png",
        ]
        
        self.current_image_index = 0

    def handle_events(self, events):
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if self.button_rect.collidepoint(event.pos):
                        self.change_map_callback("Main")
                        self.game_manager.play_start_window_sound()
                    elif self.quit_button_rect.collidepoint(event.pos):
                        pygame.quit()
                        sys.exit()

    def update(self, screen):
        self.character_image_rect.x += 2
        if self.character_image_rect.x > screen.get_width() + 100:
            self.character_image_rect.x = -100
            
            
        # print(abs(self.character_image_rect.x))
        if abs(self.character_image_rect.x) % 40 == 0:
            # print(self.character_image_rect.x, len(self.image_list))
            if self.current_image_index + 1 <= len(self.image_list)-1:
                self.current_image_index += 1
            else:
                self.current_image_index = 0
                
            self.character = pygame.image.load(self.image_list[self.current_image_index])
            orig_width, orig_height = self.character.get_size()
            target_height = int(self.screen_size[1] * 0.2)
            scale_ratio = target_height / orig_height
            target_width = int(orig_width * scale_ratio)
            self.character = pygame.transform.scale(self.character, (target_width, target_height))

    def draw(self, screen):
        screen.fill(self.bg_color)
        
        mouse_pos = pygame.mouse.get_pos()
        if self.button_rect.collidepoint(mouse_pos):
            draw_dot_rect(screen, self.button_rect, self.GRAY, (80, 180, 255), gap=0, dot_size=10)
        else:
            draw_dot_rect(screen, self.button_rect, self.GRAY, (255, 255, 255), gap=0, dot_size=10)
            
        if self.quit_button_rect.collidepoint(mouse_pos):
            draw_dot_rect(screen, self.quit_button_rect, self.GRAY, (80, 180, 255), gap=0, dot_size=10)
        else:
            draw_dot_rect(screen, self.quit_button_rect, self.GRAY, (255, 255, 255), gap=0, dot_size=10)
        
        screen.blit(self.btn_text, self.btn_text_rect)
        screen.blit(self.quit_btn_text, self.quit_btn_text_rect)
        screen.blit(self.text1, self.text1_rect)
        screen.blit(self.text2, self.text2_rect)
        screen.blit(self.character, self.character_image_rect)