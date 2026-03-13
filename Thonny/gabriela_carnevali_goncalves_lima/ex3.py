from machine import Pin, PWM, ADC

led = PWM(Pin(16))
pot = ADC(Pin(34)) 
pot.atten(ADC.ATTN_11DB) 

while True:
    valor_pot = pot.read() 
    brilho = int(valor_pot / 4) 
    led.duty(brilho)