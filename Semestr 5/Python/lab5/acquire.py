import machine
from time import sleep

# *** PWM init ***
# https://docs.micropython.org/en/latest/library/machine.PWM.html;
# ..machine.Pin.html
pin12 = machine.Pin(12, machine.Pin.OUT) # stworzenie pinu
machine.mem32[0x4001c034] = 0x3 << 4     # ustalenie jego maks. wydajności prądowej

pwm = machine.PWM(pin12)                 # stworzenie PWM-a
pwm.freq(100)                            # ustawienie jego czestotliwości
pwm.duty_u16(int(0.5 * 65535))           # ustawienie jego wypełnienia

# Inicjalizacja przetwornika A/C
pin26 = machine.Pin(26,machine.Pin.IN)   # wejście "Vin"
adc_Vin = machine.ADC(pin26)

# Rejestracja sygnału z maksymalną czestotliwością
samples = [adc_Vin.read_u16() for i in range(1000)]

# Zapis próbek sygnału do pliku i na konsolę
with open('samples.txt','w') as f:
    for sample in samples:
        s = str(sample)
        f.write(s + '\n')
        print(s)