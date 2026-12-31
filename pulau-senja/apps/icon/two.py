# Puts the small red tag with a 2 on the app icon, so both games can sit side by side on a phone. Run once after make-icon.js: python3 apps/icon/two.py
import os
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__))
TAG = ['..kkkkkkkkk..', '.krrrrrrrrrk.', 'krhhhrrrrrrrk', 'krhwwwwwwrrrk', 'krwwwwwwwwrrk', 'krwwsrrwwwrrk', 'krrssrrwwwrrk', 'krrrrrwwwsrrk', 'krrrrwwwsrrrk', 'krrrwwwsrrrrk', 'krrwwwsrrrrrk', 'krrwwwwwwwrdk', 'krrwwwwwwwsdk', 'krrrsssssssdk', '.kdddddddddk.', '..kkkkkkkkk..']
INK = {'k': (58, 20, 28), 'r': (216, 60, 52), 'h': (244, 124, 96), 'd': (160, 36, 44), 'w': (255, 248, 224), 's': (150, 32, 40)}
def stamp(im, x, y):
    im = im.convert('RGBA')
    for j, r in enumerate(TAG):
        for i, c in enumerate(r):
            if c != '.': im.putpixel((x + i, y + j), INK[c] + (255,))
    return im
stamp(Image.open(D + '/fg.png'), 27, 24).save(D + '/fg.png')
app = stamp(Image.open(D + '/app.png'), 21, 18); app.save(D + '/app.png'); app.resize((288, 288), 0).save(D + '/../windows/winres/icon.png')
