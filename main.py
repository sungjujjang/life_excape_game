import pygame, sys, ctypes, threading, time
from maps.start_map.map import StartMap
from maps.loading_map.map import LoadingMap
from maps.main_map.map import MainMap
from maps.clear_map.map import ClearMap
from maps.game_map.map import GameMap
from maps.clear_game_map.map import GameEndingMap

pygame.init()

user32 = ctypes.windll.user32
screen_width, screen_height = user32.GetSystemMetrics(0), user32.GetSystemMetrics(1)

# 창 크기를 시스템 해상도로 설정 + 무테두리
screen = pygame.display.set_mode((screen_width, screen_height), pygame.NOFRAME)
pygame.display.set_caption("LIFE ESCAPE")
clock = pygame.time.Clock()

class GameManager:
    def __init__(self):
        self.clear_game = False
        self.walk_sound_effect = pygame.mixer.Sound("./assets/sounds/walkongrass.wav")
        self.walk_sound_effect.set_volume(0.5)
        self.background_music = pygame.mixer.Sound("./assets/sounds/bg1.wav")
    
    def set_clear_game(self, value):
        self.clear_game = value
        
    def is_clear_game(self):
        return self.clear_game
    
    def click_sound(self):
        sound_path = "./assets/sounds/oneclick.mp3"
        click_sound = pygame.mixer.Sound(sound_path)
        click_sound.set_volume(1)
        click_sound.play()
    
    def clear_sound(self):
        sound_path = "./assets/sounds/clear.mp3"
        clear_sound = pygame.mixer.Sound(sound_path)
        clear_sound.set_volume(1)
        clear_sound.play()
        
    def change_background_music_sound(self, index):
        musics = [
            "./assets/sounds/bg1.wav",
            "./assets/sounds/bg2.mp3",
            "./assets/sounds/bg3.mp3",
            "./assets/sounds/endingbg.mp3",
        ]
        
        if index < 0 or index >= len(musics):
            return
        
        new_music_path = musics[index]
        
        if not self.background_music.get_num_channels():
            # 현재 재생 중인 음악이 없으면
            self.background_music = pygame.mixer.Sound(new_music_path)
            self.background_music.set_volume(0)
            self.background_music.play(loops=-1)
            self.fade_in()
        else:
            # 현재 재생 중인 음악이 있으면
            self.fade_out_and_change(new_music_path)

    def fade_out_and_change(self, new_music_path):
        """페이드아웃 후 새 음악으로 변경"""
        def fade_transition():
            # 페이드아웃
            original_volume = self.background_music.get_volume()
            for i in range(20):
                volume = original_volume * (1 - (i + 1) / 20)
                self.background_music.set_volume(volume)
                time.sleep(0.05)  # 1초 동안 페이드아웃
            
            # 음악 정지 및 새 음악 로드
            self.background_music.stop()
            self.background_music = pygame.mixer.Sound(new_music_path)
            self.background_music.set_volume(0)
            self.background_music.play(loops=-1)
            
            # 페이드인
            for i in range(20):
                volume = 0.7 * (i + 1) / 20  # 0.7까지 페이드인
                self.background_music.set_volume(volume)
                time.sleep(0.05)  # 1초 동안 페이드인
        
        # 별도 스레드에서 실행 (게임이 멈추지 않게)
        threading.Thread(target=fade_transition, daemon=True).start()

    def fade_in(self):
        """현재 음악을 페이드인"""
        def fade_in_thread():
            for i in range(20):
                volume = 0.7 * (i + 1) / 20
                self.background_music.set_volume(volume)
                time.sleep(0.05)
        
        threading.Thread(target=fade_in_thread, daemon=True).start()

    
    def jump_sound(self):
        sound_path = "./assets/sounds/jump.wav"
        if not hasattr(self, "_jump_sound"):
            self._jump_sound = pygame.mixer.Sound(sound_path)
            self._jump_sound.set_volume(0.5)
        if not self._jump_sound.get_num_channels():
            self._jump_sound.play()
        else:
            self._jump_sound.stop()
            self._jump_sound.play()
    
    def play_start_window_sound(self):
        sound_path = "./assets/sounds/sw.wav"
        start_window_sound = pygame.mixer.Sound(sound_path)
        start_window_sound.set_volume(1)
        start_window_sound.play()
        

game_manager = GameManager()

def change_map(new_map):
    global current_map
    current_map = maps[new_map]
    
class runis:
    def __init__(self):
        self.running = True

runis = runis()

maps = {
    "Loading": LoadingMap(change_map),
    "Start": StartMap(change_map, game_manager),
    "Main": MainMap(change_map, game_manager),
    "Clear": ClearMap(change_map, game_manager),
    "Game": GameMap(change_map, game_manager),
    "GameEnding": GameEndingMap(change_map, game_manager, runis)
}

current_map = maps["Loading"]

FPS = 60

def main():
    global current_map
    global runis
    
    while runis.running:
        clock.tick(FPS)
        
        events = pygame.event.get()
        
        # for event in events:
        #     pass
                
        current_map.handle_events(events)
        current_map.update(screen)
        current_map.draw(screen)

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()