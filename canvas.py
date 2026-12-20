"""Tiny deterministic raster canvas (stdlib only).

Flat-shape drawing at supersampled resolution: ellipses, polygons,
thick polylines and arcs, filled by row spans. No randomness, no
clock, no network — two runs produce byte-identical pixels.
"""

import math


class Canvas:
    def __init__(self, width, height, background):
        self.w = width
        self.h = height
        self.px = bytearray(background * (width * height))

    def _span(self, y, x0, x1, color):
        if y < 0 or y >= self.h:
            return
        x0 = max(0, x0)
        x1 = min(self.w - 1, x1)
        if x1 < x0:
            return
        row = y * self.w * 3
        self.px[row + x0 * 3: row + (x1 + 1) * 3] = color * (x1 - x0 + 1)

    def rect(self, x0, y0, x1, y1, color):
        for y in range(int(y0), int(y1) + 1):
            self._span(y, int(x0), int(x1), color)

    def ellipse(self, cx, cy, rx, ry, color):
        for y in range(int(cy - ry), int(cy + ry) + 1):
            t = (y - cy) / ry
            if abs(t) > 1:
                continue
            dx = rx * math.sqrt(1 - t * t)
            self._span(y, int(cx - dx), int(cx + dx), color)

    def circle(self, cx, cy, r, color):
        self.ellipse(cx, cy, r, r, color)

    def polygon(self, points, color):
        ys = [p[1] for p in points]
        for y in range(int(min(ys)), int(max(ys)) + 1):
            nodes = []
            n = len(points)
            for i in range(n):
                x0, y0 = points[i]
                x1, y1 = points[(i + 1) % n]
                if (y0 <= y < y1) or (y1 <= y < y0):
                    nodes.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
            nodes.sort()
            for i in range(0, len(nodes) - 1, 2):
                self._span(y, int(nodes[i]), int(nodes[i + 1]), color)

    def thick_line(self, points, width, color):
        r = width / 2
        for (x0, y0), (x1, y1) in zip(points, points[1:]):
            steps = max(2, int(math.hypot(x1 - x0, y1 - y0) / max(2.0, r * 0.6)))
            for i in range(steps + 1):
                t = i / steps
                self.circle(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, r, color)

    def arc(self, cx, cy, rx, ry, start_deg, end_deg, width, color):
        pts = []
        steps = 48
        for i in range(steps + 1):
            a = math.radians(start_deg + (end_deg - start_deg) * i / steps)
            pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
        self.thick_line(pts, width, color)

    def downsample2(self):
        """Box-downsample by 2, returning (w, h, rgb bytes)."""
        w, h = self.w // 2, self.h // 2
        out = bytearray(w * h * 3)
        src, sw = self.px, self.w * 3
        for y in range(h):
            r0 = (2 * y) * sw
            r1 = r0 + sw
            base = y * w * 3
            for x in range(w):
                i = x * 6
                o = base + x * 3
                for c in range(3):
                    out[o + c] = (src[r0 + i + c] + src[r0 + i + 3 + c]
                                  + src[r1 + i + c] + src[r1 + i + 3 + c]) // 4
        return w, h, bytes(out)
