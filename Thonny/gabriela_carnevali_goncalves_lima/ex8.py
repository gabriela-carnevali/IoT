from machine import Pin, PWM
from utime import sleep

led = PWM(Pin(16), freq=1000)
botao = Pin(17, Pin.IN, Pin.PULL_DOWN)
esta_ligado = False

while True:
    if botao.value() == 1:
        esta_ligado = not esta_ligado
        
        if esta_ligado:
            for i in range(0, 1024, 20):
                led.duty(i)
                sleep(0.1)
        else:
            for i in range(1023, -1, -20):
                led.duty(i)
                sleep(0.1)
        
        while botao.value() == 1: pass
    sleep(0.1)