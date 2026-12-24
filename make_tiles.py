"""산타·루돌프 그림(5열 x 7행, 흰 여백으로 구분된 35칸)에서 칸마다 잘라 tiles/t00~t34.webp로 저장한다.
경계는 흰 여백을 기준으로 측정한 값이다."""
import os
from PIL import Image

SRC = r'D:\514167f702a1017dbd38b97fe91f4e76.jpg'
OUT = r'D:\Workspace\games\christmas-memory\tiles'
INSET = 2
COLS = [(14, 145), (158, 289), (303, 434), (447, 579), (592, 722)]
ROWS = [(20, 150), (164, 293), (306, 439), (453, 585), (597, 729), (742, 869), (883, 1011)]

im = Image.open(SRC).convert('RGB')
os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT):
    if f.endswith('.webp'):
        os.remove(os.path.join(OUT, f))
n = 0
for (y0, y1) in ROWS:
    for (x0, x1) in COLS:
        t = im.crop((x0 + INSET, y0 + INSET, x1 - INSET, y1 - INSET)).resize((220, 220), Image.LANCZOS)
        t.save(os.path.join(OUT, f't{n:02d}.webp'), quality=90)
        n += 1
print('saved', n)
