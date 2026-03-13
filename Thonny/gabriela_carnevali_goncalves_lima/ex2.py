from machine import Pin, PWM
from utime import sleep

led_pwm = PWM(Pin(16))
led_pwm.freq(1000) 

while True:
    for brilho in range(0, 1024, 10):
        led_pwm.duty(brilho)
        sleep(0.02)
    
    for brilho in range(1023, -1, -10):
        led_pwm.duty(brilho)
        sleep(0.02)