# -*- coding: utf-8 -*-
"""Apex 语音切换器 · 启动时拼合主窗口。北冥若曦 / 蝶梦影。

只读取本进程已排版的 Tk 客户区。像素只在内存中使用，不读桌面或写入文件。
使用 Windows 自带的 OpenGL 接口。失败时由主程序恢复普通淡入。
"""
from array import array
import ctypes as C
from math import cos, hypot, pi, sin
from random import Random
from struct import pack
from time import perf_counter
import tkinter as tk


DURATION = 1.04
_MAX_PIXELS = 6_000_000


def _api(dll, name, result, *args):
    fn = getattr(dll, name)
    fn.argtypes, fn.restype = args, result
    return fn


def _check(value):
    if not value:
        raise OSError("The startup surface is unavailable")
    return value


def _window_pixels(hwnd, w, h):
    """Read a top-down 32-bit DIB from our own HWND, with a white row for solid colors."""
    ptr, num = C.c_void_p, C.c_int
    user, gdi = C.WinDLL("user32"), C.WinDLL("gdi32")
    get_dc = _api(user, "GetDC", ptr, ptr)
    release_dc = _api(user, "ReleaseDC", num, ptr, ptr)
    create_dc = _api(gdi, "CreateCompatibleDC", ptr, ptr)
    delete_dc = _api(gdi, "DeleteDC", num, ptr)
    create_bitmap = _api(gdi, "CreateCompatibleBitmap", ptr, ptr, num, num)
    delete_obj = _api(gdi, "DeleteObject", num, ptr)
    select = _api(gdi, "SelectObject", ptr, ptr, ptr)
    paint = _api(user, "PrintWindow", num, ptr, ptr, num)
    read = _api(gdi, "GetDIBits", num, ptr, ptr, num, num, ptr, ptr, num)
    screen = _check(get_dc(hwnd))
    mem = bmp = old = None
    try:
        mem = _check(create_dc(screen))
        bmp = _check(create_bitmap(screen, w, h))
        old = _check(select(mem, bmp))
        _check(paint(hwnd, mem, 3))  # PW_CLIENTONLY | PW_RENDERFULLCONTENT
        select(mem, old)
        old = None
        size = w * h * 4
        pixels = C.create_string_buffer(size + 4 * w)
        header = pack("<IiiHHIIiiII", 40, w, -h, 1, 32, 0, size, 0, 0, 0, 0)
        _check(read(mem, bmp, 0, h, pixels, header, 0) == h)
        # Empty or unmapped clients may report a successful PrintWindow.
        sample = memoryview(pixels).cast("B").cast("I")
        if len({color & 0xffffff for color in sample[:w*h:max(1, w*h//3000)]}) < 5:
            raise OSError("The window is not yet painted")
        C.memset(C.addressof(pixels) + size, 255, 4 * w)
        return pixels
    finally:
        if old:
            select(mem, old)
        if bmp:
            delete_obj(bmp)
        if mem:
            delete_dc(mem)
        release_dc(hwnd, screen)


class _Surface:
    """Render on a separate child so Tk never shares a window DC with OpenGL."""

    def __init__(self, hwnd, w, h, pixels):
        self.hwnd, self.w, self.h = hwnd, w, h
        ptr, num = C.c_void_p, C.c_int
        user, gdi, gl = C.WinDLL("user32"), C.WinDLL("gdi32"), C.WinDLL("opengl32")
        self.gl = gl
        get_dc = _api(user, "GetDC", ptr, ptr)
        self._release = _api(user, "ReleaseDC", num, ptr, ptr)
        choose = _api(gdi, "ChoosePixelFormat", num, ptr, ptr)
        describe = _api(gdi, "DescribePixelFormat", num, ptr, num, num, ptr)
        set_format = _api(gdi, "SetPixelFormat", num, ptr, num, ptr)
        self._get = get_dc
        self._blit = _api(gdi, "SetDIBitsToDevice", num, ptr, num, num, num, num,
                          num, num, num, num, ptr, ptr, num)
        self._buffer = C.create_string_buffer(w*h*4)
        self._header = pack("<IiiHHIIiiII", 40, w, h, 1, 32, 0, w*h*4, 0, 0, 0, 0)
        create = _api(gl, "wglCreateContext", ptr, ptr)
        self._current = _api(gl, "wglMakeCurrent", num, ptr, ptr)
        self._delete = _api(gl, "wglDeleteContext", num, ptr)
        self.dc = self.rc = None
        try:
            self.dc = _check(get_dc(hwnd))
            # PFD_DRAW_TO_WINDOW | PFD_SUPPORT_OPENGL | PFD_DOUBLEBUFFER, RGBA.
            request = pack("<HHIBB30x", 40, 1, 0x25, 0, 32)
            index = _check(choose(self.dc, request))
            actual = C.create_string_buffer(40)
            _check(describe(self.dc, index, 40, actual))
            _check(actual[4][0] & 0x01)
            _check(set_format(self.dc, index, actual))
            self.rc = _check(create(self.dc))
            _check(self._current(self.dc, self.rc))
            self._prepare(pixels)
        except Exception:
            self.close()
            raise

    def _prepare(self, pixels):
        gl, w, h = self.gl, self.w, self.h
        gl.glViewport(0, 0, w, h)
        gl.glMatrixMode(0x1701)  # GL_PROJECTION
        gl.glLoadIdentity()
        _api(gl, "glOrtho", None, *([C.c_double] * 6))(0, w, h, 0, -1, 1)
        gl.glMatrixMode(0x1700)
        gl.glLoadIdentity()
        gl.glDisable(0x0BD0)  # Dithering can change 8-bit text colors.
        gl.glEnable(0x0BE2)
        gl.glBlendFunc(0x0302, 0x0303)  # SRC_ALPHA, ONE_MINUS_SRC_ALPHA
        gl.glEnable(0x0DE1)
        gl.glBindTexture(0x0DE1, 1)
        for mode in (0x2800, 0x2801):
            gl.glTexParameteri(0x0DE1, mode, 0x2601)  # GL_LINEAR
        for axis in (0x2802, 0x2803):
            gl.glTexParameteri(0x0DE1, axis, 0x812F)  # CLAMP_TO_EDGE
        # RGB internal format deliberately ignores the undefined GDI alpha channel.
        gl.glTexImage2D(0x0DE1, 0, 0x1907, w, h + 1, 0, 0x80E1, 0x1401, pixels)
        for state in (0x8074, 0x8076, 0x8078):  # vertex, color, texture coordinates
            gl.glEnableClientState(state)
        _check(gl.glGetError() == 0)

    def draw(self, vertices):
        gl = self.gl
        address, count = vertices.buffer_info()
        # Contiguous (x, y, u, v, red, green, blue, opacity) float32 vertices.
        gl.glVertexPointer(2, 0x1406, 32, C.c_void_p(address))
        gl.glTexCoordPointer(2, 0x1406, 32, C.c_void_p(address + 8))
        gl.glColorPointer(4, 0x1406, 32, C.c_void_p(address + 16))
        gl.glDrawArrays(0x0004, 0, count // 8)
        _check(gl.glGetError() == 0)

    def present(self, target):
        # Native SwapBuffers can stall for hundreds of milliseconds on layered
        # Tk windows. Read the back buffer directly in Windows' bottom-up order.
        w, h = self.w, self.h
        self.gl.glReadPixels(0, 0, w, h, 0x80E1, 0x1401, self._buffer)
        _check(self.gl.glGetError() == 0)
        dc = _check(self._get(target))
        try:
            _check(self._blit(dc, 0, 0, w, h, 0, 0, 0, h, self._buffer, self._header, 0) == h)
        finally:
            self._release(target, dc)

    def close(self):
        if self.rc:
            self._current(None, None)
            self._delete(self.rc)
            self.rc = None
        if self.dc:
            self._release(self.hwnd, self.dc)
            self.dc = None


def _tiles(w, h, rng):
    """Jitter shared vertices once so the final triangles cannot leave seams."""
    def area(a, b, c):
        return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])

    nx, ny = 13, 10
    grid = []
    for row in range(ny + 1):
        line = []
        for col in range(nx + 1):
            jx = rng.uniform(-.33, .33) if 0 < col < nx else 0
            jy = rng.uniform(-.33, .33) if 0 < row < ny else 0
            line.append((round(w * (col + jx) / nx), round(h * (row + jy) / ny)))
        grid.append(line)
    for row in range(ny):
        for col in range(nx):
            a, b = grid[row][col:col + 2]
            d, c = grid[row + 1][col:col + 2]
            # Maximize the smallest signed area, even for a concave cell.
            if min(area(a,b,c), area(c,d,a)) > min(area(a,b,d), area(b,c,d)):
                yield a, b, c
                yield c, d, a
            else:
                yield a, b, d
                yield b, c, d


def _smooth(t):
    t = min(1., max(0., t))
    return t * t * (3 - 2*t)


class _Scene:
    """Triangular pieces of the live window fly towards a shared focal point."""

    def __init__(self, w, h, seed=None):
        self.w, self.h, self.unit = w, h, w / 820
        self.white = (.5, (h + .5) / (h + 1))
        rng = Random(seed)
        rand = rng.uniform
        self.shards = []
        self.dust = []
        for triangle in _tiles(w, h, rng):
            x = sum(p[0] for p in triangle) / 3
            y = sum(p[1] for p in triangle) / 3
            face = [(a-x, b-y, a/w, b/(h+1)) for a, b in triangle]
            # Assembly propagates outwards from the voice list, with a slight
            # diagonal offset. Neighboring pieces land at different times.
            dx, dy = x / w - .43, y / h - .43
            ring = min(1., hypot(dx, dy) * 1.38)
            start = .095 * ring + rand(-.045, .085)
            end = min(.996, .48 + .44 * ring + rand(-.035, .09))
            spin = rand(-1.5, 1.5)
            tilt, axis = rand(.48, 1.54), rand(0, 2*pi)
            radius = rand(100, 340) * self.unit
            direction = rand(0, 2*pi)
            vx = radius * (.76 * cos(direction) + .78 * dx)
            vy = radius * (.76 * sin(direction) + .78 * dy)
            depth = rand(.5, 2.8)
            self.shards.append((depth, start, end, x, y, vx, vy, spin, tilt,
                                cos(axis), sin(axis), face, rand(.05, 1.0)))
            # Tiny glass splinters arrive just ahead of their larger neighbors.
            length = rand(.7, 2.5) ** 2 * self.unit
            self.dust.append((x, y, vx * 1.65, vy * 1.65, length, rand(-pi, pi),
                              rand(0., .14), end * rand(.86, 1.01), rng.randrange(5)))
        self.shards.sort(reverse=True)
        # A short strand of particles echoes the voice icon before dispersing.
        self.pulse = []
        for i in range(-23, 24):
            envelope = (1 - abs(i)/24) ** 1.65
            count = round((.46 + .54 * cos(.84*i)**2) * envelope * 12)
            for j in range(-count, count + 1):
                self.pulse.append((i, j, rand(-98, 98), rand(-90, 90), rand(.7, 1.)))

    def _wave(self, put, p):
        u, v = self.white
        fade = _smooth((p - .065) / .34)
        for i, j, vx, vy, weight in self.pulse:
            x = self.w*.5 + (i*7.8 + fade*vx)*self.unit
            y = self.h*.49 + (j*(5.4 + .75*sin(23*p + i*.65)) + vy*fade)*self.unit
            r = self.unit * (2.85 - abs(i)*.041) * (1 - .55*fade)
            a = (1.-fade) * weight * (1-(abs(i)/26)**3)
            color = (u, v, .19+.16*sin(.076*i), .48-.19*sin(.076*i), 1., a)
            top, bottom = (x, y-r) + color, (x, y+r) + color
            put(top + (x+r, y) + color + bottom + bottom + (x-r, y) + color + top)

    def frame(self, p):
        w, h, scale = self.w, self.h, self.unit
        vertices = array("f")
        put = vertices.extend
        u, v = self.white
        # A diffuse cool background becomes the same neutral gray as the window.
        fade = 1 - _smooth((p - .48) * 2.5)
        def corner(x, y, blue):
            return (x, y, u, v, .949-blue*.22*fade, .953-blue*.114*fade, .969+.03*fade, 1.)
        a, b = corner(0, 0, .76), corner(w, 0, .22)
        c, d = corner(w, h, 1.), corner(0, h, .44)
        put(a + b + c + a + c + d)
        # Subtle central glow behind the first joining pieces.
        if fade:
            center = (w*.45, h*.43, u, v, 1., 1., 1., .97*fade)
            edge = [(w*(.45+.62*cos(i*pi/16)), h*(.43+.76*sin(i*pi/16)),
                     u, v, .97, .99, 1., 0.) for i in range(33)]
            for x, y in zip(edge, edge[1:]):
                put(center + x + y)

        focal = w * .94
        for depth, start, end, x, y, vx, vy, spin, tilt, ax, ay, face, tint in self.shards:
            t = min(1., max(0., (p - start) / (end - start)))
            if t >= 1.:
                for fx, fy, uu, vv in face:
                    put((x+fx, y+fy, uu, vv, 1., 1., 1., 1.))
                continue
            flight = (1 - t) ** 2.45 * (1 + 1.45*t)
            curl = .84 * flight * t
            sx = x + vx * flight - vy * curl
            sy = y + vy * flight + vx * curl
            sn, cs = sin(spin * flight), cos(spin * flight)
            pitch = tilt * flight
            ct, st = cos(pitch), sin(pitch)
            # Rotate around a local in-plane axis, roll and project in perspective.
            tri = []
            for fx, fy, uu, vv in face:
                cross = fy * ax - fx * ay
                rx, ry = fx + ay*cross*(1-ct), fy - ax*cross*(1-ct)
                size = focal / (focal * (1 + depth * flight) - cross * st)
                tri.append((sx + (rx*cs - ry*sn) * size, sy + (rx*sn + ry*cs) * size, uu, vv))
            edge = min(1., flight * 8.)
            shadow = scale * (1.7 + 5*flight)
            for tx, ty, _, _ in tri:
                put((tx + .36*shadow, ty + shadow, u, v, .20, .36, .68, .095*edge))
            light = (1-ct) * .35 + min(1., flight*2.4)*.65
            alpha = .76 + .24 * _smooth(t * 2.05)
            for i, vert in enumerate(tri):
                shade = light * (.075 + tint**2*.71 + .085*i)
                put(vert + (1-shade, 1-(.42+.23*ax)*shade, 1-.05*shade, alpha))
            # White reflection masks details when a shard is edge-on.
            if flight > .015:
                glint = (.86-.65*tint) * _smooth((flight - .015) * 1.55)
                for i, (tx, ty, _, _) in enumerate(tri):
                    put((tx, ty, u, v, 1., 1., 1., glint * (1. if i == 0 else .62)))
            # A thin, tapered, reflective edge fades before touching its neighbor.
            if edge > .025:
                x0, y0 = tri[0][:2]
                x1, y1 = tri[1][:2]
                x2, y2 = tri[2][:2]
                strip = min(.24, scale * 1.6 / max(1., hypot(x2-x0, y2-y0)))
                put((x0, y0, u, v, 1., 1., 1., .92*edge))
                put((x1, y1, u, v, 1., 1., 1., .78*edge))
                put((x0+(x2-x0)*strip, y0+(y2-y0)*strip, u, v, 1., 1., 1., .35*edge))

        if p < .405:
            self._wave(put, p)
        colors = ((.08, .44, 1.), (.12, .69, 1.), (.42, .38, .99), (1., 1., 1.), (1., 1., 1.))
        for x, y, vx, vy, radius, phase, start, end, color in self.dust:
            if p >= end:
                continue
            t = max(0., (p-start) / (end-start))
            drift = (1.-t) ** 2
            bend = drift * t * 1.75
            x += vx*drift - vy*bend
            y += vy*drift + vx*bend
            alpha = .84 * (1 - _smooth((t-.33)/.67))
            size = radius * (.6 + .4*cos(phase + 5*t)**2) * (1-t*.6)
            sx, sy = size*cos(phase + 3*t), size*sin(phase + 3*t)
            rgba = colors[color] + (alpha,)
            put((x+sx, y+sy, u, v) + rgba)
            put((x-.62*sy-.6*sx, y+.62*sx-.6*sy, u, v) + rgba)
            put((x+.68*sy-sx, y-.68*sx-sy, u, v) + rgba)
        return vertices


class _Intro:
    def __init__(self, root):
        self.root = root
        self.surface = self.cover = self.scene = self.timer = None
        self.stage = None
        self.closed = False

    def start(self):
        r = self.root
        # Complete pending native child-window paints before PrintWindow.
        # update_idletasks alone can omit the action buttons on the first draw.
        r.update()
        w, h = r.winfo_width(), r.winfo_height()
        _check(r.winfo_viewable() and w > 128 and h > 96 and w*h <= _MAX_PIXELS)
        pixels = _window_pixels(r.winfo_id(), w, h)
        self.scene = _Scene(w, h)
        stage = self.stage = tk.Frame(r, borderwidth=0, highlightthickness=0)
        stage.place(x=0, y=0, width=w, height=h)
        stage.lower()
        cover = self.cover = tk.Frame(r, borderwidth=0, highlightthickness=0, bg="#eaf2ff")
        cover.place(x=0, y=0, relwidth=1, relheight=1)
        cover.lift()
        r.update_idletasks()
        self.surface = _Surface(stage.winfo_id(), w, h, pixels)
        cover.bind("<ButtonPress>", self.skip)
        cover.bind("<KeyPress>", self.skip)
        cover.bind("<Configure>", self._resize)
        cover.bind("<Unmap>", self.close)
        cover.bind("<Destroy>", self.close)
        cover.focus_set()
        self.render(0.)
        r.attributes("-alpha", 1.)
        self.started = perf_counter()
        self.timer = r.after(1, self._tick)

    def render(self, progress):
        self.surface.draw(self.scene.frame(progress))
        self.surface.present(self.cover.winfo_id())

    def _tick(self):
        self.timer = None
        if self.closed:
            return
        try:
            before = perf_counter()
            progress = (before - self.started) / DURATION
            if progress >= 1.:
                self.close()
                return
            self.render(progress)
            # The clock, not the frame count, determines total duration.
            cost = perf_counter() - before
            self.timer = self.root.after(max(1, round(1000 * (1/85 - cost))), self._tick)
        except Exception:
            self.close()

    def _resize(self, event):
        if self.scene and (event.width, event.height) != (self.scene.w, self.scene.h):
            self.close()

    def skip(self, event):
        self.close()
        # Never pass a dismissal click through to a game or config action.
        # Let F1 continue to the existing guide shortcut on the root window.
        if event.keysym != "F1":
            return "break"

    def close(self, event=None):
        if self.closed:
            return
        self.closed = True
        if self.timer is not None:
            self.root.after_cancel(self.timer)
            self.timer = None
        if self.surface is not None:
            self.surface.close()
            self.surface = None
        self.scene = None
        if self.stage is not None:
            self.stage.destroy()
            self.stage = None
        if self.cover is not None:
            if not event or event.type != tk.EventType.Destroy:
                self.cover.destroy()
            self.cover = None


def play(root, fallback):
    """Called by Tk once the native controls have received their first paint."""
    intro = _Intro(root)
    try:
        intro.start()
    except Exception:
        intro.close()
        fallback(root)


