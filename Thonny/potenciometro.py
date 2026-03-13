from machine import Pin, ADC
from utime import sleep

potenciometro = ADC(28)

while True:
    valor = potenciometro.read_u16()  """ potenciometro """
    print(valor)
    sleep(0.3)
    
