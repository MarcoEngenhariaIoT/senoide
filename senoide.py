"""
Eng. Marco Aurélio Machado
"""

import pyaudio
import numpy as np


p = pyaudio.PyAudio()

volume=1
fs=192000 # Frequência de amostragem
tempo=300  # Tempo, aqui 5 minutos (5*60)
amostras=fs*tempo+1 
x=np.arange(1, amostras, 1)

fc=1000 # Frequência do sinal, 1000Hz


y=(np.sin((2*np.pi*fc*x)/(fs))).astype(np.float32) # Amostras da senoide


stream = p.open(format=pyaudio.paFloat32,
                channels=1,
                rate=fs,
                output=True)
stream.write(volume*y)
stream.stop_stream()
stream.close()
