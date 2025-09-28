import numpy as np
from scipy.io import wavfile
from scipy.fft import fft

# 960 à 1040 Hz et d’ordre N = 6000
def coupeBande(fe):
    N = 6000
    w0 = 2*np.pi*1000/fe
    w1 = 2*np.pi*40/fe
    n = np.arange(N)
    M = N//2
    hpb = (w1/np.pi) * np.sinc((w1/np.pi)*(n-M))
    hpb = hpb * np.hanning(N)
    hpband = hpb * 2 * np.cos(w0*(n-M))
    hcband = np.zeros(N)
    hcband[M] = 1
    hcband = hcband - hpband
    return hcband

def retirer_1000hz(data, rate):
    hcb = coupeBande(rate)
    signal = np.convolve(data, hcb, mode="same")
    return signal
    