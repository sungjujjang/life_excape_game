import pygame
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class GameEndingMap:
    def __init__(self, change_map_callback, GameManager=None, runis=None):
        self.game_manager = GameManager
        self.change_map_callback = change_map_callback
        self.screen_size = pygame.display.get_surface().get_size()
        self.runis = runis
        
        # 검은색 배경
        self.bg_color = (0, 0, 0)
        
        # 폰트 설정
        font_path = os.path.join(BASE_DIR, "assets", "PF스타더스트 3.0 ExtraBold.ttf")
        self.title_font_size = int(64 * self.screen_size[1] / 540)
        self.credit_font_size = int(24 * self.screen_size[1] / 540)
        self.end_font_size = int(72 * self.screen_size[1] / 540)
        
        self.title_font = pygame.font.Font(font_path, self.title_font_size)
        self.credit_font = pygame.font.Font(font_path, self.credit_font_size)
        self.end_font = pygame.font.Font(font_path, self.end_font_size)
        
        # 이미지 슬라이드 설정 (왼쪽, 화면 절반보다 작게)
        slide_width = int(self.screen_size[0] * 0.4)
        slide_height = self.screen_size[1] - 100
        self.slide_area = pygame.Rect(50, 50, slide_width, slide_height)
        self.slide_images = self.load_slide_images()
        self.current_slide = 0
        self.slide_timer = 0
        self.slide_duration_seconds = 4
        self.slide_duration = self.slide_duration_seconds * 1000
        
        # 크레딧 설정 (오른쪽)
        self.credit_area = pygame.Rect(self.screen_size[0] // 2 + 50, 100, 
                                     self.screen_size[0] // 2 - 100, self.screen_size[1] - 200)
        self.credits = [
            "게임 제작",
            "",
            "",
            "기획: 장성주",
            "프로그래밍: 장성주", 
            "아트: 장성주",
            "사운드: 장성주",
            "",
            "출처",
            "",
            "",
            "Font.txt",
            "",
            "라이브러리",
            "",
            "",
            "pygame",
            "python",
            "pytmx",
            "",
            "게임을 플레이해주셔서",
            "감사합니다!",
            "",
            "Made with 장성주"
        ]
        
        # 크레딧 스크롤 설정
        self.credit_y_offset = self.credit_area.height
        self.credit_scroll_speed = 2
        
        # 페이드 효과 설정
        self.fade_surface = pygame.Surface(self.screen_size)
        self.fade_surface.fill((0, 0, 0))
        self.fade_alpha = 255
        self.fade_state = "fade_in"
        self.fade_speed = 3
        
        # 타이머
        self.total_time = 0
        self.ending_duration = 20000  # 20초 후 페이드 아웃 시작
        
        # "끝" 텍스트 표시 여부
        self.show_end_text = False

    # -------------------- 이미지 로드 --------------------
    def load_slide_images(self):
        slide_images = []
        slide_files = ["img1.png"]  # 실제 이미지 파일명 추가 가능

        for filename in slide_files:
            img_path = os.path.join(BASE_DIR, "assets", filename)
            if os.path.exists(img_path):
                img = pygame.image.load(img_path).convert_alpha()
                img = self.scale_to_fit(img, self.slide_area.width, self.slide_area.height)
                slide_images.append(img)
            else:
                slide_images.append(self.create_dummy_slide(len(slide_images) + 1))
        return slide_images if slide_images else [self.create_dummy_slide(1)]

    def scale_to_fit(self, image, max_width, max_height):
        """이미지 비율 유지하며 지정 영역 안에 맞게 조정"""
        img_w, img_h = image.get_size()
        ratio = min(max_width / img_w, max_height / img_h)
        new_size = (int(img_w * ratio), int(img_h * ratio))
        return pygame.transform.smoothscale(image, new_size)

    def create_dummy_slide(self, slide_num):
        surface = pygame.Surface((self.slide_area.width, self.slide_area.height))
        colors = [(100, 50, 150), (150, 100, 50), (50, 150, 100), (150, 50, 100)]
        color = colors[slide_num % len(colors)]
        surface.fill(color)
        pygame.draw.rect(surface, (255, 255, 255), surface.get_rect(), 3)
        text = self.title_font.render(f"이미지 {slide_num}", True, (255, 255, 255))
        text_rect = text.get_rect(center=(surface.get_width() // 2, surface.get_height() // 2))
        surface.blit(text, text_rect)
        return surface

    # -------------------- 이벤트 --------------------
    def handle_events(self, events):
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN or (event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE):
                if self.show_end_text:
                    self.runis.running = False  # 게임 종료

    # -------------------- 업데이트 --------------------
    def update(self, screen):
        dt = pygame.time.get_ticks()
        self.total_time += pygame.time.Clock().get_time()

        # 페이드 효과 처리
        if self.fade_state == "fade_in":
            self.fade_alpha -= self.fade_speed
            if self.fade_alpha <= 0:
                self.fade_alpha = 0
                self.fade_state = "normal"
        elif self.fade_state == "fade_out":
            self.fade_alpha += self.fade_speed
            if self.fade_alpha >= 255:
                self.fade_alpha = 255
                self.fade_state = "ended"

        # 자동 페이드 아웃
        if self.fade_state == "normal" and self.total_time >= self.ending_duration:
            self.fade_state = "fade_out"

        # 페이드 종료 시 맵 변경
        if self.fade_state == "ended":
            self.change_map_callback("Main")

        # 슬라이드 이미지 갱신
        self.slide_timer += pygame.time.Clock().get_time()
        if self.slide_timer >= self.slide_duration:
            self.slide_timer = 0
            self.current_slide = (self.current_slide + 1) % len(self.slide_images)

        # 크레딧 스크롤
        if self.fade_state == "normal":
            self.credit_y_offset -= self.credit_scroll_speed

        # "끝" 텍스트 표시 타이밍
        total_credit_height = len(self.credits) * (self.credit_font_size + 20)
        if self.credit_y_offset < -total_credit_height:
            self.show_end_text = True

    # -------------------- 그리기 --------------------
    def draw(self, screen):
        screen.fill(self.bg_color)

        if self.fade_state != "ended":
            # 왼쪽 이미지 슬라이드
            if self.slide_images:
                current_image = self.slide_images[self.current_slide]
                img_rect = current_image.get_rect(center=self.slide_area.center)
                screen.blit(current_image, img_rect)
                # pygame.draw.rect(screen, (255, 255, 255), self.slide_area, 2)

            # 오른쪽 크레딧
            credit_surface = pygame.Surface((self.credit_area.width, self.credit_area.height), pygame.SRCALPHA)
            current_y = self.credit_y_offset
            for i, credit_line in enumerate(self.credits):
                if credit_line.strip():
                    if credit_line in ["게임 제작", "출처", "라이브러리"]:
                        text = self.title_font.render(credit_line, True, (255, 255, 100))
                    else:
                        text = self.credit_font.render(credit_line, True, (255, 255, 255))
                    text_rect = text.get_rect(centerx=self.credit_area.width // 2, y=current_y)
                    if text_rect.bottom > 0 and text_rect.top < self.credit_area.height:
                        credit_surface.blit(text, text_rect)
                current_y += self.credit_font_size + 20

            # 위아래 페이드 마스크
            mask_height = 50
            for y in range(mask_height):
                alpha = int(255 * (y / mask_height))
                mask_line = pygame.Surface((self.credit_area.width, 1), pygame.SRCALPHA)
                mask_line.fill((0, 0, 0, 255 - alpha))
                credit_surface.blit(mask_line, (0, y))
                credit_surface.blit(mask_line, (0, self.credit_area.height - y - 1))

            screen.blit(credit_surface, self.credit_area)
            pygame.draw.rect(screen, (100, 100, 100), self.credit_area, 1)

            # "끝" 텍스트 - 오른쪽 크레딧 중앙
            if self.show_end_text:
                end_text = self.end_font.render("끝", True, (255, 255, 255))
                end_rect = end_text.get_rect(center=self.credit_area.center)

                bg_rect = end_rect.copy()
                bg_rect.inflate_ip(40, 20)
                bg_surface = pygame.Surface((bg_rect.width, bg_rect.height), pygame.SRCALPHA)
                bg_surface.fill((0, 0, 0, 150))
                screen.blit(bg_surface, bg_rect)
                screen.blit(end_text, end_rect)

                skip_text = self.credit_font.render("스페이스바를 눌러 게임 종료하기", True, (200, 200, 200))
                skip_rect = skip_text.get_rect(centerx=self.credit_area.centerx, y=end_rect.bottom + 30)
                screen.blit(skip_text, skip_rect)

        # 페이드 효과
        if self.fade_alpha > 0:
            self.fade_surface.set_alpha(self.fade_alpha)
            screen.blit(self.fade_surface, (0, 0))
