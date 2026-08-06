import saturn
import display

# Initialize hardware components and peripherals based on Saturn libraries[cite: 1]
joystick = saturn.Joystick(saturn.SaturnPins["Pmod2"])
d_pad = saturn.DPad(saturn.SaturnPins["Pmod1"])
piezo = saturn.Piezo(saturn.SaturnPins["Pmod3"]["Pin1"], frequency=440)
disp = display.RoboDeckDisplay(rotation=1)

while True:
    # Read analog values and button state from the joystick[cite: 1]
    xy_joy = joystick.read()
    x_val = xy_joy[0]
    y_val = xy_joy[1]
    is_pressed = xy_joy[2]

    # Read digital states of the D-pad[cite: 1]
    btn_states = d_pad.read()
    u_txt = "U" if btn_states[0] else "."
    d_txt = "D" if btn_states[1] else "."
    r_txt = "R" if btn_states[2] else "."
    l_txt = "L" if btn_states[3] else "."

    # Play audio tone if the joystick button is actively pressed[cite: 1]
    if is_pressed:
        piezo.play(duration=0.01, frequency=880)

    # Map raw joystick range (0 to 65535) to 64x64 display coordinates
    dot_y = int(x_val * 63 / 65535)
    dot_x = int(y_val * 63 / 65535)

    # Clear and update the 64x64 screen layout[cite: 1]
    disp.clear()

    # Draw joystick relative position indicator dot
    disp.draw_pixel(x=dot_x, y=dot_y, color=(0, 255, 0))

    # Render D-pad status text
    dpad_str = f"DPAD:{u_txt}{d_txt}{l_txt}{r_txt}"
    disp.draw_text(dpad_str, (2, 2), color=(255, 255, 255), font=display.FONT_4x5, spacing=1)

    # Render joystick push button status text
    btn_str = "BTN:ON" if is_pressed else "BTN:--"
    disp.draw_text(btn_str, (2, 54), color=(255, 0, 0), font=display.FONT_4x5, spacing=1)

    disp.update_screen()