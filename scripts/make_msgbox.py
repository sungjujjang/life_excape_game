import pygame

# 말풍선 그리기 함수 (입력: 텍스트, 위치)
def draw_pixel_bubble(surface, text, pos, font, DOT=5):
    text_surf = font.render(text, True, (0, 0, 0))
    text_width, text_height = text_surf.get_size()

    # 텍스트 기준으로 말풍선 크기 설정
    padding_x = DOT * 2
    padding_y = DOT * 2
    bubble_width = text_width + padding_x * 2
    bubble_height = text_height + padding_y * 2

    # 말풍선 위치 설정
    # 말풍선의 중심이 pos에 오도록 위치 계산
    bubble_rect = pygame.Rect(0, 0, bubble_width, bubble_height)
    bubble_rect.center = pos
    x, y = bubble_rect.topleft
    body_rect = bubble_rect

    # 테두리 상단
    pygame.draw.rect(surface, (0, 0, 0), (x - DOT, y - DOT, bubble_width + DOT * 2, DOT))  # top
    pygame.draw.rect(surface, (0, 0, 0), (x - DOT, y, DOT, bubble_height))  # left
    pygame.draw.rect(surface, (0, 0, 0), (x + bubble_width, y, DOT, bubble_height))  # right
    pygame.draw.rect(surface, (0, 0, 0), (x - DOT, y + bubble_height, bubble_width + DOT * 2, DOT))  # bottom

    # 꼬리 (하단 중앙)
    tail_x = x + bubble_width // 2 + DOT * DOT * 1.5
    tail_y = y + bubble_height + DOT
    pygame.draw.rect(surface, (0, 0, 0), (tail_x - DOT, tail_y, DOT, DOT))  # 좌측
    pygame.draw.rect(surface, (255, 255, 255), (tail_x, tail_y, DOT, DOT))  # 중앙 (흰색)
    pygame.draw.rect(surface, (0, 0, 0), (tail_x + DOT, tail_y, DOT, DOT))  # 우측
    pygame.draw.rect(surface, (0, 0, 0), (tail_x, tail_y + DOT, DOT, DOT))  # 아래

    # 내부 흰 배경
    pygame.draw.rect(surface, (255, 255, 255), body_rect)

    # 텍스트 렌더링
    surface.blit(text_surf, (x + padding_x, y + padding_y))