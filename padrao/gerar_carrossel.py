# Motor oficial de carrossel @espanhanamoral - PADRAO VISUAL (vigente desde 07/12/2026)
# Estilo: cinematografico/editorial, FOTO REAL em todas as 8 paginas, sem fundo vermelho.
# Uso: python3 gerar_carrossel.py conteudo.json pasta_saida
# Sai com codigo 2 (e NAO gera nada) se faltar foto, se nao houver exatamente 6 slides,
# ou se algum texto nao couber. Nesse caso: corrigir e gerar de novo. Nunca publicar sem passar.
import json, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter, ImageEnhance

W, H = 1080, 1350
TOTAL = 8
NOITE = (11, 15, 20)            # fundo cinematografico (quase preto azulado)
AMARELO = (255, 205, 0)         # cor de destaque da marca
BRANCO = (255, 255, 255)
CINZA = (205, 212, 220)
CINZA2 = (150, 160, 172)
F_ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
F_XBOLD = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
F_BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
F_SEMI = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
F_REG = "/usr/share/fonts/opentype/inter/InterDisplay-Regular.otf"
F_MED = "/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf"
HANDLE = "@espanhanamoral"
M = 76                           # margem lateral
BASE = "."
ERROS = []

def font(p, s): return ImageFont.truetype(p, s)

def wrap(d, text, f, maxw):
    out = []
    for par in text.split("\n"):
        atual = ""
        for p in par.split():
            t = (atual + " " + p).strip()
            if d.textlength(t.replace("[", "").replace("]", ""), font=f) <= maxw: atual = t
            else:
                if atual: out.append(atual)
                atual = p
        out.append(atual)
    return out

def alt(d, text, f, maxw, esp): return len(wrap(d, text, f, maxw)) * int(f.size * esp)

def ajusta(d, text, path, size, minsize, maxw, maxh, esp, nome):
    s = size
    while s > minsize and alt(d, text, font(path, s), maxw, esp) > maxh: s -= 2
    f = font(path, s)
    if alt(d, text, f, maxw, esp) > maxh: ERROS.append(f"texto nao cabe: {nome}: {text[:40]}")
    return f

def bloco(d, text, f, x, y, maxw, cor, esp=1.25, cor_dest=AMARELO):
    # trechos entre [colchetes] saem na cor de destaque
    for linha in wrap(d, text, f, maxw):
        cx, dest = x, False
        for parte in linha.replace("[", "\x00[").replace("]", "]\x00").split("\x00"):
            if not parte: continue
            if parte.startswith("["): dest = True; parte = parte[1:]
            fim = parte.endswith("]")
            if fim: parte = parte[:-1]
            d.text((cx, y), parte, font=f, fill=cor_dest if dest else cor)
            cx += d.textlength(parte, font=f)
            if fim: dest = False
        y += int(f.size * esp)
    return y

def foto(path, w, h, foco=0.45):
    p = os.path.join(BASE, path)
    im = Image.open(p).convert("RGB")
    if min(im.size) < 700: ERROS.append(f"foto com baixa resolucao: {path} {im.size}")
    im = ImageOps.fit(im, (w, h), Image.LANCZOS, centering=(0.5, foco))
    im = ImageEnhance.Contrast(im).enhance(1.06)
    return ImageEnhance.Color(im).enhance(1.04)

def grad(im, y0, y1, a0=0, a1=255, cor=NOITE):
    ov = Image.new("RGBA", im.size, cor + (0,)); d = ImageDraw.Draw(ov)
    for y in range(max(0, y0), im.size[1]):
        t = min(1, max(0, (y - y0) / max(1, y1 - y0)))
        d.line([(0, y), (im.size[0], y)], fill=cor + (int(a0 + (a1 - a0) * (t ** 1.4)),))
    return Image.alpha_composite(im.convert("RGBA"), ov)

def topo_escuro(im, h=260, a=150):
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for y in range(h): d.line([(0, y), (W, y)], fill=(0, 0, 0, int(a * (1 - y / h) ** 1.5)))
    return Image.alpha_composite(im, ov)

def vinheta(im, forca=110):
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    d.ellipse([-W * 0.25, -H * 0.2, W * 1.25, H * 1.2], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(160))
    esc = Image.new("RGBA", (W, H), (0, 0, 0, forca)); esc.putalpha(Image.eval(m, lambda v: int(forca * (1 - v / 255))))
    return Image.alpha_composite(im, esc)

def tag(d, txt, x, y, fs=26):
    f = font(F_BOLD, fs); tw = d.textlength(txt, font=f)
    d.rounded_rectangle([x, y, x + tw + 44, y + fs + 26], (fs + 26) // 2, fill=AMARELO)
    d.text((x + 22, y + 11), txt, font=f, fill=NOITE)

def contador(d, n, y=64):
    f = font(F_SEMI, 26); t = f"{n:02d} / {TOTAL:02d}"; tw = d.textlength(t, font=f)
    d.text((W - M - tw, y + 10), t, font=f, fill=BRANCO)

def progresso(d, n):
    y = H - 34
    d.rectangle([M, y, W - M, y + 4], fill=(62, 68, 78))
    d.rectangle([M, y, M + (W - 2 * M) * n / TOTAL, y + 4], fill=AMARELO)

def rodape(d, n, seta=True):
    f = font(F_BOLD, 28); d.text((M, H - 92), HANDLE, font=f, fill=BRANCO)
    if seta and n < TOTAL:
        s = "Arrasta  →"; d.text((W - M - d.textlength(s, font=f), H - 92), s, font=f, fill=AMARELO)
    progresso(d, n)

def credito(im, txt, y):
    if not txt: ERROS.append("foto sem credito"); return
    d = ImageDraw.Draw(im); f = font(F_MED, 18)
    while d.textlength(txt, font=f) > W - 2 * M and len(txt) > 12: txt = txt[:-4] + "…"
    d.text((W - M - d.textlength(txt, font=f), y), txt, font=f, fill=(225, 228, 232))

def exige_foto(item, nome):
    if not item.get("foto"): ERROS.append(f"{nome}: sem foto (obrigatoria em todas as paginas)"); return False
    if not os.path.exists(os.path.join(BASE, item["foto"])): ERROS.append(f"{nome}: foto nao encontrada {item['foto']}"); return False
    return True

def capa(c):
    if not exige_foto(c, "capa"): return None
    im = foto(c["foto"], W, H, c.get("foco", 0.45)).convert("RGBA")
    im = vinheta(topo_escuro(grad(im, 380, 1000, 0, 250)))
    d = ImageDraw.Draw(im, "RGBA")
    tag(d, c.get("tag", "").upper(), M, 64); contador(d, 1)
    tit = c["titulo"].upper()
    f_t = ajusta(d, tit, F_ANTON, 132, 84, W - 2 * M, 520, 1.02, "capa.titulo")
    f_s = ajusta(d, c.get("sub", ""), F_MED, 40, 32, W - 2 * M, 150, 1.32, "capa.sub")
    h_t = alt(d, tit, f_t, W - 2 * M, 1.02); h_s = alt(d, c.get("sub", ""), f_s, W - 2 * M, 1.32) if c.get("sub") else 0
    y = H - 150 - h_s - 68 - h_t
    y = bloco(d, tit, f_t, M, y, W - 2 * M, BRANCO, 1.02)
    y += 34; d.rectangle([M, y, M + 120, y + 7], fill=AMARELO); y += 34
    if c.get("sub"): bloco(d, c["sub"], f_s, M, y, W - 2 * M, CINZA, 1.32)
    rodape(d, 1); credito(im, c.get("credito"), 118)
    return im

FOTO_H = 840

def slide(s, n):
    if not exige_foto(s, f"slide {n}"): return None
    im = Image.new("RGBA", (W, H), NOITE + (255,))
    im.paste(foto(s["foto"], W, FOTO_H, s.get("foco", 0.5)), (0, 0))
    im = topo_escuro(grad(im, 380, FOTO_H + 2, 0, 255))
    d = ImageDraw.Draw(im, "RGBA")
    contador(d, n)
    if s.get("rotulo"): tag(d, s["rotulo"].upper(), M, 64)
    credito(im, s.get("credito"), 118)
    reserva = 0
    if s.get("destaque"): reserva += 96
    if s.get("chamada"): reserva += 84
    if s.get("fonte"): reserva += 40
    f_t = ajusta(d, s["titulo"], F_XBOLD, 64, 46, W - 2 * M, 160, 1.1, f"slide {n} titulo")
    f_x = ajusta(d, s["texto"], F_REG, 40, 31, W - 2 * M, 330, 1.38, f"slide {n} texto")
    h = alt(d, s["titulo"], f_t, W - 2 * M, 1.1) + 22 + alt(d, s["texto"], f_x, W - 2 * M, 1.38) + 18 + reserva
    y = max(560, H - 140 - h)
    d.text((M, y - 150), f"{n - 1:02d}", font=font(F_ANTON, 150), fill=AMARELO)
    y = bloco(d, s["titulo"], f_t, M, y + 30, W - 2 * M, BRANCO, 1.1) + 22
    y = bloco(d, s["texto"], f_x, M, y, W - 2 * M, CINZA, 1.38) + 18
    if s.get("destaque"):
        f = font(F_XBOLD, 34); t = s["destaque"]; tw = d.textlength(t, font=f)
        if tw > W - 2 * M - 48: ERROS.append(f"slide {n}: destaque longo demais")
        d.rounded_rectangle([M, y, M + tw + 48, y + 70], 14, fill=AMARELO)
        d.text((M + 24, y + 15), t, font=f, fill=NOITE); y += 96
    if s.get("chamada"):
        f = font(F_BOLD, 30); t = s["chamada"]; tw = d.textlength(t, font=f)
        d.rounded_rectangle([M, y, M + tw + 48, y + 62], 31, outline=AMARELO, width=3)
        d.text((M + 24, y + 14), t, font=f, fill=AMARELO); y += 84
    if s.get("fonte"):
        d.text((M, y), "Fonte: " + s["fonte"], font=font(F_MED, 22), fill=CINZA2)
    rodape(d, n)
    return im

def final(f_):
    if not exige_foto(f_, "final"): return None
    im = foto(f_["foto"], W, H, f_.get("foco", 0.5)).convert("RGBA")
    im = im.filter(ImageFilter.GaussianBlur(3))
    im = Image.alpha_composite(im, Image.new("RGBA", (W, H), NOITE + (200,)))
    d = ImageDraw.Draw(im, "RGBA")
    tag(d, "COMENTA AQUI", M, 64); contador(d, TOTAL); credito(im, f_.get("credito"), 118)
    tit = f_["titulo"].upper()
    f_t = ajusta(d, tit, F_ANTON, 104, 70, W - 2 * M, 330, 1.04, "final.titulo")
    y = bloco(d, tit, f_t, M, 200, W - 2 * M, BRANCO, 1.04) + 36
    ops = f_.get("opcoes", [])[:5]
    if not 2 <= len(ops) <= 5: ERROS.append("final: precisa de 2 a 5 opcoes")
    fo = font(F_BOLD, 36); fn = font(F_ANTON, 44)
    for i, op in enumerate(ops, 1):
        if d.textlength(op, font=fo) > W - 2 * M - 130: ERROS.append(f"final: opcao longa demais: {op}")
        d.rounded_rectangle([M, y, W - M, y + 82], 18, fill=(28, 34, 42), outline=(74, 82, 94), width=2)
        d.text((M + 28, y + 12), str(i), font=fn, fill=AMARELO)
        d.text((M + 88, y + 20), op, font=fo, fill=BRANCO); y += 98
    y += 18
    f_x = ajusta(d, f_["texto"], F_MED, 36, 28, W - 2 * M, H - 120 - y, 1.35, "final.texto")
    bloco(d, f_["texto"], f_x, M, y, W - 2 * M, CINZA, 1.35)
    d.text((M, H - 92), HANDLE + "  •  YouTube: Espanha Na Moral", font=font(F_BOLD, 28), fill=BRANCO)
    progresso(d, TOTAL)
    return im

def main():
    global BASE
    arq, out = sys.argv[1], sys.argv[2]
    BASE = os.path.dirname(os.path.abspath(arq))
    dados = json.load(open(arq, encoding="utf-8"))
    if len(dados.get("slides", [])) != 6: ERROS.append("o carrossel precisa de EXATAMENTE 6 slides de conteudo (capa + 6 + final = 8 paginas)")
    if not dados.get("final"): ERROS.append("falta a pagina final")
    imgs = [capa(dados["capa"])] + [slide(s, i) for i, s in enumerate(dados.get("slides", []), 2)] + [final(dados.get("final", {}))]
    if ERROS or any(i is None for i in imgs):
        print(json.dumps({"ok": False, "erros": ERROS}, ensure_ascii=False, indent=1)); sys.exit(2)
    os.makedirs(out, exist_ok=True)
    for i, im in enumerate(imgs, 1):
        p = os.path.join(out, f"slide_{i:02d}.jpg"); im.convert("RGB").save(p, "JPEG", quality=92); print(p)
    print(json.dumps({"ok": True, "paginas": len(imgs)}))

if __name__ == "__main__": main()
