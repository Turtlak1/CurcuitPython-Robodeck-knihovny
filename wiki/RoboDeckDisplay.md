# RoboDeckDisplay

Třída `RoboDeckDisplay` zajišťuje obsluhu displeje o rozlišení 64x64 pixelů. Pomocí bitbangu nad GPIO piny přenáší data z framebufferu do fyzického displeje.

## Inicializace

Při inicializaci lze nastavit výchozí jas (0 až 255) a rotaci obrazu (0 = 0°, 1 = 90°, 2 = 180°, 3 = 270°).

```python
from display import RoboDeckDisplay, FONT_5x7

# Inicializace displeje s rotací 90 stupňů
display = RoboDeckDisplay(brightness=127, rotation=1)
```

## Správa obrazovky

* `clear()` – Vynuluje framebuffer (nastaví na černou barvu).
* `fill(color)` – Zaplní celou plochu zadanou barvou ve formátu `(R, G, B)`.
* `update_screen()` – Odešle aktuální framebuffer na fyzický displej.

## Geometrické tvary

* `draw_pixel(x, y, color)` – Vykreslí pixel na daných souřadnicích se započtením jasu a rotace.
* `draw_rect(x, y, width, height, color, fill=False)` – Vykreslí obdélník (vyplněný nebo pouze obrys).
* `draw_circle(cx, cy, radius, color, fill=False)` – Vykreslí kruh pomocí [Bresenhamova algoritmu](https://www.geeksforgeeks.org/c/bresenhams-circle-drawing-algorithm/).

## Vykreslování textu

Metoda `draw_text` automaticky odstraňuje českou diakritiku (např. 'á' -> 'a', 'č' -> 'c') a podporuje odřádkování pomocí standardního `\n` nebo specifického `/n`.

```python
display.draw_text(
    text="Ahoj/nRoboDeck", 
    pos=(5, 5), 
    color=(0, 255, 0), 
    font=FONT_5x7, 
    spacing=1
)
```

K dispozici jsou vestavěné fonty:
* `FONT_5x7`
* `FONT_4x5`

## Zobrazování obrázků

Metody provádějí dekódování raw dat z paměti a pro optimalizaci automaticky volají `gc.collect()`.

* `pngToDisplay(pos, Osize, png_bytes, transparencyTolerance=64)` – Vykreslí PNG soubor.
* `bmpToDisplay(pos, Osize, bmp_bytes)` – Vykreslí 24bitový nekomprimovaný BMP obrázek.
* `imageToDisplay(pos, Osize, image_bytes)` – Rozpozná hlavičku (PNG/BMP) a použije příslušný dekodér.

## Ukázka kódu

```python
from display import RoboDeckDisplay, FONT_5x7

display = RoboDeckDisplay(rotation=1)
display.clear()

# Nakreslení červeného pixelu v rohu a textu
display.draw_pixel(0, 0, (255, 0, 0))
display.draw_text("ABCDEFGHI/n0123456789", pos=(5, 5), color=(0, 255, 0), font=FONT_5x7)

# Aktualizace displeje
display.update_screen()
```
