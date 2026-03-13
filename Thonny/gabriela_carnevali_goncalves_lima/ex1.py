from machine import Pin
from utime import sleep

led = Pin(16, Pin.OUT)
botao = Pin(17, Pin.IN, Pin.PULL_DOWN)

while True:
    if botao.value() == 1:
        led.value(1)
    else:
        led.value(0)
    time.sleep(0.5) 