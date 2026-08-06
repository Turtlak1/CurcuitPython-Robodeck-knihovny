# Dokumentace knihoven Saturn a Display

Tento repozitář obsahuje knihovny `saturn` a `display`, které jsou určeny pro vývoj aplikací na hardwaru Saturn s využitím displeje RoboDeck. Knihovny umožňují snadnou interakci s připojenými periferiemi a vizualizaci dat na displeji.

## Přehled knihoven

* **saturn**: Poskytuje rozhraní pro ovládání modulů připojených k desce Saturn (např. Pmod konektory). Zahrnuje podporu pro:
    * Joystick (analogové osy a tlačítko)
    * D-Pad (digitální vstupy)
    * Piezo bzučák
    * Posuvné potenciometry (Slider)
* **display**: Zajišťuje základní grafické operace a vykreslování textu na displej RoboDeck.

## Výkonnost a optimalizace

Omlouvám se za současnou pomalost knihovny `display`. Jsem si vědom toho, že rychlost vykreslování v současné implementaci není optimální a může způsobovat latenci při komplexnějších operacích.

Pokud máte zkušenosti s optimalizací kódu v CircuitPythonu nebo víte, jak zefektivnit komunikaci s displejem, budu velmi rád za vaši pomoc. Prosím, upravte kód a vytvořte pull request. Všechny návrhy na zlepšení výkonu jsou vítány.

## Instalace

1. Stáhněte si soubory `saturn.py` a `display.py`.
2. Zkopírujte tyto soubory do složky `lib` na vašem zařízení s CircuitPythonem.
3. V hlavním skriptu `code.py` poté můžete knihovny importovat:

```python
import saturn
import display
```