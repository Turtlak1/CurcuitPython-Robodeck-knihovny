import board
import digitalio
import analogio
import time
import pwmio

SaturnPins = {
    "ILED": board.GPIO48,
    "ILEDConnector": board.GPIO46,
    "BootBtn": board.GPIO0,
    "uSupA": {
        "SDA": board.GPIO18,
        "SCL": board.GPIO17,
    },
    "uSupB": {
        "SDA": board.GPIO14,
        "SCL": board.GPIO21
    },
    "Pmod1": {
        "Pin1": board.GPIO4,
        "Pin2": board.GPIO5,
        "Pin3": board.GPIO15,
        "Pin4": board.GPIO16,
    },
    "Pmod2": {
        "Pin1": board.GPIO2,
        "Pin2": board.GPIO10,
        "Pin3": board.GPIO42,
        "Pin4": board.GPIO40,
    },
    "Pmod3": {
        "Pin1": board.GPIO6,
        "Pin2": board.GPIO8,
        "Pin3": board.GPIO47,
        "Pin4": board.GPIO12,
        "Pin5": board.GPIO7,
        "Pin6": board.GPIO9,
        "Pin7": board.GPIO11,
        "Pin8": board.GPIO13,
    },
    "Display": {
        "D0": board.GPIO38,
        "D1": board.GPIO39,
        "D2": board.GPIO41,
        "D3": board.GPIO45,
        "CS": board.GPIO1,
        "CK": board.GPIO3,
    }
}

class Slider:
    def __init__(self, pin: int):
        self.slider = analogio.AnalogIn(pin)

    def read(self) -> int:
        """
        Čtení hodnoty slideru.

        Returns:
            int: Vrací hodnotu slideru (0 až 65535).
        """
        return self.slider.value

class DPad:
    def __init__(self, pmod: dict[str, int]):
        self.btn_left = digitalio.DigitalInOut(pmod["Pin4"])
        self.btn_left.direction = digitalio.Direction.INPUT
        self.btn_left.pull = digitalio.Pull.UP

        self.btn_up = digitalio.DigitalInOut(pmod["Pin3"])
        self.btn_up.direction = digitalio.Direction.INPUT
        self.btn_up.pull = digitalio.Pull.UP

        self.btn_down = digitalio.DigitalInOut(pmod["Pin2"])
        self.btn_down.direction = digitalio.Direction.INPUT
        self.btn_down.pull = digitalio.Pull.UP

        self.btn_right = digitalio.DigitalInOut(pmod["Pin1"])
        self.btn_right.direction = digitalio.Direction.INPUT
        self.btn_right.pull = digitalio.Pull.UP

    def read(self) -> tuple:
        """
        Čtení stavů tlačítek D-padu.

        Returns:
            tuple: Vrací Tuple obsahující stavy tlačítek (nahoru, dolů, vlevo, vpravo).
        """
        return (
            not self.btn_up.value,
            not self.btn_down.value,
            not self.btn_left.value,
            not self.btn_right.value
        )

class Joystick:
    def __init__(self, pmod: dict[str, int]):
        self.x = analogio.AnalogIn(pmod["Pin1"])
        self.y = analogio.AnalogIn(pmod["Pin2"])
        self.btn = digitalio.DigitalInOut(pmod["Pin4"])
        self.btn.direction = digitalio.Direction.INPUT
        self.btn.pull = digitalio.Pull.UP

    def read(self) -> tuple:
        """
        Čtení hodnot joysticku.

        Returns:
            tuple: Vrací Tuple obsahující hodnoty X, Y a stav tlačítka (True = stisknuto, False = volno).
        """
        return (self.x.value, self.y.value, not self.btn.value)

class Piezo:
    def __init__(self, pin: int, frequency: int = 440):
        """
        Inicializace pizo reproduktoru.

        Args:
            pin (int): Číslo pinu pro pizo reproduktor
            frequency (int): Frekvence tónu (výchozí je 440 Hz)
        """
        self.buzzer = pwmio.PWMOut(pin, duty_cycle=0, frequency=frequency, variable_frequency=True)

    def play(self, duration: float = 0.1, frequency: int = 440):
        """
        Přehrání tónu po zadanou dobu.

        Args:
            duration (float): Doba přehrávání tónu v sekundách (výchozí je 0.1 s)
            frequency (int): Frekvence tónu (výchozí je 440 Hz)
        """
        self.buzzer.frequency = frequency  # Nastavení frekvence na zadanou hodnotu
        self.buzzer.duty_cycle = round(32768)  # 50% duty cycle
        time.sleep(duration)
        self.buzzer.duty_cycle = 0

# ==========================================
# PŘÍKLAD POUŽITÍ
# ==========================================
def example():
    # Inicializace slideru
    slider = Slider(SaturnPins["Pmod3"]["Pin5"])
    joystick = Joystick(SaturnPins["Pmod2"])
    d_pad = DPad(SaturnPins["Pmod1"])
    piezo = Piezo(SaturnPins["Pmod3"]["Pin1"], frequency=440)

    while True:
        # Čtení analogových hodnot (0 až 65535)
        # V klidovém stavu by páčka měla ukazovat hodnoty kolem středu (cca 30000 až 35000)
        xy_joy = joystick.read()
        x_val = xy_joy[0]
        y_val = xy_joy[1]
        slide_val = slider.read()
        
        # Čtení digitálních stavů D-padu
        btn_states = d_pad.read()
        l_txt = "L" if btn_states[3] else "."
        u_txt = "U" if btn_states[0] else "."
        d_txt = "D" if btn_states[1] else "."
        r_txt = "R" if btn_states[2] else "."

        if joystick.read()[2]:  # Stisk tlačítka joysticku
            piezo.play(duration=0.01, frequency=880)  # Přehrání tónu při stisku tlačítka joysticku
        
        # Čtení tlačítek joysticku
        j_btn_txt = "STISK" if joystick.read()[2] else "---"

        # Formátovaný výpis do sériového monitoru
        print(f"Slider: {slide_val:5d} | Joy X: {x_val:5d}, Y: {y_val:5d} [{j_btn_txt}] | D-Pad: {l_txt}{u_txt}{d_txt}{r_txt}")
        
        time.sleep(0.1)