from PIL import Image, ImageDraw
import os

SRC = r"C:\Users\fpch1\OneDrive\Documentos\Plantillas personalizadas de Office\OneDrive\Imágenes\YADIRA\ICONOS"
DST = r"C:\Users\fpch1\OneDrive\Documentos\Plantillas personalizadas de Office\OneDrive\Documentos\yadira-web\icons"

os.makedirs(DST, exist_ok=True)

# (archivo_origen, archivo_destino, umbral_floodfill)
FILES = [
    ("agentes ia.png", "agentes_ia.png", 95, 0.485),
    ("imagen estrategia digital.png", "estrategia_digital.png", 90, 0.49),
    ("imagen shopify.jpg", "shopify.png", 45, None),
    ("imagen hotmart.png", "hotmart.png", 90, 0.49),
    ("imagen dropshipping.jpg", "dropshipping.png", 50, None),
    ("imgen venta online.png", "venta_online.png", 45, None),
    ("imagen estetica y belleza.png", "estetica_belleza.png", 95, 0.485),
    ("imagen mecanica.jpg", "mecanica.png", 45, None),
    ("imagen restauracion.png", "restauracion.png", 50, None),
    ("imagen  hosteleria.png", "hosteleria.png", 50, None),
    ("imagen pymes y emprendedores.jpg", "pymes.png", 45, None),
    ("imagen  automatizacion ia.png", "automatizacion_ia.png", 95, 0.485),
    ("imagen venta por whatsapp y redes.png", "venta_whatsapp.png", 95, 0.485),
    ("imagen videos cortos.jpg", "videos_cortos.png", 90, 0.49),
    ("imagen webultrarrapido.jpg", "web_ultrarrapido.png", 90, 0.49),
    ("imagen chatboot.png", "chatbot.png", 90, 0.49),
]

def remove_bg(path_in, path_out, thresh, circle_ratio):
    im = Image.open(path_in).convert("RGBA")
    w, h = im.size
    seeds = [
        (0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1),
        (w // 2, 0), (w // 2, h - 1), (0, h // 2), (w - 1, h // 2),
    ]
    for c in seeds:
        try:
            ImageDraw.floodfill(im, c, (0, 0, 0, 0), thresh=thresh)
        except Exception as e:
            print("fill error", path_in, c, e)

    # limpieza extra: cualquier pixel casi blanco que quede como halo se hace transparente
    px = im.load()
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a > 0 and r > 232 and g > 232 and b > 232:
                px[x, y] = (r, g, b, 0)

    # para fondos difusos: aplica además una máscara circular que garantiza
    # que no quede nada de fondo fuera del círculo del sticker
    if circle_ratio:
        mask = Image.new("L", (w, h), 0)
        d = ImageDraw.Draw(mask)
        r = int(min(w, h) * circle_ratio)
        cx, cy = w // 2, h // 2
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=255)
        alpha = im.split()[3]
        new_alpha = Image.composite(alpha, Image.new("L", (w, h), 0), mask)
        im.putalpha(new_alpha)

    im.save(path_out)
    print("ok:", os.path.basename(path_out))

for src_name, dst_name, thresh, circle_ratio in FILES:
    src_path = os.path.join(SRC, src_name)
    dst_path = os.path.join(DST, dst_name)
    if not os.path.exists(src_path):
        print("FALTA:", src_path)
        continue
    remove_bg(src_path, dst_path, thresh, circle_ratio)
