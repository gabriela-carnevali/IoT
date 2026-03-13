from machine import Pin, PWM
from utime import sleep

led = PWM(Pin(16), freq=1000)
btn_sobe = Pin(17 Pin.IN, Pin.PULL_DOWN)
btn_desce = Pin(18 Pin.IN, Pin.PULL_DOWN)

brilho_atual = 0

while True:
    if btn_sobe.value() == 1:
        brilho_atual += 100
        if brilho_atual > 1023: brilho_atual = 1023
        sleep(0.2) 
        
    if btn_desce.value() == 1:
        brilho_atual -= 100 
        if brilho_atual < 0: brilho_atual = 0
        sleep(0.2)

    led.duty(brilho_atual)