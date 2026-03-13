from machine import Pin, ADC, PWM
from utime import sleep

potenciometro = ADC(28)
led = PWM(Pin(15))
led.freq(1000)

led.duty_u16(0)

while True:
    valor = potenciometro.read_u16() 
    print(valor)
    led.duty_u16(valor)
    sleep(0.3)
    
