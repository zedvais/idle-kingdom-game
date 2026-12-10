# A tiny vector painter on PIL + numpy: shapes with gradient fills,
# one dark outline around the whole silhouette, soft shadow, highlights.
# Coordinates are on a 100 x 100 grid.
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

SS = 4  # supersampling


def hexc(c):
    if isinstance(c, str):
        c = c.lstrip('#')
        return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
    return tuple(c)


def mix(a, b, t):
    a, b = hexc(a), hexc(b)
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def shade(c, t):
    """t > 0 lighter, t < 0 darker"""
    return mix(c, (255, 255, 255), t) if t >= 0 else mix(c, (0, 0, 0), -t)


def rot(points, cx, cy, deg):
    if not deg:
        return points
    r = math.radians(deg)
    cs, sn = math.cos(r), math.sin(r)
    return [(cx + (x - cx) * cs - (y - cy) * sn, cy + (x - cx) * sn + (y - cy) * cs) for x, y in points]


class Painter:
    def __init__(self, px=128, margin=6, width=None, ss=None):
        global SS
        self.ss = ss or 4
        SS = self.ss
        self.px = px
        self.pw = width or px  # picture width in pixels (height = px)
        self.n = px * SS
        self.nw = self.pw * SS
        self.margin = margin
        self.rgb = np.zeros((self.n, self.nw, 3), np.float32)
        self.a = np.zeros((self.n, self.nw), np.float32)
        yy, xx = np.mgrid[0:self.n, 0:self.nw].astype(np.float32)
        s = (self.n - 2 * margin * SS) / 100.0
        self.ux = (xx - margin * SS) / s
        self.uy = (yy - margin * SS) / s
        self.scale = s
        self.tilt = 0  # whole-icon rotation for helpers
        self.sil = np.zeros((self.n, self.nw), np.float32)  # silhouette for outline

    # --- geometry to mask -------------------------------------------------
    def P(self, x, y):
        s = self.scale
        m = self.margin * SS
        return (m + x * s, m + y * s)

    def _mask(self, drawfn):
        img = Image.new('L', (self.nw, self.n), 0)
        d = ImageDraw.Draw(img)
        drawfn(d)
        return np.asarray(img, np.float32) / 255.0

    def tilt_pts(self, pts):
        return rot(pts, 50, 50, self.tilt)

    def poly_mask(self, pts):
        pts = self.tilt_pts(pts)
        return self._mask(lambda d: d.polygon([self.P(x, y) for x, y in pts], fill=255))

    def ellipse_pts(self, cx, cy, rx, ry, deg=0, steps=72, a0=0, a1=360):
        pts = []
        for i in range(steps + 1):
            t = math.radians(a0 + (a1 - a0) * i / steps)
            pts.append((cx + rx * math.cos(t), cy + ry * math.sin(t)))
        return rot(pts, cx, cy, deg)

    def rrect_pts(self, cx, cy, w, h, r=0, deg=0):
        r = min(r, w / 2, h / 2)
        pts = []
        if r <= 0.01:
            pts = [(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2), (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2)]
        else:
            for (ox, oy, a0) in ((w / 2 - r, -h / 2 + r, -90), (w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180)):
                for i in range(9):
                    t = math.radians(a0 + 90 * i / 8)
                    pts.append((cx + ox + r * math.cos(t), cy + oy + r * math.sin(t)))
        return rot(pts, cx, cy, deg)

    def line_mask(self, pts, width):
        pts = self.tilt_pts(pts)
        w = width * self.scale

        def fn(d):
            pp = [self.P(x, y) for x, y in pts]
            d.line(pp, fill=255, width=max(1, int(w)), joint='curve')
            for p in (pp[0], pp[-1]):
                d.ellipse([p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2], fill=255)
        return self._mask(fn)

    # --- fills ----------------------------------------------------------------
    def grad(self, c1, c2, angle=90, mask=None):
        """linear gradient c1 -> c2 along angle (90 = top to bottom) over the mask's box"""
        r = math.radians(angle)
        dx, dy = math.cos(r), math.sin(r)
        proj = self.ux * dx + self.uy * dy
        if mask is not None and mask.max() > 0:
            sel = proj[mask > 0.5] if (mask > 0.5).any() else proj[mask > 0]
            lo, hi = float(sel.min()), float(sel.max())
        else:
            lo, hi = float(proj.min()), float(proj.max())
        t = np.clip((proj - lo) / max(hi - lo, 1e-3), 0, 1)[..., None]
        a, b = np.array(hexc(c1), np.float32), np.array(hexc(c2), np.float32)
        return a + (b - a) * t

    def radial(self, c1, c2, cx, cy, r):
        d = np.sqrt((self.ux - cx) ** 2 + (self.uy - cy) ** 2) / r
        t = np.clip(d, 0, 1)[..., None]
        a, b = np.array(hexc(c1), np.float32), np.array(hexc(c2), np.float32)
        return a + (b - a) * t

    def paint(self, mask, fill, alpha=1.0, silhouette=True):
        if isinstance(fill, (tuple, list, str)):
            fill = np.broadcast_to(np.array(hexc(fill), np.float32), self.rgb.shape)
        m = mask * alpha
        na = m + self.a * (1 - m)
        safe = np.maximum(na, 1e-6)[..., None]
        self.rgb = (fill * m[..., None] + self.rgb * (self.a * (1 - m))[..., None]) / safe
        self.a = na
        if silhouette:
            self.sil = np.maximum(self.sil, mask)
        return mask

    # convenience shapes: fill may be a color or (c1, c2[, angle])
    def _fill(self, fill, mask):
        if isinstance(fill, tuple) and len(fill) >= 2 and not isinstance(fill[0], (int, float)):
            angle = fill[2] if len(fill) > 2 else 90
            return self.grad(fill[0], fill[1], angle, mask)
        return fill

    def poly(self, pts, fill, alpha=1.0, sil=True):
        m = self.poly_mask(pts)
        return self.paint(m, self._fill(fill, m), alpha, sil)

    def ellipse(self, cx, cy, rx, ry, fill, deg=0, alpha=1.0, sil=True):
        return self.poly(self.ellipse_pts(cx, cy, rx, ry, deg), fill, alpha, sil)

    def circle(self, cx, cy, r, fill, alpha=1.0, sil=True):
        return self.ellipse(cx, cy, r, r, fill, 0, alpha, sil)

    def rrect(self, cx, cy, w, h, r, fill, deg=0, alpha=1.0, sil=True):
        return self.poly(self.rrect_pts(cx, cy, w, h, r, deg), fill, alpha, sil)

    def line(self, pts, width, fill, alpha=1.0, sil=True):
        m = self.line_mask(pts, width)
        return self.paint(m, self._fill(fill, m), alpha, sil)

    def ring(self, cx, cy, rx, ry, width, fill, a0=0, a1=360, alpha=1.0, sil=True, deg=0):
        pts = self.ellipse_pts(cx, cy, rx, ry, deg, 72, a0, a1)
        return self.line(pts, width, fill, alpha, sil)

    def star(self, cx, cy, r1, r2, n=5, deg=-90):
        pts = []
        for i in range(n * 2):
            r = r1 if i % 2 == 0 else r2
            t = math.radians(deg + i * 180 / n)
            pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))
        return pts

    def glow(self, cx, cy, r, color, alpha=0.5, ry=None):
        ry = ry or r
        d = np.sqrt(((self.ux - cx) / r) ** 2 + ((self.uy - cy) / ry) ** 2)
        m = np.clip(1 - d, 0, 1) ** 2
        fill = np.broadcast_to(np.array(hexc(color), np.float32), self.rgb.shape)
        self.paint(m, fill, alpha, False)

    def gloss(self, mask, strength=0.35, top=True):
        """white sheen on the upper part of a mask"""
        g = self.grad((255, 255, 255), (255, 255, 255), 90, mask)
        ys = self.uy[mask > 0.5] if (mask > 0.5).any() else self.uy[mask > 0]
        lo, hi = float(ys.min()), float(ys.max())
        t = np.clip((self.uy - lo) / max(hi - lo, 1e-3), 0, 1)
        fade = np.clip(1 - t * 2.2, 0, 1) if top else np.clip(t * 2 - 1, 0, 1)
        m = mask * fade * strength
        self.rgb = self.rgb * (1 - m[..., None]) + g * m[..., None]

    # --- finish -----------------------------------------------------------------
    def finish(self, outline=(14, 16, 22), width=2.2, shadow=True):
        n = self.n
        rgb, a = self.rgb, self.a
        out_rgb = np.zeros_like(rgb)
        out_a = np.zeros_like(a)
        if width > 0:
            sil = Image.fromarray((self.sil * 255).astype(np.uint8))
            k = int(width * SS) * 2 + 1
            dil = np.asarray(sil.filter(ImageFilter.MaxFilter(k if k % 2 else k + 1)), np.float32) / 255.0
            if shadow:
                sh = Image.fromarray((dil * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3 * SS))
                sh = np.asarray(sh, np.float32) / 255.0
                off = int(2.5 * SS)
                shifted = np.zeros_like(sh)
                shifted[off:, off // 2:] = sh[:-off, :sh.shape[1] - off // 2]
                sh = shifted * 0.55
                out_rgb = np.zeros_like(rgb)
                out_a = sh
            oc = np.array(hexc(outline), np.float32)
            out_rgb = out_rgb * (1 - dil[..., None]) + oc * dil[..., None]
            out_a = dil + out_a * (1 - dil)
        # paint content over
        out_rgb = out_rgb * (1 - a[..., None]) + rgb * a[..., None]
        out_a = a + out_a * (1 - a)
        img = np.dstack([np.clip(out_rgb, 0, 255), np.clip(out_a * 255, 0, 255)]).astype(np.uint8)
        im = Image.fromarray(img, 'RGBA')
        return im.resize((self.pw, self.px), Image.LANCZOS)
