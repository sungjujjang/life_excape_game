import pygame

def draw_dot_rect(screen, rect, dot_color, fill_color, dot_size=4, gap=0):
    # 배경 채우기
    pygame.draw.rect(screen, fill_color, rect)

    x = rect.left
    while x <= rect.right - dot_size:
        pygame.draw.rect(screen, dot_color, (x, rect.top, dot_size, dot_size))
        pygame.draw.rect(screen, dot_color, (x, rect.bottom - dot_size, dot_size, dot_size))
        x += dot_size + gap
    
    if (x - (dot_size + gap)) < rect.right - dot_size:
        pygame.draw.rect(screen, dot_color, (rect.right - dot_size, rect.top, dot_size, dot_size))
        pygame.draw.rect(screen, dot_color, (rect.right - dot_size, rect.bottom - dot_size, dot_size, dot_size))
        
        
    
    # Left
    y = rect.top
    while y <= rect.bottom - dot_size:
        pygame.draw.rect(screen, dot_color, (rect.left, y, dot_size, dot_size))
        pygame.draw.rect(screen, dot_color, (rect.right - dot_size, y, dot_size, dot_size))
        y += dot_size + gap
        
    if (y - (dot_size + gap)) < rect.bottom - dot_size:
        pygame.draw.rect(screen, dot_color, (rect.left, rect.bottom - dot_size, dot_size, dot_size))
        pygame.draw.rect(screen, dot_color, (rect.right - dot_size, rect.bottom - dot_size, dot_size, dot_size))