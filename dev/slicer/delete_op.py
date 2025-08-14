from PIL import Image

image_path = "./right.png"

img = Image.open(image_path).convert("RGBA")
pixel_list = [list(img.getdata())[i * img.size[0]:(i + 1) * img.size[0]] for i in range(img.size[1])]

pixel_x = img.size[0]
pixel_y = img.size[1]

xy_list = []

for y in range(pixel_y):
    for x in range(pixel_x):
        if pixel_list[y][x][3] != 0:  # 알파값이 0이 아니면 (투명하지 않음)
            xy_list.append((x, y))

if not xy_list:
    print("이미지가 완전 투명입니다.")
    exit()

# 가장 작은/큰 x, y 좌표 계산
x_coords = [xy[0] for xy in xy_list]
y_coords = [xy[1] for xy in xy_list]

min_x = min(x_coords)
max_x = max(x_coords)
min_y = min(y_coords)
max_y = max(y_coords)

# crop (box: left, top, right, bottom)
cropped_image = img.crop((min_x, min_y, max_x + 1, max_y + 1))
cropped_image.save("./right.png")

print(f"자른 영역: ({min_x}, {min_y}) ~ ({max_x}, {max_y})")
