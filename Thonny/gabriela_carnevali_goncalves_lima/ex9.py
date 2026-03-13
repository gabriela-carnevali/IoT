from machine import Pin, PWM, ADC

red = PWM(Pin(17), freq=1000)
blue = PWM(Pin(16), freq=1000)
pot = ADC(Pin(34))

while True:
    leitura = int(pot.read() / 4) 
    
    blue.duty(leitura)
    red.duty(1023 - leitura)