from PIL import Image
import os

# 설정
input_file = "./Bob_idle_anim_16x16.png"
output_folder = "output_tiles"
tile_size = 16
scale = 10  # 예: 16 → 64

os.makedirs(output_folder, exist_ok=True)

# 이미지 열기
img = Image.open(input_file).convert("RGBA")
w, h = img.size

count = 0

for x in range(0, w, tile_size):
    tile = img.crop((x, 0, x + tile_size, h))
    x_up = tile_size * scale
    tile_big = tile.resize((tile_size * scale, h * scale), Image.NEAREST)
    tile_big.save(os.path.join(output_folder, f"tile_{count}.png"))
    count += 1
    
print(f"{count}개의 타일이 저장되었습니다.")

