import pygame
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class ClearMap:
    def __init__(self, change_map_callback, GameManager=None):
        self.game_manager = GameManager
        self.change_map_callback = change_map_callback
        self.screen_size = pygame.display.get_surface().get_size()

        # 배경 이미지 로드 및 어둡게 처리
        bg_image_path = os.path.join(BASE_DIR, "assets", "back.jpg")
        self.bg_image = pygame.image.load(bg_image_path).convert()
        self.bg_image = pygame.transform.scale(self.bg_image, self.screen_size)
        self.dark_overlay = pygame.Surface(self.screen_size, pygame.SRCALPHA)
        self.dark_overlay.fill((0, 0, 0, 180))  # 투명도 있는 검정색 (어둡게)

        font_path = os.path.join(BASE_DIR, "assets", "PF스타더스트 3.0 ExtraBold.ttf")

        # 텍스트 크기 조정
        self.base_font_size = int(48 * self.screen_size[1] / 540)
        self.font = pygame.font.Font(font_path, self.base_font_size)

        # "클리어!" 텍스트
        self.title_text = self.font.render("클리어!", True, (255, 255, 255))
        self.title_rect = self.title_text.get_rect(center=(self.screen_size[0] // 2,
                                                           self.screen_size[1] * 0.3))

        # 버튼 텍스트 (계속하기)
        btn_text = "계속하기"
        btn_width = len(btn_text) * self.base_font_size * 1.2
        btn_height = self.base_font_size * 1.5
        btn_x = (self.screen_size[0] - btn_width) // 2
        btn_y = int(self.screen_size[1] * 0.5)

        self.button_rect = pygame.Rect(btn_x, btn_y, btn_width, btn_height)
        self.btn_text_render = self.font.render(btn_text, True, (0, 0, 0))
        self.btn_text_rect = self.btn_text_render.get_rect(center=self.button_rect.center)

        # 추가 텍스트
        self.info_text = self.font.render("폴더 B를 열어서 계속해주세요", True, (200, 200, 200))
        self.info_text_rect = self.info_text.get_rect(center=(self.screen_size[0] // 2,
                                                              self.screen_size[1] * 0.75))

        self.GRAY = (50, 50, 50)
        
    def handle_events(self, events):
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.button_rect.collidepoint(event.pos):
                    self.change_map_callback("Main")

    def update(self, screen):
        pass

    def draw(self, screen):
        from scripts.make_dot import draw_dot_rect

        # 배경 이미지 + 어두운 오버레이
        screen.blit(self.bg_image, (0, 0))
        screen.blit(self.dark_overlay, (0, 0))

        # 버튼
        mouse_pos = pygame.mouse.get_pos()
        if self.button_rect.collidepoint(mouse_pos):
            draw_dot_rect(screen, self.button_rect, self.GRAY, (80, 180, 255), gap=0, dot_size=10)
        else:
            draw_dot_rect(screen, self.button_rect, self.GRAY, (255, 255, 255), gap=0, dot_size=10)

        # 텍스트 출력
        screen.blit(self.title_text, self.title_rect)
        screen.blit(self.btn_text_render, self.btn_text_rect)
        screen.blit(self.info_text, self.info_text_rect)
