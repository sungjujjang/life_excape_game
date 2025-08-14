from PIL import Image, ImageDraw

# 설정
DOT_SIZE = 20  # 도트 한 칸 크기 (픽셀)
DOT_COLOR = (255, 0, 0, 255)  # 빨간색, 불투명
BG_COLOR = (0, 0, 0, 0)  # 완전 투명 배경
INPUT_FILE = 'dot_map.txt'
OUTPUT_FILE = 'dot_output.png'

# 텍스트 파일 읽기
def load_dot_map(filename):
    with open(filename, 'r') as f:
        lines = f.readlines()
    dot_map = [list(line.strip()) for line in lines if line.strip()]
    return dot_map

# 이미지 그리기
def draw_dot_image(dot_map):
    width = len(dot_map[0]) * DOT_SIZE
    height = len(dot_map) * DOT_SIZE
    image = Image.new('RGBA', (width, height), BG_COLOR)
    draw = ImageDraw.Draw(image)

    for y, row in enumerate(dot_map):
        for x, val in enumerate(row):
            if val == '1':
                left = x * DOT_SIZE
                top = y * DOT_SIZE
                right = left + DOT_SIZE
                bottom = top + DOT_SIZE
                draw.rectangle([left, top, right, bottom], fill=DOT_COLOR)

    return image

# 실행
if __name__ == '__main__':
    dot_map = load_dot_map(INPUT_FILE)
    img = draw_dot_image(dot_map)
    img.save(OUTPUT_FILE, 'PNG')
    print(f"'{OUTPUT_FILE}'로 저장 완료.")
