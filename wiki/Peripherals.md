# Peripherals

Modul `saturn` obsahuje rozhraní pro snadnou práci se vstupními perifériemi a bzučákem na vývojové desce.

## Konfigurace pinů (`SaturnPins`)

Veškeré hardwarové piny jsou namapovány ve slovníku `SaturnPins`. Obsahuje definice pro LED diody, I2C sběrnice (`uSupA`, `uSupB`), konektory `Pmod1`–`Pmod3` a displejové signály.

## Slider (Posuvník)

Třída pro čtení analogové polohy posuvníku.

```python
from saturn import Slider, SaturnPins

slider = Slider(SaturnPins["Pmod3"]["Pin5"])
val = slider.read()  # Vrací int v rozsahu 0 až 65535
```

## DPad (Směrová tlačítka)

Třída pro obsluhu 4 směrových tlačítek (připojeno přes Pmod konektor).

```python
from saturn import DPad, SaturnPins

dpad = DPad(SaturnPins["Pmod1"])
up, down, left, right = dpad.read()  # Vrací n-tici bool hodnot (True = stisknuto)
```

## Joystick

Třída pro čtení dvou analogových os a jednoho digitálního spínače zabudovaného v páčce.

```python
from saturn import Joystick, SaturnPins

joystick = Joystick(SaturnPins["Pmod2"])
x_val, y_val, is_pressed = joystick.read()  # x, y v rozsahu 0-65535, is_pressed je bool
```

## Piezo (Bzučák)

Třída pro generování tónů přes PWM výstup s 50% střídou.

```python
from saturn import Piezo, SaturnPins

piezo = Piezo(SaturnPins["Pmod3"]["Pin1"], frequency=440)
piezo.play(duration=0.1, frequency=880)  # Přehraje tón po zadanou dobu (sekundy)
```

## Ukázka kódu pro celý blok

```python
import time
from saturn import Slider, Joystick, DPad, Piezo, SaturnPins

# Inicializace periférií z konkrétních Pmod portů a pinů
slider = Slider(SaturnPins["Pmod3"]["Pin5"])
joystick = Joystick(SaturnPins["Pmod2"])
d_pad = DPad(SaturnPins["Pmod1"])
piezo = Piezo(SaturnPins["Pmod3"]["Pin1"], frequency=440)

while True:
    xy_joy = joystick.read()
    slide_val = slider.read()
    btn_states = d_pad.read()

    # Zvuková odezva při stisku joysticku
    if xy_joy[2]:
        piezo.play(duration=0.01, frequency=880)

    print(f"Slider: {slide_val} | Joy X: {xy_joy[0]}, Y: {xy_joy[1]} | D-Pad: {btn_states}")
    time.sleep(0.1)
```
