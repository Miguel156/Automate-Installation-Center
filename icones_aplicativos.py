"""Extração e cache de ícones reais de instaladores/aplicativos no Windows."""
import ctypes
import hashlib
import os
import sys
from ctypes import wintypes
from pathlib import Path

try:
    from PIL import Image
except ImportError:  # pragma: no cover - o app trata a ausência do Pillow
    Image = None

AUTO_PREFIX = 'auto-'
SUPPORTED_ICON_SUFFIXES = ('.exe', '.msi')
_HANDLE = ctypes.c_void_p


def icon_source_for_item(item):
    """Escolhe o arquivo com o ícone mais representativo do item, na ordem de prioridade."""
    if not isinstance(item, dict):
        return None
    dest = str(item.get('dest', '') or '').strip()
    portable = str(item.get('portable', '') or '').strip()
    inner = str(item.get('inner', '') or '').strip()
    candidates = []
    if dest and portable:
        candidates.append(Path(dest) / portable)
    if dest and inner:
        candidates.append(Path(dest) / inner)
    source = str(item.get('source', '') or '').strip()
    if source:
        candidates.append(Path(source))
    for path in candidates:
        try:
            if path.suffix.lower() in SUPPORTED_ICON_SUFFIXES and path.is_file():
                return path
        except OSError:
            continue
    return None


def cache_path_for(source_path, cache_dir):
    """Nome estável por arquivo, tamanho e data de modificação."""
    path = Path(source_path)
    try:
        stat = path.stat()
        token = f'{path.resolve()}|{stat.st_size}|{stat.st_mtime_ns}'
    except OSError:
        token = str(path.resolve())
    digest = hashlib.sha256(token.encode('utf-8', errors='surrogatepass')).hexdigest()[:24]
    return Path(cache_dir) / f'{AUTO_PREFIX}{digest}.png'


class _ICONINFO(ctypes.Structure):
    _fields_ = [
        ('fIcon', wintypes.BOOL),
        ('xHotspot', wintypes.DWORD),
        ('yHotspot', wintypes.DWORD),
        ('hbmMask', _HANDLE),
        ('hbmColor', _HANDLE),
    ]


class _BITMAP(ctypes.Structure):
    _fields_ = [
        ('bmType', wintypes.LONG),
        ('bmWidth', wintypes.LONG),
        ('bmHeight', wintypes.LONG),
        ('bmWidthBytes', wintypes.LONG),
        ('bmPlanes', wintypes.WORD),
        ('bmBitsPixel', wintypes.WORD),
        ('bmBits', ctypes.c_void_p),
    ]


class _BITMAPINFOHEADER(ctypes.Structure):
    _fields_ = [
        ('biSize', wintypes.DWORD),
        ('biWidth', wintypes.LONG),
        ('biHeight', wintypes.LONG),
        ('biPlanes', wintypes.WORD),
        ('biBitCount', wintypes.WORD),
        ('biCompression', wintypes.DWORD),
        ('biSizeImage', wintypes.DWORD),
        ('biXPelsPerMeter', wintypes.LONG),
        ('biYPelsPerMeter', wintypes.LONG),
        ('biClrUsed', wintypes.DWORD),
        ('biClrImportant', wintypes.DWORD),
    ]


class _BITMAPINFO(ctypes.Structure):
    _fields_ = [('bmiHeader', _BITMAPINFOHEADER), ('bmiColors', wintypes.DWORD * 3)]


class _SHFILEINFOW(ctypes.Structure):
    _fields_ = [
        ('hIcon', _HANDLE),
        ('iIcon', ctypes.c_int),
        ('dwAttributes', wintypes.DWORD),
        ('szDisplayName', wintypes.WCHAR * 260),
        ('szTypeName', wintypes.WCHAR * 80),
    ]


def _load_win32():
    if sys.platform != 'win32':
        raise OSError('Extração de ícones disponível apenas no Windows.')
    user32 = ctypes.WinDLL('user32', use_last_error=True)
    gdi32 = ctypes.WinDLL('gdi32', use_last_error=True)
    shell32 = ctypes.WinDLL('shell32', use_last_error=True)
    shell32.SHGetFileInfoW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, ctypes.POINTER(_SHFILEINFOW), wintypes.UINT, wintypes.UINT]
    shell32.SHGetFileInfoW.restype = ctypes.c_void_p
    shell32.ExtractIconExW.argtypes = [wintypes.LPCWSTR, ctypes.c_int, ctypes.POINTER(_HANDLE), ctypes.POINTER(_HANDLE), wintypes.UINT]
    shell32.ExtractIconExW.restype = wintypes.UINT
    user32.GetIconInfo.argtypes = [_HANDLE, ctypes.POINTER(_ICONINFO)]
    user32.GetIconInfo.restype = wintypes.BOOL
    user32.DestroyIcon.argtypes = [_HANDLE]
    user32.DestroyIcon.restype = wintypes.BOOL
    user32.GetDC.argtypes = [wintypes.HWND]
    user32.GetDC.restype = _HANDLE
    user32.ReleaseDC.argtypes = [wintypes.HWND, _HANDLE]
    user32.ReleaseDC.restype = ctypes.c_int
    gdi32.CreateCompatibleDC.argtypes = [_HANDLE]
    gdi32.CreateCompatibleDC.restype = _HANDLE
    gdi32.DeleteDC.argtypes = [_HANDLE]
    gdi32.DeleteDC.restype = wintypes.BOOL
    gdi32.SelectObject.argtypes = [_HANDLE, _HANDLE]
    gdi32.SelectObject.restype = _HANDLE
    gdi32.DeleteObject.argtypes = [_HANDLE]
    gdi32.DeleteObject.restype = wintypes.BOOL
    gdi32.GetObjectW.argtypes = [_HANDLE, ctypes.c_int, ctypes.c_void_p]
    gdi32.GetObjectW.restype = ctypes.c_int
    gdi32.GetDIBits.argtypes = [_HANDLE, _HANDLE, wintypes.UINT, wintypes.UINT, ctypes.c_void_p, ctypes.POINTER(_BITMAPINFO), wintypes.UINT]
    gdi32.GetDIBits.restype = ctypes.c_int
    return user32, gdi32, shell32


def _dib_to_image(gdi32, hdc, hbitmap, width, height, bit_count):
    """Lê um HBITMAP em formato BGRA (32 bits) ou máscara (1 bit) para PIL."""
    memdc = gdi32.CreateCompatibleDC(hdc)
    if not memdc:
        raise OSError('CreateCompatibleDC falhou.')
    try:
        old = gdi32.SelectObject(memdc, hbitmap)
        try:
            bmi = _BITMAPINFO()
            bmi.bmiHeader.biSize = ctypes.sizeof(_BITMAPINFOHEADER)
            bmi.bmiHeader.biWidth = width
            bmi.bmiHeader.biHeight = -height
            bmi.bmiHeader.biPlanes = 1
            bmi.bmiHeader.biBitCount = bit_count
            bmi.bmiHeader.biCompression = 0
            if bit_count == 32:
                buffer = ctypes.create_string_buffer(width * height * 4)
                if not gdi32.GetDIBits(memdc, hbitmap, 0, height, buffer, ctypes.byref(bmi), 0):
                    raise OSError('GetDIBits de cor falhou.')
                return Image.frombuffer('RGBA', (width, height), bytes(buffer), 'raw', 'BGRA', 0, 1)
            row_bytes = ((width + 31) // 32) * 4
            buffer = ctypes.create_string_buffer(row_bytes * height)
            if not gdi32.GetDIBits(memdc, hbitmap, 0, height, buffer, ctypes.byref(bmi), 0):
                raise OSError('GetDIBits de máscara falhou.')
            raw = bytes(buffer)
            alpha = bytearray(width * height)
            for y in range(height):
                row = raw[y * row_bytes:(y + 1) * row_bytes]
                base = y * width
                for x in range(width):
                    bit = (row[x >> 3] >> (7 - (x & 7))) & 1
                    alpha[base + x] = 0 if bit else 255
            return Image.frombytes('L', (width, height), bytes(alpha))
        finally:
            if old:
                gdi32.SelectObject(memdc, old)
    finally:
        gdi32.DeleteDC(memdc)


def _hicon_to_image(user32, gdi32, hicon):
    if Image is None:
        raise OSError('Pillow não está disponível.')
    info = _ICONINFO()
    if not user32.GetIconInfo(hicon, ctypes.byref(info)):
        raise OSError('GetIconInfo falhou.')
    try:
        if not info.hbmColor:
            raise OSError('Ícone sem bitmap de cor.')
        bm = _BITMAP()
        if not gdi32.GetObjectW(info.hbmColor, ctypes.sizeof(_BITMAP), ctypes.byref(bm)):
            raise OSError('GetObject do bitmap falhou.')
        width, height = int(bm.bmWidth), int(bm.bmHeight)
        if width <= 0 or height <= 0 or width > 1024 or height > 1024:
            raise OSError('Dimensões do ícone inválidas.')
        hdc = user32.GetDC(None)
        if not hdc:
            raise OSError('GetDC falhou.')
        try:
            image = _dib_to_image(gdi32, hdc, info.hbmColor, width, height, 32)
            alpha_range = image.getchannel('A').getextrema()
            if alpha_range[1] == 0 and info.hbmMask:
                mask = _dib_to_image(gdi32, hdc, info.hbmMask, width, height, 1)
                image.putalpha(mask)
        finally:
            user32.ReleaseDC(None, hdc)
        return image
    finally:
        for handle in (info.hbmColor, info.hbmMask):
            if handle:
                gdi32.DeleteObject(handle)


def _load_icon_handle(user32, gdi32, shell32, path):
    if path.suffix.lower() == '.msi':
        # Para MSI, o ícone do Windows Installer é mais seguro que abrir o banco.
        file_info = _SHFILEINFOW()
        result = shell32.SHGetFileInfoW(str(path), 0, ctypes.byref(file_info), ctypes.sizeof(file_info), 0x100 | 0x10)
        if result and file_info.hIcon:
            try:
                return _hicon_to_image(user32, gdi32, file_info.hIcon)
            finally:
                user32.DestroyIcon(file_info.hIcon)
    shell_info = _SHFILEINFOW()
    result = shell32.SHGetFileInfoW(str(path), 0, ctypes.byref(shell_info), ctypes.sizeof(shell_info), 0x100)
    if result and shell_info.hIcon:
        try:
            return _hicon_to_image(user32, gdi32, shell_info.hIcon)
        except OSError:
            pass
        finally:
            user32.DestroyIcon(shell_info.hIcon)
    large = _HANDLE()
    small = _HANDLE()
    count = shell32.ExtractIconExW(str(path), 0, ctypes.byref(large), ctypes.byref(small), 1)
    try:
        if count:
            hicon = large.value or small.value
            if hicon:
                return _hicon_to_image(user32, gdi32, hicon)
    finally:
        for handle in (large.value, small.value):
            if handle:
                user32.DestroyIcon(handle)
    raise OSError('O arquivo não possui um ícone extraível.')


def extract_icon_to_png(source_path, target_path, size=64):
    """Extrai o ícone real do executável/MSI para PNG. Retorna True em caso de sucesso."""
    if Image is None or sys.platform != 'win32':
        return False
    source = Path(source_path)
    target = Path(target_path)
    if not source.is_file():
        return False
    try:
        user32, gdi32, shell32 = _load_win32()
        image = _load_icon_handle(user32, gdi32, shell32, source)
        image = image.convert('RGBA')
        image.thumbnail((max(16, int(size)), max(16, int(size))), Image.Resampling.LANCZOS)
        target.parent.mkdir(parents=True, exist_ok=True)
        tmp = target.with_suffix(target.suffix + '.tmp')
        image.save(tmp, format='PNG')
        tmp.replace(target)
        return True
    except (OSError, ValueError, AttributeError, ctypes.ArgumentError):
        try:
            if 'tmp' in locals() and tmp.exists():
                tmp.unlink()
        except OSError:
            pass
        return False


def icon_path_for_item(item, cache_dir, size=64):
    """Retorna o PNG em cache do ícone automático, extraindo na primeira utilização."""
    source = icon_source_for_item(item)
    if source is None:
        return None
    cache = cache_path_for(source, cache_dir)
    try:
        if cache.is_file() and cache.stat().st_size > 0:
            return cache
    except OSError:
        pass
    if extract_icon_to_png(source, cache, size=size):
        return cache
    return None
