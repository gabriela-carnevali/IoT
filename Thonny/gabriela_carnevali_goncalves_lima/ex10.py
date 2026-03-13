from machine import Pin, PWM, ADC
from utime import sleep

leds = [PWM(Pin(18)), PWM(Pin(17)), PWM(Pin(16))] 
pot = ADC(Pin(34))
btn_cor = Pin(15, Pin.IN, Pin.PULL_DOWN)
btn_efeito = Pin(14, Pin.IN, Pin.PULL_DOWN)


cor_ativa = 0 
efeito_ativo = 0 
passo_respira = 0
direcao_respira = 5

while True:
    brilho_mestre = int(pot.read() / 4)

    if btn_cor.value() == 1:
        cor_ativa = (cor_ativa + 1) % 3
        sleep(0.3)

    if btn_efeito.value() == 1:
        efeito_ativo = (efeito_ativo + 1) % 3
        sleep(0.3)

    for l in leds: l.duty(0)

    if efeito_ativo == 0:
        leds[cor_ativa].duty(brilho_mestre)
    
    elif efeito_ativo == 1: 
        leds[cor_ativa].duty(brilho_mestre)
        time.sleep(0.1)
        leds[cor_ativa].duty(0)
        time.sleep(0.1)
        
    elif efeito_ativo == 2: 
        passo_respira += direcao_respira
        if passo_respira >= brilho_mestre or passo_respira <= 0:
            direcao_respira *= -1
        brilho_final = min(passo_respira, brilho_mestre)
        leds[cor_ativa].duty(max(0, brilho_final))
        time.sleep(0.02)