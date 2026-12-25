"""Cover: source frame 100 (horse walking head-on, head lowered, blaze and halter clear). In this frame there is a
small gap between the pickup (right edge ~x 317) and the horse's left ear (~x 330), so the crop starts at x 327:
no vehicle in frame, both ears inside. Same gentle background softening as the Reel (mask clears the horse)."""
import sys
from PIL import Image, ImageFilter, ImageDraw
n, x0, y0, z = 100, 327, 390, 2.3
left, top, right, hoof = 325, 533, 542, 1067
im = Image.open(f'fr/{n:04d}.png').convert('RGB')
bl = im.filter(ImageFilter.GaussianBlur(3.5)); m = Image.new('L', im.size, 0)
ImageDraw.Draw(m).ellipse((left-160, top-170, right+160, hoof+170), fill=255); m = m.filter(ImageFilter.GaussianBlur(70))
im = Image.composite(im, bl, m)
w, h = 1080/z, 1920/z
im.crop((x0, y0, int(x0+w), int(y0+h))).resize((1080,1920), Image.LANCZOS).save(sys.argv[1])
