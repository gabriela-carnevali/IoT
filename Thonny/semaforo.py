from machine import Pin
import time


ledVermelho = Pin(16, Pin.OUT)
ledAmarelo = Pin(17, Pin.OUT)
ledVerde = Pin(18, Pin.OUT)

while True:
    # Desligar todos os leds
    ledVermelho.value(0)
    ledAmarelo.value(0)
    ledVerde.value(0)
    
    # Vermelho ligado
    ledVermelho.value(1)
    ledAmarelo.value(0)
    ledVerde.value(0)
    time.sleep(2)
    
    # Verde ligado
    ledVermelho.value(0)
    ledAmarelo.value(0)
    ledVerde.value(1)
    time.sleep(2)
    
    # Amarelo ligado
    ledVermelho.value(0)
    ledAmarelo.value(1)
    ledVerde.value(0)
    time.sleep(1)
