from pynput import keyboard
from pynput.keyboard import Controller
import threading
import time

tecla_ativar = keyboard.Key.f6  # tecla que ativa/desativa
rodando = False
keyboard_controller = Controller()

def clicar():
    global rodando
    while True:
        if rodando:
            keyboard_controller.press('f')
            keyboard_controller.release('f')
            print("Tecla 'f' pressionada")
            time.sleep(16.6)  # espera 12 segundos após cada pressionamento
        else:
            time.sleep(0.1)

def on_press(key):
    global rodando
    if key == tecla_ativar:
        rodando = not rodando
        print(f"Rodando: {rodando}")

# thread separada pro loop de clique
threading.Thread(target=clicar, daemon=True).start()

# listener do teclado
with keyboard.Listener(on_press=on_press) as listener:
    listener.join()