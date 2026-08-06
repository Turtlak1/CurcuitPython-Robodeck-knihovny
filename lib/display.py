import gc
import saturn
import digitalio
import time
import zlib

FONT_5x7 = {"size": (5, 7), "Font": {
    # Písmena (A-Z)
    'A': [0x7C, 0x12, 0x11, 0x12, 0x7C],
    'B': [0x7F, 0x49, 0x49, 0x49, 0x36],
    'C': [0x3E, 0x41, 0x41, 0x41, 0x22],
    'D': [0x7F, 0x41, 0x41, 0x22, 0x1C],
    'E': [0x7F, 0x49, 0x49, 0x49, 0x41],
    'F': [0x7F, 0x09, 0x09, 0x09, 0x01],
    'G': [0x3E, 0x41, 0x49, 0x49, 0x3A],
    'H': [0x7F, 0x08, 0x08, 0x08, 0x7F],
    'I': [0x00, 0x41, 0x7F, 0x41, 0x00],
    'J': [0x20, 0x40, 0x41, 0x3F, 0x01],
    'K': [0x7F, 0x08, 0x14, 0x22, 0x41],
    'L': [0x7F, 0x40, 0x40, 0x40, 0x40],
    'M': [0x7F, 0x02, 0x0C, 0x02, 0x7F],
    'N': [0x7F, 0x04, 0x08, 0x10, 0x7F],
    'O': [0x3E, 0x41, 0x41, 0x41, 0x3E],
    'P': [0x7F, 0x09, 0x09, 0x09, 0x06],
    'Q': [0x3E, 0x41, 0x51, 0x21, 0x5E],
    'R': [0x7F, 0x09, 0x19, 0x29, 0x46],
    'S': [0x46, 0x49, 0x49, 0x49, 0x31],
    'T': [0x01, 0x01, 0x7F, 0x01, 0x01],
    'U': [0x3F, 0x40, 0x40, 0x40, 0x3F],
    'V': [0x1F, 0x20, 0x40, 0x20, 0x1F],
    'W': [0x3F, 0x40, 0x38, 0x40, 0x3F],
    'X': [0x63, 0x14, 0x08, 0x14, 0x63],
    'Y': [0x07, 0x08, 0x70, 0x08, 0x07],
    'Z': [0x61, 0x51, 0x49, 0x45, 0x43],

    # Čísla (0-9)
    '0': [0x3E, 0x51, 0x49, 0x45, 0x3E],
    '1': [0x00, 0x42, 0x7F, 0x40, 0x00],
    '2': [0x42, 0x61, 0x51, 0x49, 0x46],
    '3': [0x21, 0x41, 0x45, 0x4B, 0x31],
    '4': [0x18, 0x14, 0x12, 0x7F, 0x10],
    '5': [0x27, 0x45, 0x45, 0x45, 0x39],
    '6': [0x3C, 0x4A, 0x49, 0x49, 0x30],
    '7': [0x01, 0x71, 0x09, 0x05, 0x03],
    '8': [0x36, 0x49, 0x49, 0x49, 0x36],
    '9': [0x06, 0x49, 0x49, 0x29, 0x1E],
    
    # Znaky
    ' ': [0x00, 0x00, 0x00, 0x00, 0x00],
    '.': [0x00, 0x60, 0x60, 0x00, 0x00],
    ',': [0x00, 0x50, 0x30, 0x00, 0x00],
    '!': [0x00, 0x00, 0x5F, 0x00, 0x00],
    '?': [0x02, 0x01, 0x51, 0x09, 0x06],
    '+': [0x08, 0x08, 0x3E, 0x08, 0x08],
    '-': [0x08, 0x08, 0x08, 0x08, 0x08],
    '=': [0x24, 0x24, 0x24, 0x24, 0x24],
    '°': [0x00, 0x00, 0x02, 0x05, 0x02],
    '/': [0x20, 0x10, 0x08, 0x04, 0x02],
    ':': [0x00, 0x36, 0x36, 0x00, 0x00],
}}
FONT_4x5 = {"size": (4, 5), "Font": {
    # Písmena (A-Z)
    'A': [0x1E, 0x05, 0x05, 0x1E],
    'B': [0x1F, 0x15, 0x15, 0x0A],
    'C': [0x0E, 0x11, 0x11, 0x11],
    'D': [0x1F, 0x11, 0x11, 0x0E],
    'E': [0x1F, 0x15, 0x15, 0x11],
    'F': [0x1F, 0x05, 0x05, 0x01],
    'G': [0x0E, 0x11, 0x15, 0x0D],
    'H': [0x1F, 0x04, 0x04, 0x1F],
    'I': [0x11, 0x1F, 0x11, 0x00],
    'J': [0x08, 0x10, 0x11, 0x0F],
    'K': [0x1F, 0x04, 0x0A, 0x11],
    'L': [0x1F, 0x10, 0x10, 0x10],
    'M': [0x1F, 0x02, 0x02, 0x1F],
    'N': [0x1F, 0x02, 0x04, 0x1F],
    'O': [0x0E, 0x11, 0x11, 0x0E],
    'P': [0x1F, 0x05, 0x05, 0x02],
    'Q': [0x0E, 0x11, 0x19, 0x16],
    'R': [0x1F, 0x05, 0x0D, 0x12],
    'S': [0x12, 0x15, 0x15, 0x09],
    'T': [0x01, 0x1F, 0x01, 0x01],
    'U': [0x0F, 0x10, 0x10, 0x0F],
    'V': [0x07, 0x18, 0x18, 0x07],
    'W': [0x1F, 0x08, 0x08, 0x1F],
    'X': [0x11, 0x0A, 0x0A, 0x11],
    'Y': [0x03, 0x1C, 0x1C, 0x03],
    'Z': [0x11, 0x19, 0x15, 0x13],

    # Čísla (0-9)
    '0': [0x0E, 0x11, 0x11, 0x0E],
    '1': [0x00, 0x12, 0x1F, 0x10],
    '2': [0x12, 0x19, 0x15, 0x12],
    '3': [0x11, 0x15, 0x15, 0x0A],
    '4': [0x06, 0x04, 0x1F, 0x04],
    '5': [0x17, 0x15, 0x15, 0x09],
    '6': [0x0E, 0x15, 0x15, 0x08],
    '7': [0x01, 0x19, 0x05, 0x03],
    '8': [0x0A, 0x15, 0x15, 0x0A],
    '9': [0x02, 0x15, 0x15, 0x0E],
    
    # Znaky
    ' ': [0x00, 0x00, 0x00, 0x00],
    '.': [0x00, 0x10, 0x00, 0x00],
    ',': [0x00, 0x18, 0x08, 0x00],
    '!': [0x00, 0x17, 0x17, 0x00],
    '?': [0x02, 0x15, 0x01, 0x00],
    '+': [0x04, 0x0E, 0x04, 0x00],
    '-': [0x04, 0x04, 0x04, 0x00],
    '=': [0x0A, 0x0A, 0x0A, 0x00],
    '°': [0x00, 0x02, 0x03, 0x02],
    '/': [0x10, 0x08, 0x04, 0x02],
    ':': [0x0A, 0x00, 0x00, 0x00],
    '%': [0x19, 0x0C, 0x06, 0x13],
    '>': [0x00, 0x11, 0x0A, 0x04]
}}


class RoboDeckDisplay:
    def __init__(self, brightness=127, rotation=0):
        self.width = 64
        self.height = 64
        self.rotation = rotation % 4
        self.framebuffer = bytearray(self.width * self.height * 3)
        self.brightness = max(0, min(brightness, 255))
        
        # Power pins
        self._pwr_led = self._setup_pin(saturn.SaturnPins["ILED"], True)
        self._pwr_conn = self._setup_pin(saturn.SaturnPins["ILEDConnector"], True)
        time.sleep(0.1)
        
        # Control pins
        self.cs = self._setup_pin(saturn.SaturnPins["Display"]["CS"], True)
        self.ck = self._setup_pin(saturn.SaturnPins["Display"]["CK"], False)
        
        # Data pins (4-bit parallel)
        self.d0 = self._setup_pin(saturn.SaturnPins["Display"]["D0"], False)
        self.d1 = self._setup_pin(saturn.SaturnPins["Display"]["D1"], False)
        self.d2 = self._setup_pin(saturn.SaturnPins["Display"]["D2"], False)
        self.d3 = self._setup_pin(saturn.SaturnPins["Display"]["D3"], False)
        
        # Display buffers
        self.sync_buffer = bytearray([
            0x92, 0xac, 0xca, 0x3b, 0xbf, 0x41, 0x3d, 0x39, 
            0x4a, 0xa7, 0x01, 0xae, 0x5d, 0x15, 0x70, 0xfb, 
            0x81, 0xf6, 0x6d, 0x2f, 0x31, 0x49, 0xa3, 0x0f, 
            0xbf, 0x77, 0x56, 0xd7, 0xf9, 0x26, 0xb6, 0x4e
        ])
        self.modeset_buffer = bytearray([
            0xfb, 0x00, 0x09, brightness, 0x40, 0x00, 0x00, 0x00
        ])
 
    def _setup_pin(self, pin_id, initial_value):
        pin = digitalio.DigitalInOut(pin_id)
        pin.direction = digitalio.Direction.OUTPUT
        pin.value = initial_value
        return pin
 
    def _write_qspi_lsb_fast(self, data):
        """
        ULTRA-OPTIMIZED GPIO bitbang
        Key optimizations:
        1. Local variable caching (avoids attribute lookup)
        2. Direct bit operations
        3. No function calls in inner loop
        """
        # Cache all pin references locally to avoid self.xxx lookups
        d0, d1, d2, d3, ck = self.d0, self.d1, self.d2, self.d3, self.ck
        
        # Pre-compute masks to avoid repeated bit operations
        for b in data:
            # First nibble (bits 0-3)
            d0.value = (b & 0x01) != 0
            d1.value = (b & 0x02) != 0
            d2.value = (b & 0x04) != 0
            d3.value = (b & 0x08) != 0
            ck.value = True
            ck.value = False
            
            # Second nibble (bits 4-7)
            d0.value = (b & 0x10) != 0
            d1.value = (b & 0x20) != 0
            d2.value = (b & 0x40) != 0
            d3.value = (b & 0x80) != 0
            ck.value = True
            ck.value = False
 
    def update_screen(self):
        """Send framebuffer to display"""
        self.cs.value = False
        self._write_qspi_lsb_fast(self.sync_buffer)
        self._write_qspi_lsb_fast(self.modeset_buffer)
        self._write_qspi_lsb_fast(self.framebuffer)
        self.cs.value = True
 
    def draw_pixel(self, x: int, y: int, color: tuple):
        """Draw pixel with rotation and brightness"""
        if not (0 <= x < self.width and 0 <= y < self.height):
            return
 
        # Apply brightness
        r = (color[0] * self.brightness) // 255
        g = (color[1] * self.brightness) // 255
        b = (color[2] * self.brightness) // 255
 
        w = self.width
        h = self.height
 
        # Apply rotation
        if self.rotation == 1:       # 90°
            rx = h - 1 - y
            ry = x
        elif self.rotation == 2:     # 180°
            rx = w - 1 - x
            ry = h - 1 - y
        elif self.rotation == 3:     # 270°
            rx = y
            ry = w - 1 - x
        else:                        # 0° (no rotation)
            rx = x
            ry = y
 
        idx = (rx + ry * w) * 3
        self.framebuffer[idx] = r
        self.framebuffer[idx+1] = g
        self.framebuffer[idx+2] = b
 
    def fill(self, color: tuple):
        """Fill screen with color - memory efficient"""
        r = (color[0] * self.brightness) // 255
        g = (color[1] * self.brightness) // 255
        b = (color[2] * self.brightness) // 255
        
        # Fill in chunks to minimize memory usage
        for i in range(0, len(self.framebuffer), 3):
            self.framebuffer[i] = r
            self.framebuffer[i+1] = g
            self.framebuffer[i+2] = b
 
    def clear(self):
        """Clear to black - memory efficient"""
        # Don't allocate large bytes object - fill in place
        for i in range(len(self.framebuffer)):
            self.framebuffer[i] = 0
 
    def draw_rect(self, x: int, y: int, width: int, height: int, color: tuple, fill=False):
        """Draw rectangle"""
        if fill:
            for dy in range(height):
                for dx in range(width):
                    self.draw_pixel(x + dx, y + dy, color)
        else:
            for dx in range(width):
                self.draw_pixel(x + dx, y, color)
                self.draw_pixel(x + dx, y + height - 1, color)
            for dy in range(height):
                self.draw_pixel(x, y + dy, color)
                self.draw_pixel(x + width - 1, y + dy, color)
 
    def draw_circle(self, cx: int, cy: int, radius: int, color: tuple, fill=False):
        """Draw circle using Bresenham"""
        x = radius
        y = 0
        err = 0
 
        while x >= y:
            if fill:
                self._draw_filled_circle_line(cx, cy, x, y, color)
            else:
                self.draw_pixel(cx + x, cy + y, color)
                self.draw_pixel(cx - x, cy + y, color)
                self.draw_pixel(cx + x, cy - y, color)
                self.draw_pixel(cx - x, cy - y, color)
                self.draw_pixel(cx + y, cy + x, color)
                self.draw_pixel(cx - y, cy + x, color)
                self.draw_pixel(cx + y, cy - x, color)
                self.draw_pixel(cx - y, cy - x, color)
 
            err += 2 * y + 1
            y += 1
            if 2 * err - 2 * x + 1 > 0:
                x -= 1
                err += 1 - 2 * x
 
    def _draw_filled_circle_line(self, cx: int, cy: int, x: int, y: int, color: tuple):
        for px in range(cx - x, cx + x + 1):
            self.draw_pixel(px, cy + y, color)
            self.draw_pixel(px, cy - y, color)
 
    def _czech_to_ascii(self, text: str) -> str:
        """Convert Czech diacritics to ASCII equivalents"""
        czech_map = {
            'á': 'a', 'Á': 'A',
            'č': 'c', 'Č': 'C',
            'ď': 'd', 'Ď': 'D',
            'é': 'e', 'É': 'E',
            'ě': 'e', 'Ě': 'E',
            'í': 'i', 'Í': 'I',
            'ň': 'n', 'Ň': 'N',
            'ó': 'o', 'Ó': 'O',
            'ř': 'r', 'Ř': 'R',
            'š': 's', 'Š': 'S',
            'ť': 't', 'Ť': 'T',
            'ú': 'u', 'Ú': 'U',
            'ů': 'u', 'Ů': 'U',
            'ý': 'y', 'Ý': 'Y',
            'ž': 'z', 'Ž': 'Z',
        }
        result = ""
        for char in text:
            result += czech_map.get(char, char)
        return result
 
    def draw_text(self, text: str, pos: tuple, color: tuple, font=FONT_5x7, spacing=1, linespacing=1, max_width=64):
        """Draw text with wrapping and Czech character support"""
        # Convert Czech chars to ASCII
        text = self._czech_to_ascii(text)
        
        if max_width is None:
            max_width = self.width - pos[0]
        
        font_data = font["Font"]
        char_width_base, char_height = font["size"]
        char_width = char_width_base + spacing
        
        cursor_x = pos[0]
        cursor_y = pos[1]
        
        i = 0
        while i < len(text):
            char = text[i]
            
            # Handle explicit /n line breaks (Czech notation)
            if char == '/' and i + 1 < len(text) and text[i + 1].upper() == 'N':
                cursor_x = pos[0]
                cursor_y += char_height + linespacing
                i += 2  # Skip both / and n
                continue
            
            # Handle standard \n
            if char == '\n':
                cursor_x = pos[0]
                cursor_y += char_height + linespacing
                i += 1
                continue
            
            # Auto wrap if text exceeds max width
            if cursor_x + char_width > pos[0] + max_width +1 and cursor_x != pos[0]:
                cursor_x = pos[0]
                cursor_y += char_height + linespacing
            
            char_upper = char.upper()
            if char_upper in font_data:
                char_bitmap = font_data[char_upper]
                
                for col_idx, col_data in enumerate(char_bitmap):
                    for bit in range(char_height):
                        if col_data & (1 << bit):
                            self.draw_pixel(cursor_x + col_idx, cursor_y + bit, color)
                if char in [' ', ':']:
                    cursor_x += 3  # No extra spacing for space
                else:
                    cursor_x += char_width
            
            i += 1
 
    def pngToDisplay(self, pos: tuple, Osize: tuple, png_bytes: bytes, transparencyTolerance=64):
        """Decode and display PNG"""
        gc.collect()
        
        if not png_bytes or len(png_bytes) < 33:
            return
 
        try:
            if png_bytes[:8] != b'\x89PNG\r\n\x1a\n':
                return
 
            width = int.from_bytes(png_bytes[16:20], 'big')
            height = int.from_bytes(png_bytes[20:24], 'big')
            bit_depth = png_bytes[24]
            color_type = png_bytes[25]
 
            palette = None
            raw_data = b''
 
            idx = 33
            while idx < len(png_bytes) - 4:
                chunk_len = int.from_bytes(png_bytes[idx:idx+4], 'big')
                chunk_type = png_bytes[idx+4:idx+8]
                
                if chunk_type == b'PLTE':
                    palette = png_bytes[idx+8:idx+8+chunk_len]
                elif chunk_type == b'IDAT':
                    raw_data += png_bytes[idx+8:idx+8+chunk_len]
                elif chunk_type == b'IEND':
                    break
                    
                idx += 12 + chunk_len
 
            if raw_data:
                raw_data = zlib.decompress(raw_data)
 
            if color_type == 0:
                bpp = 1
            elif color_type == 2:
                bpp = 3
            elif color_type == 3:
                bpp = 1
            elif color_type == 4:
                bpp = 2
            elif color_type == 6:
                bpp = 4
            else:
                return
 
            if color_type == 3 and bit_depth < 8:
                scanline_len = (width * bit_depth + 7) // 8
            else:
                scanline_len = width * bpp
 
            pixels = bytearray(width * height * 3)
            raw_idx = 0
            prev_row = bytearray(scanline_len)
 
            for y in range(height):
                if raw_idx >= len(raw_data):
                    break
 
                filter_type = raw_data[raw_idx]
                raw_idx += 1
 
                if raw_idx + scanline_len > len(raw_data):
                    break
 
                curr_row = bytearray(raw_data[raw_idx:raw_idx + scanline_len])
                raw_idx += scanline_len
 
                if filter_type == 1:
                    for i in range(bpp, scanline_len):
                        curr_row[i] = (curr_row[i] + curr_row[i - bpp]) & 0xFF
                elif filter_type == 2:
                    for i in range(scanline_len):
                        curr_row[i] = (curr_row[i] + prev_row[i]) & 0xFF
                elif filter_type == 3:
                    for i in range(scanline_len):
                        left = curr_row[i - bpp] if i >= bpp else 0
                        up = prev_row[i]
                        curr_row[i] = (curr_row[i] + ((left + up) // 2)) & 0xFF
                elif filter_type == 4:
                    for i in range(scanline_len):
                        left = curr_row[i - bpp] if i >= bpp else 0
                        up = prev_row[i]
                        upleft = prev_row[i - bpp] if i >= bpp else 0
                        p = left + up - upleft
                        pa = abs(p - left)
                        pb = abs(p - up)
                        pc = abs(p - upleft)
                        if pa <= pb and pa <= pc:
                            pred = left
                        elif pb <= pc:
                            pred = up
                        else:
                            pred = upleft
                        curr_row[i] = (curr_row[i] + pred) & 0xFF
 
                for x in range(width):
                    if color_type == 0:
                        gray = curr_row[x]
                        pixels[(y * width + x) * 3] = gray
                        pixels[(y * width + x) * 3 + 1] = gray
                        pixels[(y * width + x) * 3 + 2] = gray
                    elif color_type == 2:
                        r = curr_row[x * 3]
                        g = curr_row[x * 3 + 1]
                        b = curr_row[x * 3 + 2]
                        pixels[(y * width + x) * 3] = r
                        pixels[(y * width + x) * 3 + 1] = g
                        pixels[(y * width + x) * 3 + 2] = b
                    elif color_type == 3:
                        if bit_depth == 1:
                            idx = (curr_row[x // 8] >> (7 - (x % 8))) & 1
                        else:
                            idx = curr_row[x]
                        if palette and idx * 3 + 2 < len(palette):
                            r = palette[idx * 3]
                            g = palette[idx * 3 + 1]
                            b = palette[idx * 3 + 2]
                        else:
                            r = g = b = 0 if idx == 0 else 255
                        pixels[(y * width + x) * 3] = r
                        pixels[(y * width + x) * 3 + 1] = g
                        pixels[(y * width + x) * 3 + 2] = b
                    elif color_type == 6:
                        r = curr_row[x * 4]
                        g = curr_row[x * 4 + 1]
                        b = curr_row[x * 4 + 2]
                        a = curr_row[x * 4 + 3]
                        if a >= transparencyTolerance:
                            pixels[(y * width + x) * 3] = r
                            pixels[(y * width + x) * 3 + 1] = g
                            pixels[(y * width + x) * 3 + 2] = b
                        else:
                            pixels[(y * width + x) * 3] = 0
                            pixels[(y * width + x) * 3 + 1] = 0
                            pixels[(y * width + x) * 3 + 2] = 0
 
                prev_row[:] = curr_row
 
            start_x, start_y = pos
            dst_w, dst_h = Osize
 
            for dy in range(dst_h):
                src_y = (dy * height) // dst_h if dst_h else 0
                if src_y >= height:
                    src_y = height - 1
 
                for dx in range(dst_w):
                    src_x = (dx * width) // dst_w if dst_w else 0
                    if src_x >= width:
                        src_x = width - 1
 
                    src_idx = (src_y * width + src_x) * 3
                    r = pixels[src_idx]
                    g = pixels[src_idx + 1]
                    b = pixels[src_idx + 2]
                    self.draw_pixel(start_x + dx, start_y + dy, (r, g, b))
 
        except Exception as e:
            print(f"PNG error: {e}")
 
        gc.collect()
 
    def bmpToDisplay(self, pos: tuple, Osize: tuple, bmp_bytes: bytes):
        gc.collect()
 
        if not bmp_bytes or len(bmp_bytes) < 54:
            return
 
        try:
            if bmp_bytes[:2] != b'BM':
                return
 
            offset = int.from_bytes(bmp_bytes[10:14], 'little')
            width = int.from_bytes(bmp_bytes[18:22], 'little')
            height_signed = int.from_bytes(bmp_bytes[22:26], 'little')
            bits_per_pixel = int.from_bytes(bmp_bytes[28:30], 'little')
 
            height = abs(height_signed)
            if width <= 0 or height <= 0 or bits_per_pixel != 24:
                return
 
            row_stride = ((width * 24 + 31) // 32) * 4
            start_x, start_y = pos
            dst_w, dst_h = Osize
 
            for dy in range(dst_h):
                src_y = (dy * height) // dst_h if dst_h else 0
                if src_y >= height:
                    src_y = height - 1
                    
                if height_signed > 0:
                    row_idx = height - 1 - src_y
                else:
                    row_idx = src_y
                    
                row_start = offset + row_idx * row_stride
 
                for dx in range(dst_w):
                    src_x = (dx * width) // dst_w if dst_w else 0
                    if src_x >= width:
                        src_x = width - 1
                        
                    byte_idx = row_start + src_x * 3
                    if byte_idx + 2 < len(bmp_bytes):
                        b = bmp_bytes[byte_idx]
                        g = bmp_bytes[byte_idx + 1]
                        r = bmp_bytes[byte_idx + 2]
                        self.draw_pixel(start_x + dx, start_y + dy, (r, g, b))
 
        except Exception as e:
            print(f"BMP error: {e}")
 
        gc.collect()
 
    def imageToDisplay(self, pos: tuple, Osize: tuple, image_bytes: bytes):
        if not image_bytes:
            return
 
        if image_bytes[:8] == b'\x89PNG\r\n\x1a\n':
            self.pngToDisplay(pos, Osize, image_bytes)
        elif image_bytes[:2] == b'BM':
            self.bmpToDisplay(pos, Osize, image_bytes)

# ==========================================
# PŘÍKLAD POUŽITÍ
# ==========================================
def example():
    # Inicializace s rotací např. 90 stupňů (1)
    display = RoboDeckDisplay(rotation=1)
    
    display.clear()
    
    # Nakreslíme text a rohové pixely – díky rotaci se vykreslí správně na otočené ploše
    display.draw_pixel(x=0, y=0, color=(255, 0, 0))     # Měl by být v jiném rohu dle rotace
    display.draw_text("ABCDEFGHI/nJKLMNOPQR/nSTUVWXYZ/n/n0123456789/n .,!?+-=", (5, 5), color=(0, 255, 0), font=FONT_5x7, spacing=1)
    
    display.update_screen()