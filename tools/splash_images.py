"""Loading screen pictures.
python3 splash_images.py <thumbnail with logo> <same art without logo> <long 3D logo> <out dir>"""
import cv2, numpy as np, sys
from PIL import Image
A, B, LG, out = sys.argv[1:5]
new = cv2.imread(A)[:, :, :3]
old = cv2.resize(cv2.imread(B), (1920, 1080), interpolation=cv2.INTER_CUBIC).astype(np.float32)
Image.fromarray(new[:, :, ::-1]).save(out + '/wide.webp', quality=84, method=6)
# picture without the logo: take that part of the sky from the version without it, matched in color, soft edges
y0, y1, x0, x1 = 26, 222, 22, 712
im = new.astype(np.float32)
ring = np.zeros((1080, 1920), bool); ring[y0 - 8:y1 + 30, x0 - 8:x1] = True; ring[y0:y1, x0:x1] = False
off = np.median((im - old)[ring], axis=0)
m = np.zeros((1080, 1920), np.float32); m[y0:y1, x0:x1] = 1
m = cv2.GaussianBlur(m, (0, 0), 6)[:, :, None]
core = np.zeros_like(m); core[y0 + 12:y1 - 12, x0 + 12:x1 - 12] = 1
m = np.maximum(m, core)
im = im * (1 - m) + (old + off) * m


def tall(a, b, name, ext=430):   # part of the picture with more sky on top
    c = im[:, a:b]; w = b - a; H = 1080 + ext
    top = np.median(im[0:6, 760:1050].reshape(-1, 3), 0); far = np.array([200, 112, 34], np.float32)
    t = np.clip((ext - np.arange(H)) / ext, 0, 1)[:, None, None]
    sky = np.broadcast_to(top * (1 - t) + far * t, (H, w, 3)).astype(np.float32)
    k = np.clip(np.arange(1080) / 92, 0, 1); k = (k * k * (3 - 2 * k))[:, None, None]
    o = sky.copy(); o[ext:] = sky[ext:] * (1 - k) + c * k
    o += np.random.default_rng(1).normal(0, .7, o.shape)
    Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)[:, :, ::-1]).save(out + '/' + name, quality=84, method=6)


tall(478, 1182, 'phone.webp')
tall(160, 1540, 'tablet.webp')
l = Image.open(LG); l.thumbnail((1100, 600), Image.LANCZOS); l.save(out + '/logo.webp', quality=86, method=6)
