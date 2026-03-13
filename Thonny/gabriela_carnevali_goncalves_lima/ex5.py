from machine import Pin, PWM, ADC
from utime import sleep


red = PWM(Pin(18), freq=1000)
green = PWM(Pin(17), freq=1000)
blue = PWM(Pin(16), freq=1000)
pot = ADC(Pin(34))
botao = Pin(15, Pin.IN, Pin.PULL_DOWN)

modo = 0 

while True:
    if botao.value() == 1:
        modo += 1
        if modo > 2:
            modo = 0
        
        while botao.value() == 1:
            sleep(0.01)
    
    brilho = int(pot.read() / 4)
    
    if modo == 0:
        red.duty(brilho)
        green.duty(0)
        blue.duty(0)
    elif modo == 1:
        red.duty(0)
        green.duty(brilho)
        blue.duty(0)
    elif modo == 2:
        red.duty(0)
        green.duty(0)
        blue.duty(brilho)
    
    sleep(0.5)