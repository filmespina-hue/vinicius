"""Look "Locker" (ref. 01): gera o LUT .cube e aplica o grade completo num frame.

Uso:
  python3 look_locker.py lut                      -> grade/PINA_Locker_Rec709_33.cube
  python3 look_locker.py frame entrada.jpg saida.jpg [intensidade 0-1]
Espera material já em Rec.709 (aplique a conversão do log antes do LUT).
"""
import sys, numpy as np
from PIL import Image, ImageFilter

def look(rgb):
    x = np.clip(rgb, 0, 1)
    # 1. pretos levantados, puxados para o marrom/vermelho
    lift = np.array([0.075, 0.060, 0.055])
    x = lift + x * (1 - lift)
    # 2. roll-off suave das altas: nada chega no branco puro
    knee, top = 0.70, np.array([0.93, 0.90, 0.84])
    hi = x > knee
    t = (x - knee) / (1 - knee)
    soft = knee + (top - knee) * (1 - np.exp(-1.6 * t)) / (1 - np.exp(-1.6))
    x = np.where(hi, soft, x)
    # 3. médios mais quentes (âmbar)
    l = x @ np.array([0.2126, 0.7152, 0.0722])
    w = (4 * l * (1 - l))[..., None]
    x = x + w * np.array([0.025, 0.008, -0.030])
    # 4. contraste levemente reduzido
    x = 0.5 + (x - 0.5) * 0.94
    # 5. dessaturação de ~20%
    l = (x @ np.array([0.2126, 0.7152, 0.0722]))[..., None]
    x = l + (x - l) * 0.80
    return np.clip(x, 0, 1)

def write_lut(path, n=33):
    g = np.linspace(0, 1, n)
    b, gg, r = np.meshgrid(g, g, g, indexing="ij")
    out = look(np.stack([r, gg, b], -1).reshape(-1, 3))
    with open(path, "w") as f:
        f.write('TITLE "PINA Locker Look"\nLUT_3D_SIZE %d\n' % n)
        for v in out: f.write("%.6f %.6f %.6f\n" % tuple(v))

def grade_frame(src, dst, amount=1.0):
    im = Image.open(src).convert("RGB")
    a = np.asarray(im, dtype=np.float32) / 255
    g = look(a)
    # bloom/halation: brilho suave e quente nas altas
    hl = np.clip((g - 0.72) / 0.28, 0, 1)
    blur = np.asarray(Image.fromarray((hl * 255).astype(np.uint8)).filter(
        ImageFilter.GaussianBlur(max(im.size) / 90)), dtype=np.float32) / 255
    g = 1 - (1 - g) * (1 - blur * np.array([0.22, 0.15, 0.10]))
    # grão fino
    rng = np.random.default_rng(1)
    grain = rng.normal(0, 0.018, a.shape[:2])[..., None]
    g = g + grain * (1 - np.abs(g - 0.5) * 1.2)
    g = a + (np.clip(g, 0, 1) - a) * amount
    Image.fromarray((np.clip(g, 0, 1) * 255 + 0.5).astype(np.uint8)).save(dst, quality=95)

if __name__ == "__main__":
    if sys.argv[1] == "lut":
        write_lut(sys.argv[2] if len(sys.argv) > 2 else "grade/PINA_Locker_Rec709_33.cube")
    else:
        grade_frame(sys.argv[2], sys.argv[3], float(sys.argv[4]) if len(sys.argv) > 4 else 1.0)
