from machine import Pin, PWM, ADC

red = PWM(Pin(18))
green = PWM(Pin(17))
blue = PWM(Pin(16))
pot = ADC(Pin(34))

green.duty(0)
blue.duty(0)

while True:
    brilho_vermelho = int(pot.read() / 4)
    red.duty(brilho_vermelho)