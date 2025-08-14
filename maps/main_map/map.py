import pygame
import os
import math
import pygame
from scripts.make_msgbox import draw_pixel_bubble
from scripts.animate_func import *

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

open_state = {
    "Folder_A": False,
    "Folder_B": False,
    "Folder_C": False,
    "notepad": False,
    "amhopyo": False,
}

global chracter_rect
global clear_state
global clear_Game
global first_game_clear
first_game_clear = False
clear_Game = False
clear_state = False
chracter_rect = None
    
import pygame
import os

class ImageWindow:
    def __init__(self, screen, image_path, name="ImageWindow"):
        self.screen = screen

        # 이미지 로드
        img = pygame.image.load(image_path).convert()
        ow, oh = img.get_size()

        # 화면 절반 크기에 맞춰 비율 유지
        max_width = screen.get_width() // 2
        max_height = screen.get_height() // 2
        scale_ratio = min(max_width / ow, max_height / oh)
        new_w = int(ow * scale_ratio)
        new_h = int(oh * scale_ratio)
        self.image = pygame.transform.smoothscale(img, (new_w, new_h))

        # 상단바 높이
        self.topbar_height = int(screen.get_height() * 0.045)

        # 전체 창 크기 (상단바 + 이미지)
        total_height = self.topbar_height + new_h
        self.rect = pygame.Rect(
            (screen.get_width() - new_w) // 2,
            (screen.get_height() - total_height) // 2,
            new_w,
            total_height
        )

        # 이미지 위치
        self.image_rect = self.image.get_rect(topleft=(self.rect.x, self.rect.y + self.topbar_height))

        # 상단바
        self.window_topbar = pygame.Surface((new_w, self.topbar_height))
        self.window_topbar.fill((200, 200, 200))
        self.window_topbar_rect = self.window_topbar.get_rect(topleft=(self.rect.x, self.rect.y))

        # 닫기 버튼
        close_button_size = self.topbar_height
        self.close_button = pygame.Surface((close_button_size, close_button_size))
        self.close_button.fill((255, 0, 0))
        font = pygame.font.SysFont(None, int(close_button_size * 0.6))
        close_text = font.render("X", True, (255, 255, 255))
        close_text_rect = close_text.get_rect(center=(close_button_size // 2, close_button_size // 2))
        self.close_button.blit(close_text, close_text_rect)
        self.close_button_rect = self.close_button.get_rect(topright=self.window_topbar_rect.topright)

        # 드래그
        self.mouse_pressed = False
        self.mouse_x = 0
        self.mouse_y = 0

        self.open = True
        self.name = name

    def event_handler(self, events):
        global open_state
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.close_button_rect.collidepoint(event.pos):
                    open_state["amhopyo"] = False
                if self.window_topbar_rect.collidepoint(event.pos):
                    self.mouse_pressed = True
                    self.mouse_x, self.mouse_y = event.pos

            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                self.mouse_pressed = False

    def update(self):
        if self.mouse_pressed:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            dx = mouse_x - self.mouse_x
            dy = mouse_y - self.mouse_y

            # 전체 창, 상단바, 닫기 버튼, 이미지 이동
            self.rect.x += dx
            self.rect.y += dy
            self.window_topbar_rect.x += dx
            self.window_topbar_rect.y += dy
            self.close_button_rect.x += dx
            self.close_button_rect.y += dy
            self.image_rect.x += dx
            self.image_rect.y += dy

            self.mouse_x, self.mouse_y = mouse_x, mouse_y

    def draw(self, screen):
        screen.blit(self.window_topbar, self.window_topbar_rect)
        screen.blit(self.close_button, self.close_button_rect)
        # 이미지
        screen.blit(self.image, self.image_rect)

class Notepad:
    def __init__(self, screen, correct_answer="ANSWER", change_map_callback=None):
        self.screen = screen
        self.screen_size = screen.get_size()
        sw, sh = self.screen_size
        
        self.change_map_callback = change_map_callback
        self.correct_answer = correct_answer.upper()  # 정답을 대문자로 저장
        self.input_text = ""  # 현재 입력된 텍스트
        self.max_length = 10  # 최대 입력 글자 수
        
        # 노트패드 창 Surface (화면의 40%)
        self.surface = pygame.Surface((sw * 0.4, sh * 0.3))
        self.surface.fill((255, 255, 255))
        self.rect = self.surface.get_rect(center=(sw // 2, sh // 2))

        # 폰트 설정
        font_size = int(sh * 0.025)  # 폰트 크기
        self.font = pygame.font.Font(os.path.join(BASE_DIR, "assets", "PF스타더스트 3.0 ExtraBold.ttf"), font_size)
        
        # 제목 텍스트 ("정답을 입력하세요")
        self.title_text = self.font.render("정답을 입력하세요", True, (0, 0, 0))
        title_margin_x = int(sw * 0.01)
        title_margin_y = int(sh * 0.015)
        self.title_rect = self.title_text.get_rect(topleft=(self.rect.x + title_margin_x, self.rect.y + title_margin_y))
        
        # 입력창 설정
        input_box_width = int(sw * 0.3)
        input_box_height = int(sh * 0.04)
        self.input_box = pygame.Rect(
            self.rect.centerx - input_box_width // 2,
            self.rect.centery - input_box_height // 2,
            input_box_width,
            input_box_height
        )
        
        # 윈도우 상단 바
        self.topbar_height = int(sh * 0.045)
        self.window_topbar = pygame.Surface((self.surface.get_width(), self.topbar_height))
        self.window_topbar.fill((200, 200, 200))
        self.window_topbar_rect = self.window_topbar.get_rect(topleft=self.rect.topleft)

        # 닫기 버튼
        close_button_size = self.topbar_height
        self.close_button = pygame.Surface((close_button_size, close_button_size))
        self.close_button.fill((255, 0, 0))
        self.close_button_rect = self.close_button.get_rect(
            topright=(self.window_topbar_rect.right, self.window_topbar_rect.top)
        )
        self.close_button_text = self.font.render("X", True, (255, 255, 255))
        self.close_button_text_rect = self.close_button_text.get_rect(center=self.close_button_rect.center)

        # 마우스 상태
        self.mouse_pressed = False
        self.mouse_x = 0
        self.mouse_y = 0
        
        # 입력창 활성화 상태
        self.input_active = True
        
        # 정답 확인 상태
        self.answer_correct = False
        
    def event_handler(self, events):
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    # 닫기 버튼 클릭
                    if self.close_button_rect.collidepoint(event.pos):
                        global open_state
                        open_state["notepad"] = False
                        return
                    # 상단 바 클릭 (드래그를 위해)
                    if self.window_topbar_rect.collidepoint(event.pos):
                        self.mouse_pressed = True
                        if self.mouse_x == 0 and self.mouse_y == 0:
                            self.mouse_x, self.mouse_y = event.pos
                    # 입력창 클릭
                    if self.input_box.collidepoint(event.pos):
                        self.input_active = True
                    else:
                        self.input_active = False
                        
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    if self.window_topbar_rect.collidepoint(event.pos):
                        self.mouse_pressed = False
                        self.mouse_x, self.mouse_y = 0, 0
                        
            elif event.type == pygame.KEYDOWN:
                if self.input_active:
                    # 정답 확인
                    if event.key == pygame.K_BACKSPACE:
                        # 백스페이스로 글자 삭제
                        self.input_text = self.input_text[:-1]
                    else:
                        # 일반 글자 입력
                        if len(self.input_text) < self.max_length:
                            # 영어 알파벳만 입력받고 대문자로 변환
                            if event.unicode.isalpha():
                                self.input_text += event.unicode.upper()
                    self.check_answer()
                                
    def check_answer(self):
        """정답 확인 및 처리"""
        global clear_state
        global first_game_clear
        global clear_Game
        if self.input_text == self.correct_answer:
            clear_Game = True
            first_game_clear = True
            
    def update(self):
        # 윈도우 드래그 처리
        if self.mouse_pressed:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            dx = mouse_x - self.mouse_x
            dy = mouse_y - self.mouse_y
            
            self.rect.x += dx
            self.rect.y += dy
            
            self.window_topbar_rect.x += dx
            self.window_topbar_rect.y += dy
            
            self.title_rect.x += dx
            self.title_rect.y += dy
            
            self.close_button_rect.x += dx
            self.close_button_rect.y += dy
            
            self.input_box.x += dx
            self.input_box.y += dy
            
            self.mouse_x, self.mouse_y = mouse_x, mouse_y

    def draw(self, screen):
        # 메인 창 그리기
        pygame.draw.rect(self.surface, (0, 0, 0), self.surface.get_rect(), 2)
        screen.blit(self.surface, self.rect)
        
        # 상단 바 그리기
        screen.blit(self.window_topbar, (self.rect.x, self.rect.y))
        
        # 제목 텍스트 그리기
        screen.blit(self.title_text, self.title_rect)
        
        # 닫기 버튼 그리기
        screen.blit(self.close_button, self.close_button_rect)
        screen.blit(self.close_button_text, self.close_button_text.get_rect(center=self.close_button_rect.center))
        
        # 입력창 그리기
        input_color = (255, 255, 255) if self.input_active else (240, 240, 240)
        border_color = (0, 120, 215) if self.input_active else (128, 128, 128)
        pygame.draw.rect(screen, input_color, self.input_box)
        pygame.draw.rect(screen, border_color, self.input_box, 2)
        
        # 입력된 텍스트 그리기
        if self.input_text:
            text_surface = self.font.render(self.input_text, True, (0, 0, 0))
            text_rect = text_surface.get_rect(center=self.input_box.center)
            screen.blit(text_surface, text_rect)
            
        # 커서 그리기 (입력창이 활성화되었을 때)
        if self.input_active:
            cursor_x = self.input_box.centerx + (len(self.input_text) * 12) - (len(self.input_text) * 6)
            pygame.draw.line(screen, (0, 0, 0), 
                           (cursor_x, self.input_box.centery - 10), 
                           (cursor_x, self.input_box.centery + 10), 2)

class Folder:
    def __init__(self, screen, Name, contexts):
        self.screen = screen
        self.screen_size = screen.get_size()
        sw, sh = self.screen_size
        contexts = list(reversed(contexts))

        # 폴더 창 Surface (화면의 50%)
        self.surface = pygame.Surface((sw * 0.5, sh * 0.5))
        self.surface.fill((255, 255, 255))
        self.rect = self.surface.get_rect(center=(sw // 2, sh // 2))

        # 폰트 및 텍스트
        font_size = int(sh * 0.022)  # 예: 1080일 때 약 24
        self.font = pygame.font.Font(os.path.join(BASE_DIR, "assets", "PF스타더스트 3.0 ExtraBold.ttf"), font_size)
        self.text = self.font.render(Name, True, (0, 0, 0))
        text_margin_x = int(sw * 0.01)
        text_margin_y = int(sh * 0.01)
        self.text_rect = self.text.get_rect(topleft=(self.rect.x + text_margin_x, self.rect.y + text_margin_y))
        
        start_y = self.rect.y + self.surface.get_height() // 2 - self.text.get_height() // 2 + (self.text.get_height() * len(contexts))
        self.context_list = []
        
        for i, context in enumerate(contexts):
            context_rect = context.get_rect(center=(self.rect.x + self.surface.get_width() // 2, start_y - i * (self.text.get_height() + sh * 0.022)))
            self.context_list.append((context, context_rect))

        # 윈도우 상단 바 (높이 비율로 처리)
        self.topbar_height = int(sh * 0.045)  # 약 48px
        self.window_topbar = pygame.Surface((self.surface.get_width(), self.topbar_height))
        self.window_topbar.fill((200, 200, 200))
        self.window_topbar_rect = self.window_topbar.get_rect(topleft=self.rect.topleft)

        # 닫기 버튼
        close_button_size = self.topbar_height  # 정사각형
        self.close_button = pygame.Surface((close_button_size, close_button_size))
        self.close_button.fill((255, 0, 0))
        self.close_button_rect = self.close_button.get_rect(
            topright=(self.window_topbar_rect.right, self.window_topbar_rect.top)
        )
        self.close_button_text = self.font.render("X", True, (255, 255, 255))
        self.close_button_text_rect = self.close_button_text.get_rect(center=self.close_button_rect.center)

        # 마우스 상태
        self.mouse_pressed = False
        self.mouse_x = 0
        self.mouse_y = 0
        
        self.folder_name = Name
        
    def event_handler(self, events):
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if self.close_button_rect.collidepoint(event.pos):
                        global open_state
                        open_state[self.folder_name.replace(" ", "_")] = False
                        return
                    if self.window_topbar_rect.collidepoint(event.pos):
                        self.mouse_pressed = True
                        if self.mouse_x == 0 and self.mouse_y == 0:
                            self.mouse_x, self.mouse_y = event.pos
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    if self.window_topbar_rect.collidepoint(event.pos):
                        self.mouse_pressed = False
                        self.mouse_x, self.mouse_y = 0, 0
                        
    def update(self):
        # print(self.mouse_pressed, self.mouse_x, self.mouse_y)
        if self.mouse_pressed:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            dx = mouse_x - self.mouse_x
            dy = mouse_y - self.mouse_y
            
            self.rect.x += dx
            self.rect.y += dy
            
            self.window_topbar_rect.x += dx
            self.window_topbar_rect.y += dy
            
            self.text_rect.x += dx
            self.text_rect.y += dy
            
            self.close_button_rect.x += dx
            self.close_button_rect.y += dy
            
            for context in self.context_list:
                context[1].x += dx
                context[1].y += dy
            
            self.mouse_x, self.mouse_y = mouse_x, mouse_y
            
        # 폴더 창이 캐릭터와 완전히 겹칠 때만 clear_state를 True로 설정
        if self.rect.contains(chracter_rect):
            global clear_state
            clear_state = True

    def draw(self, screen):
        pygame.draw.rect(self.surface, (0, 0, 0), self.surface.get_rect(), 2)
        
        screen.blit(self.surface, self.rect)
        screen.blit(self.window_topbar, (self.rect.x, self.rect.y))
        
        screen.blit(self.text, self.text_rect)
        screen.blit(self.close_button, self.close_button_rect)
        screen.blit(self.close_button_text, self.close_button_text.get_rect(center=self.close_button_rect.center))
        
        for context in self.context_list:
            screen.blit(context[0], context[1])

class MainMap:
    def __init__(self, change_map_callback, GameManager=None):
        self.text_index = 0
        self.first_join = False
        self.screen = pygame.display.get_surface()
        self.fps_time = 0
        self.is_saying = True
        self.speech_index = 0
        self.is_redirected = False
        self.game_manager = GameManager
        
        self.change_map_callback = change_map_callback
        self.screen_size = pygame.display.get_surface().get_size()
        self.bg_color = (211, 211, 211)
        
        self.fadeout_surf = pygame.Surface((self.screen_size[0], self.screen_size[1])).convert_alpha()
        self.fadeout_surf.fill((0, 0, 0))
        self.fadeout_surf_alpha_ratio = 0
        
        self.task_rect_size = (0, self.screen_size[1] - self.screen_size[1] * 0.1, self.screen_size[0], self.screen_size[1] * 0.1)
        
        self.window_logo = pygame.image.load(os.path.join(BASE_DIR, 'assets', 'window_logo.png'))
        self.window_logo = pygame.transform.scale(self.window_logo, (self.screen_size[1] * 0.055, self.screen_size[1] * 0.055))
        self.window_logo_rect = self.window_logo.get_rect(center=(self.screen_size[0] * 0.04, self.screen_size[1] * 0.95))
        
        self.base_font_size = int(16 * self.screen_size[1] / 540)
        font_path = os.path.join(BASE_DIR, "assets", "PF스타더스트 3.0 ExtraBold.ttf")
        self.font = pygame.font.Font(font_path, self.base_font_size)
        
        self.folder1 = pygame.image.load(os.path.join(BASE_DIR, 'assets', 'folder.png'))
        self.folder1 = pygame.transform.scale(self.folder1, (self.screen_size[1] * 0.1, self.screen_size[1] * 0.1))
        self.folder1_rect = self.folder1.get_rect(center=(self.screen_size[0] * 0.07, self.screen_size[1] * 0.1))
        self.folder1_text = self.font.render("folder_A", True, (0, 0, 0))
        self.folder1_text_rect = self.folder1_text.get_rect(center=(self.folder1_rect.x + self.screen_size[1] * 0.1 // 2, self.folder1_rect.y + self.screen_size[1] * 0.1 + self.base_font_size // 2))
        
        self.folder2 = pygame.image.load(os.path.join(BASE_DIR, 'assets', 'folder.png'))
        self.folder2 = pygame.transform.scale(self.folder2, (self.screen_size[1] * 0.1, self.screen_size[1] * 0.1))
        self.folder2_rect = self.folder2.get_rect(center=(self.screen_size[0] * 0.07, self.screen_size[1] * 0.1 + self.screen_size[1] * 0.15))
        self.folder2_text = self.font.render("folder_B", True, (0, 0, 0))
        self.folder2_text_rect = self.folder2_text.get_rect(center=(self.folder2_rect.x + self.screen_size[1] * 0.1 // 2, self.folder2_rect.y + self.screen_size[1] * 0.1 + self.base_font_size // 2))
        
        self.folder3 = pygame.image.load(os.path.join(BASE_DIR, 'assets', 'folder.png'))
        self.folder3 = pygame.transform.scale(self.folder3, (self.screen_size[1] * 0.1, self.screen_size[1] * 0.1))
        self.folder3_rect = self.folder3.get_rect(center=(self.screen_size[0] * 0.07, self.screen_size[1] * 0.1 + self.screen_size[1] * 0.15 + self.screen_size[1] * 0.15))
        self.folder3_text = self.font.render("folder_C", True, (0, 0, 0))
        self.folder3_text_rect = self.folder3_text.get_rect(center=(self.folder3_rect.x + self.screen_size[1] * 0.1 // 2, self.folder3_rect.y + self.screen_size[1] * 0.1 + self.base_font_size // 2))
        
        self.program1 = pygame.image.load(os.path.join(BASE_DIR, 'assets', 'game.png'))
        self.program1 = pygame.transform.scale(self.program1, (self.screen_size[1] * 0.1, self.screen_size[1] * 0.1))
        self.program1_rect = self.program1.get_rect(center=(self.screen_size[0] * 0.07 + self.screen_size[1] * 0.2, self.screen_size[1] * 0.1))
        self.program1_text = self.font.render("Game", True, (0, 0, 0))
        self.program1_text_rect = self.program1_text.get_rect(center=(self.program1_rect.x + self.screen_size[1] * 0.1 // 2, self.program1_rect.y + self.screen_size[1] * 0.1 + self.base_font_size // 2))
        
        self.program2 = pygame.image.load(os.path.join(BASE_DIR, 'assets', 'notepad.png'))
        self.program2 = pygame.transform.scale(self.program2, (self.screen_size[1] * 0.1, self.screen_size[1] * 0.1))
        self.program2_rect = self.program2.get_rect(center=(self.screen_size[0] * 0.07 + self.screen_size[1] * 0.2, self.screen_size[1] * 0.1 + self.screen_size[1] * 0.15))
        self.program2_text = self.font.render("암호표.jpg", True, (0, 0, 0))
        self.program2_text_rect = self.program2_text.get_rect(center=(self.program2_rect.x + self.screen_size[1] * 0.1 // 2, self.program2_rect.y + self.screen_size[1] * 0.1 + self.base_font_size // 2))
        
        self.program3 = pygame.image.load(os.path.join(BASE_DIR, 'assets', 'notepad.png'))
        self.program3 = pygame.transform.scale(self.program3, (self.screen_size[1] * 0.1, self.screen_size[1] * 0.1))
        self.program3_rect = self.program3.get_rect(center=(self.screen_size[0] * 0.07 + self.screen_size[1] * 0.2, self.screen_size[1] * 0.1 + self.screen_size[1] * 0.15 + self.screen_size[1] * 0.15))
        self.program3_text = self.font.render("Notepad", True, (0, 0, 0))
        self.program3_text_rect = self.program3_text.get_rect(center=(self.program3_rect.x + self.screen_size[1] * 0.1 // 2, self.program3_rect.y + self.screen_size[1] * 0.1 + self.base_font_size // 2))
        
        self.run_R_image_list = [
            "./assets/character/animation/run/right/run_right_1.png",
            "./assets/character/animation/run/right/run_right_2.png",
            "./assets/character/animation/run/right/run_right_3.png",
            "./assets/character/animation/run/right/run_right_4.png",
            "./assets/character/animation/run/right/run_right_5.png",
        ]
        self.run_R_index = 0
        
        self.run_L_image_list = [
            "./assets/character/animation/run/left/run_left_1.png",
            "./assets/character/animation/run/left/run_left_2.png",
            "./assets/character/animation/run/left/run_left_3.png",
            "./assets/character/animation/run/left/run_left_4.png",
            "./assets/character/animation/run/left/run_left_5.png",
        ]
        self.run_L_index = 0
        
        self.standing_image = "./assets/character/front.png"
        self.character = pygame.image.load(self.standing_image)
        
        orig_width, orig_height = self.character.get_size()
        
        self.target_height = int(self.screen_size[1] * 0.1)
        scale_ratio = self.target_height / orig_height
        self.target_width = int(orig_width * scale_ratio)
        
        self.character = pygame.transform.scale(self.character, (self.target_width, self.target_height))
        
        self.character_rect = self.character.get_rect()
        bottom_margin = int(self.screen_size[1] * 0.1)
        self.character_rect.midbottom = (
            self.screen_size[0] // 2,
            self.screen_size[1] - bottom_margin
        )
        
        self.floor = self.screen_size[1] - bottom_margin
        
        self.jumping = False
        self.jump_height = 50
        self.velocity = 7
        self.mass = 1

        screen = pygame.display.get_surface()
        
        # folder A
        a_texts = [
            "주인공은 부끄러움이 많습니다.",
            "주인공을 아무 것도 안 보이게 숨겨주세요.",
            "(팁 : 폴더 창을 잡고 움직일 수 있습니다.)"
        ]
        a_contexts = []
        
        for text in a_texts:
            a_contexts.append(self.font.render(text, True, (0, 0, 0)))
        
        self.check_hide = True
        self.folderA = Folder(screen, "Folder A", a_contexts)
        
        b_texts = [
            "당신은 폴더 B로 위장한 바이러스를 열었습니다.",
            "바이러스에 감염된 'game' 프로그램에서 백신을 찾아주세요."
        ]
        b_contexts = [
            self.font.render(b_texts[0], True, (255, 0, 0)),
            self.font.render(b_texts[1], True, (0, 0, 0))
        ]
        
        self.on_virus = False
        self.folderB = Folder(screen, "Folder B", b_contexts)
        
        c_texts = [
            "마지막 단계입니다.",
            "아래 암호문을 해독하여 notepad 프로그램에 입력해주세요.",
            "(1,1)(1,3)(2,3)",
            "(팁 : 바탕화면의 '암호표.jpg'를 참고하세요.)"
        ]
        c_contexts = []
        
        for i, text in enumerate(c_texts):
            if i == 2:
                c_contexts.append(self.font.render(text, True, (255, 0, 255)))
            else:
                c_contexts.append(self.font.render(text, True, (0, 0, 0)))
        
        self.folderC = Folder(screen, "Folder C", c_contexts)
        
        self.character_speech_list = [
            "내 이름은 지윤이다.",
            "여긴 어디지?",
            "컴퓨터 속으로 와버린 것 같아.",
            "이곳에서 탈출할 방법을 찾아야 해.",
            "폴더 A를 열어서 단서를 찾아보자.",
            "나는 상 하 좌 우 화살표 키로 움직일 수 있어.",
        ]
        
        self.zoom_factor = 1.5
        self.unzoom_animate = False
        
        self.is_clear_fa = False
        
        self.show_states = {
            "Folder_A": True,
            "Folder_B": False,
            "Folder_C": False,
            "notepad": False,
            "game": False,
            "mypc": False,
        }
        
        self.image_folder = ImageWindow(screen, os.path.join(BASE_DIR, 'assets', '_table.png'), "암호표")
        self.notepad = Notepad(screen, correct_answer="CAKANDNS", change_map_callback=self.change_map_callback)
        
        self.game_manager = GameManager
        
    def handle_events(self, events):
        global open_state
        # print(self.open_state)
        if self.is_saying:
            return
        
        if open_state["Folder_A"]:
            self.folderA.event_handler(events)
        if open_state["Folder_B"]:
            self.folderB.event_handler(events)
        if open_state["Folder_C"]:
            self.folderC.event_handler(events)
        if open_state["amhopyo"]:
            self.image_folder.event_handler(events)
        if open_state["notepad"]:
            self.notepad.event_handler(events)
            
        keys = pygame.key.get_pressed()
        ti = False
        
        if keys[pygame.K_LEFT] and self.character_rect.x > 0:
            self.character_rect.x -= 7
            if (pygame.time.get_ticks() // 20) % 4 == 0:
                self.run_L_index = (self.run_L_index + 1) % len(self.run_L_image_list)
                self.character = pygame.image.load(self.run_L_image_list[self.run_L_index])
                self.character = pygame.transform.scale(self.character, (self.target_width, self.target_height))
            ti = True
        if keys[pygame.K_RIGHT] and self.character_rect.x < self.screen_size[0] - self.target_width:
            self.character_rect.x += 7
            if (pygame.time.get_ticks() // 20) % 4 == 0:
                self.run_R_index = (self.run_R_index + 1) % len(self.run_R_image_list)
                self.character = pygame.image.load(self.run_R_image_list[self.run_R_index])
                self.character = pygame.transform.scale(self.character, (self.target_width, self.target_height))
            ti = True
        if keys[pygame.K_UP] and self.jumping == False:
            self.jumping = True
            ti = True
        if not ti:
            self.character = pygame.image.load(self.standing_image)
            self.character = pygame.transform.scale(self.character, (self.target_width, self.target_height))
        
        for event in events:
            # if event.type == pygame.KEYDOWN:
            #     if event.key == pygame.K_a:
            #         if not self.is_saying:
            #             self.explanation_animate_init("Asfdasf", 10)
            if event.type == pygame.MOUSEBUTTONDOWN:
                self.game_manager.click_sound()
                if event.button == 1:
                    mouse = pygame.mouse.get_pos()
                    if self.folder1_rect.collidepoint(mouse):
                        open_state["Folder_A"] = True
                    if self.folder2_rect.collidepoint(mouse):
                        open_state["Folder_B"] = True
                        self.on_virus = True
                        self.bg_color = (150, 0, 0)  # Change background color to red
                        self.show_states['game'] = True
                        self.game_manager.change_background_music_sound(1)
                    if self.folder3_rect.collidepoint(mouse):
                        open_state["Folder_C"] = True
                    if self.program1_rect.collidepoint(mouse):
                        self.game_manager.change_background_music_sound(1)
                        self.change_map_callback("Game")
                    if self.program2_rect.collidepoint(mouse):
                        open_state["amhopyo"] = True
                    if self.program3_rect.collidepoint(mouse):
                        open_state["notepad"] = True

    def update(self, screen):
        global chracter_rect
        chracter_rect = self.character_rect
        
        if clear_state and not self.is_redirected:
            self.is_redirected = True
            self.change_map_callback("Clear")
            self.show_states['Folder_B'] = True
            self.game_manager.clear_sound()
        
        if self.unzoom_animate:
            if self.zoom_factor > 1:
                self.zoom_factor -= 0.05
            else:
                self.unzoom_animate = False
                self.zoom_factor = 1
        
        if self.fadeout_surf_alpha_ratio < 1:
            self.fadeout_surf_alpha_ratio += 0.01
            self.fadeout_surf.set_alpha(255 * self.fadeout_surf_alpha_ratio)
            return
        
        if self.is_saying:
            self.fps_time += 1
            if self.fps_time % 160 == 0:
                if self.speech_index < len(self.character_speech_list) - 1:
                    self.speech_index += 1
                else:
                    self.is_saying = False
                    self.unzoom_animate = True
                    self.first_join = True
            
        if open_state["Folder_A"]:
            self.folderA.update()
        if open_state["Folder_B"]:
            self.folderB.update()
        if open_state["Folder_C"]:
            self.folderC.update()
        if open_state["amhopyo"]:
            self.image_folder.update()
        if open_state["notepad"]:
            self.notepad.update()
        
        if self.game_manager.is_clear_game() and self.on_virus:
            self.on_virus = False
            self.show_states['Folder_C'] = True
            self.bg_color = (211, 211, 211)
            self.show_states['game'] = False
            self.show_states['Folder_B'] = False
            open_state["Folder_B"] = False
            open_state["Folder_A"] = False
            self.show_states['notepad'] = True
            self.show_states['mypc'] = True
                        
        if self.jumping:
            if self.velocity > 0:
                F = (0.2 * self.mass * self.velocity ** 2)
            else:
                F = -(0.2 * self.mass * (self.velocity * self.velocity))
                
            self.character_rect.y -= round(F)
            self.velocity -= 0.8
            
            if self.character_rect.bottom > self.floor:
                self.character_rect.bottom = self.floor
                self.jumping = False
                self.velocity = 8
                
    def draw(self, screen):
        global first_game_clear
        if clear_Game:
            # print("clear_Game", clear_Game)
            if first_game_clear:
                first_game_clear = False
                # 현재 화면을 캡처해서 저장 (페이드아웃할 원본 화면)
                self.game_screen_capture = screen.copy()
                self.fadeout_surf = pygame.Surface(screen.get_size())
                self.fadeout_surf.fill((0, 0, 0))  # 검은색으로 채움
                self.fadeout_surf_alpha_ratio = 0
            
            if self.fadeout_surf_alpha_ratio < 1:
                self.fadeout_surf_alpha_ratio += 0.02
                # print("fadeout_surf_alpha_ratio", self.fadeout_surf_alpha_ratio)
                
                # 원본 화면 위에 점점 불투명해지는 검은 화면을 덮기
                screen.blit(self.game_screen_capture, (0, 0))  # 원본 화면 먼저 그리기
                self.fadeout_surf.set_alpha(int(255 * self.fadeout_surf_alpha_ratio))
                screen.blit(self.fadeout_surf, (0, 0))  # 검은 화면을 점점 불투명하게 덮기
                
                # 페이드아웃 중에는 다른 렌더링을 하지 않도록 여기서 리턴
                return
            else:
                self.game_manager.change_background_music_sound(3)
                self.change_map_callback("GameEnding")
                return
        
        if self.fadeout_surf_alpha_ratio < 1:
            screen.blit(self.fadeout_surf, (0, 0))
            return
        
        if self.first_join == True:
            self.first_join = False
            self.game_manager.change_background_music_sound(0)

        char_center = self.character_rect.center

        base_surface = pygame.Surface(self.screen_size)
        base_surface.fill(self.bg_color)

        pygame.draw.rect(base_surface, (0, 0, 0), self.task_rect_size)
        
        base_surface.blit(self.window_logo, self.window_logo_rect)
        if self.show_states["Folder_A"]:
            base_surface.blit(self.folder1, self.folder1_rect)
            base_surface.blit(self.folder1_text, self.folder1_text_rect)
        if self.show_states["Folder_B"]:
            base_surface.blit(self.folder2, self.folder2_rect)
            base_surface.blit(self.folder2_text, self.folder2_text_rect)
        if self.show_states["Folder_C"]:
            base_surface.blit(self.folder3, self.folder3_rect)
            base_surface.blit(self.folder3_text, self.folder3_text_rect)
        if self.show_states["game"]:
            base_surface.blit(self.program1, self.program1_rect)
            base_surface.blit(self.program1_text, self.program1_text_rect)
        if self.show_states["mypc"]:
            base_surface.blit(self.program2, self.program2_rect)
            base_surface.blit(self.program2_text, self.program2_text_rect)
        if self.show_states["notepad"]:
            base_surface.blit(self.program3, self.program3_rect)
            base_surface.blit(self.program3_text, self.program3_text_rect)
        base_surface.blit(self.character, self.character_rect)
        
        if self.is_saying:
            draw_pixel_bubble(base_surface, self.character_speech_list[self.speech_index], (self.character_rect.x, self.character_rect.y - 50), self.font)

        if open_state["Folder_A"]:
            self.folderA.draw(base_surface)
        if open_state["Folder_B"]:
            self.folderB.draw(base_surface)
        if open_state["Folder_C"]:
            self.folderC.draw(base_surface)
        if open_state["amhopyo"]:
            self.image_folder.draw(base_surface)
        if open_state["notepad"]:
            self.notepad.draw(base_surface)

        sw, sh = self.screen_size
        zoom_w, zoom_h = int(sw / self.zoom_factor), int(sh / self.zoom_factor)
        cx, cy = char_center

        left = max(0, min(cx - zoom_w // 2, sw - zoom_w))
        top = max(0, min(cy - zoom_h // 2, sh - zoom_h))

        zoom_rect = pygame.Rect(left, top, zoom_w, zoom_h)
        zoomed_surface = pygame.transform.smoothscale(base_surface.subsurface(zoom_rect), self.screen_size)
        screen.blit(zoomed_surface, (0, 0))
        