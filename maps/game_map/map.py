import pygame
import os
import pytmx
from scripts.make_dot import draw_dot_rect

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class GameMap:
    def __init__(self, change_map_callback, GameManager=None):
        self.change_map_callback = change_map_callback
        self.screen_size = pygame.display.get_surface().get_size()
        
        # 맵 줌
        self.zoom = 2
        
        # TMX 맵 로드
        map_path = os.path.join(BASE_DIR, "assets", "maps", "map.tmx")
        self.tmx_data = pytmx.load_pygame(map_path)
        
        # 맵 크기
        self.tile_size = int(self.tmx_data.tilewidth * self.zoom)
        self.map_width = self.tmx_data.width * self.tile_size
        self.map_height = self.tmx_data.height * self.tile_size
        
        # 배경 이미지 설정
        self.load_background_image()
        
        # 카메라
        self.camera_x = 0
        self.camera_y = 0
        
        # 캐릭터 설정
        self.character_scale = 0.3
        self.character_base_width = 160
        self.character_base_height = 220
        self.character_width = int(self.character_base_width * self.character_scale)
        self.character_height = int(self.character_base_height * self.character_scale)
        self.start_x = 1300
        self.start_y = 1300
        self.character_rect = pygame.Rect(self.start_x, self.start_y, self.character_width, self.character_height)
        
        # 캐릭터 이미지
        self.STANDING_IMAGE = "./assets/character/front.png"
        self.RUN_L_IMAGES = [
            "./assets/character/animation/run/left/run_left_1.png",
            "./assets/character/animation/run/left/run_left_2.png",
            "./assets/character/animation/run/left/run_left_3.png",
            "./assets/character/animation/run/left/run_left_4.png",
            "./assets/character/animation/run/left/run_left_5.png"
        ]
        self.RUN_R_IMAGES = [
            "./assets/character/animation/run/right/run_right_1.png",
            "./assets/character/animation/run/right/run_right_2.png",
            "./assets/character/animation/run/right/run_right_3.png",
            "./assets/character/animation/run/right/run_right_4.png",
            "./assets/character/animation/run/right/run_right_5.png"
        ]
        self.character_image = self.load_character_image(self.STANDING_IMAGE)
        self.run_L_index = 0
        self.run_R_index = 0
        self.animation_timer = 0
        self.animation_speed = 150
        
        # 물리
        self.velocity_y = 0
        self.gravity = 0.6
        self.jump_power = -13
        self.speed = 4
        self.jumping = False
        self.on_ground = False
        
        # 충돌 타일
        self.collision_tiles = []
        self.backine_tiles = []
        self.load_collision_tiles()
        
        # 맵 렌더링
        self.map_surface = pygame.Surface((self.map_width, self.map_height), pygame.SRCALPHA)
        self.render_map()
        
        # 페이드 설정
        self.fade_alpha = 255
        self.fade_speed = 2
        self.is_fading_in = True
        self.is_fading_out = False
        self.death_y_coordinate = self.map_height + 100
        self.respawn_x = self.start_x
        self.respawn_y = self.start_y
        self.on_side = False
        self.left_sit_image = "./assets/character/sit/left.png"
        self.right_sit_image = "./assets/character/sit/right.png"
        
        # 폰트
        font_path = os.path.join(BASE_DIR, "assets", "PF스타더스트 3.0 ExtraBold.ttf")
        self.base_font_size = int(24 * self.screen_size[1] / 540)
        self.font = pygame.font.Font(font_path, self.base_font_size)
        
        # backine 충돌 상태
        self.touching_backine = False
        
        # 클리어 오버레이 설정
        self.init_clear_overlay()
        
        self.draw_dot_rect = draw_dot_rect
        self.game_manager = GameManager
    
    def load_background_image(self):
        """배경 이미지를 로드하고 화면 크기에 맞게 스케일링"""
        # 여기에 원하는 배경 이미지 경로를 설정하세요
        background_path = os.path.join(BASE_DIR, "assets", "background.png")  # 예시 경로
        
        try:
            self.background_image = pygame.image.load(background_path).convert()
            # 화면 크기에 맞게 스케일링
            self.background_image = pygame.transform.scale(self.background_image, self.screen_size)
        except pygame.error:
            # 이미지가 없을 경우 기본 하늘색 배경 생성
            print(f"배경 이미지를 찾을 수 없습니다: {background_path}")
            print("기본 하늘색 배경을 사용합니다.")
            self.background_image = pygame.Surface(self.screen_size)
            self.background_image.fill((135, 206, 235))  # 하늘색
    
    def init_clear_overlay(self):
        """클리어 오버레이 초기화"""
        # 배경 이미지 로드 및 어둡게 처리 (ClearMap과 동일)
        bg_image_path = os.path.join(BASE_DIR, "assets", "back.jpg")
        try:
            self.clear_bg_image = pygame.image.load(bg_image_path).convert()
            self.clear_bg_image = pygame.transform.scale(self.clear_bg_image, self.screen_size)
        except:
            # 이미지가 없을 경우 단색 배경 사용
            self.clear_bg_image = pygame.Surface(self.screen_size)
            self.clear_bg_image.fill((50, 50, 100))
        
        # 반투명 어두운 오버레이
        self.clear_dark_overlay = pygame.Surface(self.screen_size, pygame.SRCALPHA)
        self.clear_dark_overlay.fill((0, 0, 0, 200))  # 더 어둡게
        
        # 클리어 텍스트 폰트 (더 큰 크기)
        clear_font_size = int(48 * self.screen_size[1] / 540)
        self.clear_font = pygame.font.Font(os.path.join(BASE_DIR, "assets", "PF스타더스트 3.0 ExtraBold.ttf"), clear_font_size)
        
        # "클리어!" 텍스트
        self.clear_title_text = self.clear_font.render("클리어!", True, (255, 255, 255))
        self.clear_title_rect = self.clear_title_text.get_rect(center=(self.screen_size[0] // 2, self.screen_size[1] * 0.3))
        
        # 버튼 설정
        btn_text = "계속하기"
        btn_width = len(btn_text) * clear_font_size * 1.2
        btn_height = clear_font_size * 1.5
        btn_x = (self.screen_size[0] - btn_width) // 2
        btn_y = int(self.screen_size[1] * 0.5)
        self.clear_button_rect = pygame.Rect(btn_x, btn_y, btn_width, btn_height)
        self.clear_btn_text_render = self.clear_font.render(btn_text, True, (0, 0, 0))
        self.clear_btn_text_rect = self.clear_btn_text_render.get_rect(center=self.clear_button_rect.center)
        
        # 추가 텍스트
        self.clear_info_text = self.clear_font.render("폴더 C를 열어서 계속해주세요", True, (200, 200, 200))
        self.clear_info_text_rect = self.clear_info_text.get_rect(center=(self.screen_size[0] // 2, self.screen_size[1] * 0.75))
        
        self.GRAY = (50, 50, 50)
        
        self.is_played_clear_sound = False
        self.pressed = False
    
    # TMX 처리
    def load_collision_tiles(self):
        for layer in self.tmx_data.layers:
            if layer.name == "ground":
                for x, y, gid in layer:
                    if gid:
                        rect = pygame.Rect(
                            x * self.tile_size,
                            y * self.tile_size,
                            self.tile_size,
                            self.tile_size
                        )
                        self.collision_tiles.append(rect)
            elif layer.name == "backine":
                for x, y, gid in layer:
                    if gid:
                        rect = pygame.Rect(
                            x * self.tile_size,
                            y * self.tile_size,
                            self.tile_size,
                            self.tile_size
                        )
                        self.backine_tiles.append(rect)
    
    def render_map(self):
        for layer in self.tmx_data.visible_layers:
            if isinstance(layer, pytmx.TiledTileLayer):
                for x, y, gid in layer:
                    if gid:
                        tile = self.tmx_data.get_tile_image_by_gid(gid)
                        if tile:
                            scaled_tile = pygame.transform.scale(tile, (self.tile_size, self.tile_size))
                            self.map_surface.blit(scaled_tile, (x * self.tile_size, y * self.tile_size))
    
    # 캐릭터 이미지
    def load_character_image(self, path):
        try:
            img = pygame.image.load(path).convert_alpha()
            return pygame.transform.scale(img, (self.character_width, self.character_height))
        except:
            surf = pygame.Surface((self.character_width, self.character_height))
            surf.fill((255, 0, 0))
            return surf
    
    # 충돌
    def check_collision(self, rect):
        for tile in self.collision_tiles:
            if rect.colliderect(tile):
                return tile
        return None
    
    def check_ground_collision(self, rect):
        check_rect = pygame.Rect(rect.x, rect.bottom, rect.width, 5)
        return self.check_collision(check_rect)
    
    def check_backine_collision(self, rect):
        for tile in self.backine_tiles:
            if rect.colliderect(tile):
                return True
        return self.touching_backine
    
    # 카메라
    def update_camera(self):
        self.camera_x = self.character_rect.centerx - self.screen_size[0] // 2
        self.camera_y = self.character_rect.centery - self.screen_size[1] // 2
        self.camera_x = max(0, min(self.camera_x, self.map_width - self.screen_size[0]))
        self.camera_y = max(0, self.camera_y)
    
    # 입력
    def handle_events(self, events):
        # 클리어 오버레이가 활성화된 경우 버튼 클릭 처리
        if self.touching_backine:
            for event in events:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.clear_button_rect.collidepoint(event.pos):
                        self.game_manager.change_background_music_sound(2)
                        self.game_manager.set_clear_game(True)
                        self.change_map_callback("Main")
        
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                    if not self.pressed:
                        self.game_manager.walk_sound_effect.play(loops=-1)
                        self.pressed = True
                        
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                    if self.pressed:
                        self.game_manager.walk_sound_effect.stop()
                        self.pressed = False
        
        if self.on_ground == False:
            self.game_manager.walk_sound_effect.stop()
    
    # 업데이트
    def update(self, screen):
        # 클리어 오버레이가 활성화된 경우 게임 로직 중단
        if self.touching_backine:
            return
            
        # 페이드 인/아웃
        if self.is_fading_in or self.is_fading_out:
            if self.is_fading_in:
                self.fade_alpha -= self.fade_speed
                if self.fade_alpha <= 0:
                    self.fade_alpha = 0
                    self.is_fading_in = False
            elif self.is_fading_out:
                self.fade_alpha += self.fade_speed
                if self.fade_alpha >= 255:
                    self.fade_alpha = 255
                    self.is_fading_out = False
                    self.is_fading_in = True
                    self.character_rect.x = self.respawn_x
                    self.character_rect.y = self.respawn_y
                    self.velocity_y = 0
                    self.on_ground = False
        
        keys = pygame.key.get_pressed()
        moving = False
        current_time = pygame.time.get_ticks()
        
        if keys[pygame.K_LEFT]:
            self.character_rect.x -= self.speed
            collision = self.check_collision(self.character_rect)
            if collision:
                self.on_side = True
                self.character_image = self.load_character_image(self.left_sit_image)
                self.character_rect.left = collision.right
            else:
                self.on_side = False
                if current_time - self.animation_timer > self.animation_speed:
                    self.run_L_index = (self.run_L_index + 1) % len(self.RUN_L_IMAGES)
                    self.animation_timer = current_time
                self.character_image = self.load_character_image(self.RUN_L_IMAGES[self.run_L_index])
            moving = True
        
        elif keys[pygame.K_RIGHT]:
            self.character_rect.x += self.speed
            collision = self.check_collision(self.character_rect)
            if collision:
                self.on_side = True
                self.character_image = self.load_character_image(self.right_sit_image)
                self.character_rect.right = collision.left
            else:
                self.on_side = False
                if current_time - self.animation_timer > self.animation_speed:
                    self.run_R_index = (self.run_R_index + 1) % len(self.RUN_R_IMAGES)
                    self.animation_timer = current_time
                self.character_image = self.load_character_image(self.RUN_R_IMAGES[self.run_R_index])
            moving = True
        
        self.on_ground = self.check_ground_collision(self.character_rect) is not None
        
        if keys[pygame.K_UP] and (self.on_ground or self.on_side):
            self.velocity_y = self.jump_power
            self.jumping = True
            self.on_ground = False
            moving = True
            self.game_manager.jump_sound()
        
        self.velocity_y += self.gravity
        self.character_rect.y += int(self.velocity_y)
        
        collision = self.check_ground_collision(self.character_rect)
        if collision and self.velocity_y > 0:
            self.character_rect.bottom = collision.top
            self.velocity_y = 0
            self.jumping = False
            self.on_ground = True
        elif not collision:
            self.on_ground = False
        
        self.character_rect.x = max(0, min(self.character_rect.x, self.map_width - self.character_width))
        self.character_rect.y = max(0, self.character_rect.y)
        
        if self.character_rect.y > self.death_y_coordinate and not self.is_fading_out:
            self.is_fading_out = True
        
        if not moving and self.on_ground:
            self.character_image = self.load_character_image(self.STANDING_IMAGE)
        
        self.update_camera()
        
        # backine 충돌 체크
        self.touching_backine = self.check_backine_collision(self.character_rect)
    
    # 그리기
    def draw(self, screen):
        # 배경 이미지를 화면에 고정 (카메라가 움직여도 배경은 따라옴)
        screen.blit(self.background_image, (0, 0))
        
        # 맵 타일들 그리기
        screen.blit(self.map_surface, (-self.camera_x, -self.camera_y))
        
        # 캐릭터
        screen_x = self.character_rect.x - self.camera_x
        screen_y = self.character_rect.y - self.camera_y
        screen.blit(self.character_image, (screen_x, screen_y))
        
        # ====== 직접 텍스트 추가 ======
        # 맵 좌표
        map_x1, map_y1 = 742.5 * self.zoom, 738.5 * self.zoom
        map_x2, map_y2 = 741.5 * self.zoom, 771 * self.zoom
        
        # 화면 좌표 변환
        screen_x1 = map_x1 - self.camera_x
        screen_y1 = map_y1 - self.camera_y
        screen_x2 = map_x2 - self.camera_x
        screen_y2 = map_y2 - self.camera_y
        
        # 출력
        text1 = self.font.render("벽에 붙은 상태로 점프하면", True, (255, 255, 255))
        text2 = self.font.render("벽타기가 가능합니다.", True, (255, 255, 255))
        screen.blit(text1, (screen_x1, screen_y1))
        screen.blit(text2, (screen_x2, screen_y2))
        # ============================
        
        # 디버그 텍스트
        # debug_text = f"Pos: ({self.character_rect.x}, {self.character_rect.y}) Velocity: {self.velocity_y:.1f} Ground: {self.on_ground}"
        # font = pygame.font.Font(None, 24)
        # text_surface = font.render(debug_text, True, (255, 255, 255))
        # screen.blit(text_surface, (10, 10))
        
        # 페이드 효과
        if self.is_fading_in or self.is_fading_out:
            fade_surface = pygame.Surface(self.screen_size, pygame.SRCALPHA)
            fade_surface.fill((0, 0, 0, self.fade_alpha))
            screen.blit(fade_surface, (0, 0))
        
        # 클리어 오버레이 (touching_backine이 true일 때)
        if self.touching_backine:
            if not self.is_played_clear_sound:
                self.game_manager.clear_sound()
                self.is_played_clear_sound = True
            # 반투명 배경
            overlay_surface = pygame.Surface(self.screen_size, pygame.SRCALPHA)
            overlay_surface.fill((0, 0, 0, 130))
            screen.blit(overlay_surface, (0, 0))
            
            # 배경 이미지 (약간 투명하게)
            bg_surface = self.clear_bg_image.copy()
            bg_surface.set_alpha(60)
            screen.blit(bg_surface, (0, 0))
            
            # 어두운 오버레이
            screen.blit(self.clear_dark_overlay, (0, 0))
            
            # 버튼
            mouse_pos = pygame.mouse.get_pos()
            if self.clear_button_rect.collidepoint(mouse_pos):
                self.draw_dot_rect(screen, self.clear_button_rect, self.GRAY, (80, 180, 255), gap=0, dot_size=10)
            else:
                self.draw_dot_rect(screen, self.clear_button_rect, self.GRAY, (255, 255, 255), gap=0, dot_size=10)
            
            # 텍스트 출력
            screen.blit(self.clear_title_text, self.clear_title_rect)
            screen.blit(self.clear_btn_text_render, self.clear_btn_text_rect)
            screen.blit(self.clear_info_text, self.clear_info_text_rect)