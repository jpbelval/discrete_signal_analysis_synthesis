import numpy as np
from scipy.io import wavfile
from scipy.fft import fft
from scipy.signal import find_peaks
import matplotlib.pyplot as plt
from scipy.signal import windows
from beethoven import generate_beethoven, synth
from basson import retirer_1000hz
import sys


def show(title, x, xlabel, y, ylabel):
    plt.figure(figsize=(10,5))
    plt.stem(x, y)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.title(title)
    plt.grid(True)
    plt.show()

def show_plot(title, x, xlabel, y, ylabel):
    plt.figure(figsize=(10,5))
    plt.plot(x, y)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.title(title)
    plt.grid(True)
    plt.show()

def get_enveloppe(data):
    mag = np.abs(data)
    return np.convolve(mag, filtrerPasseBas(), mode='same')

def filtrerPasseBas():
    omega = np.pi / 1000 # freq normalisee
    Ns = np.arange(10, 5000)
    gains = [gain_Filtre(N, omega) for N in Ns]
    N = Ns[np.argmin(np.abs(np.array(gains)-0.707))]
    h = np.ones(N)/N
    return h

def gain_Filtre(N, fc): # Truc de serie geometrique
    return np.abs(np.sin(fc*N/2)/ (N*np.sin(fc/2)))


def appliquer_fenetre(data, N):
    fenetre = windows.hann(N)
    return data*fenetre

def get_raies_dominantes(data, rate, N, num, thresh):
    # DFT (toutes les sinusoides basically)
    ampli = fft(data)
    freqs = np.fft.fftfreq(N, 1/rate)[:N//2]

    # Spectre
    spectre = 20*np.log10(np.abs(ampli[:N//2])/N)
    phase = np.angle(ampli[:N//2])

    # Les pics (raies spectrales de la TFD dont l’amplitude dépasse un certain seuil )
    if(thresh is True):
        threshold = np.max(spectre)*0.10
        pics, _ = find_peaks(spectre, height=threshold)
    else:
        pics, _ = find_peaks(spectre)

    # Freq et amp des raies 32 plus grande
    peak_freqs = freqs[pics]
    peak_phase = phase[pics]
    peak_amp = spectre[pics]

    tri = np.argsort(peak_amp)[::-1]
    peak_phase_32 = peak_phase[tri]
    peak_freq_32 = peak_freqs[tri]
    peak_amp_32 = peak_amp[tri]
    return peak_phase_32[:num], peak_freq_32[:num], peak_amp_32[:num]



def main():
    args = sys.argv[1:]
    print(args)
    if args[0] == '0':
        rate, data = wavfile.read('./note_basson_plus_sinus_1000_hz.wav')
        N = len(data)
        


        signal = retirer_1000hz(data, rate)
        envelope = get_enveloppe(signal)

        peak_phase_32, peak_freq_32, peak_amp_32 = get_raies_dominantes(signal, rate, N, 32, False)
        result = synth(peak_amp_32, peak_freq_32, 1, peak_phase_32, envelope, N, rate)

        result /= np.max(np.abs(result))
        signal_int16 = np.int16(result * 32767)

        wavfile.write("new_sound2.wav", rate, signal_int16)

        show_plot("Enveloppe", np.arange(len(envelope)), "", envelope, "Amplitude (dB)", )
        show("Spectre", peak_freq_32, "Fréquence (Hz)", envelope, "Amplitude (dB)", )
        show("Phase", peak_freq_32, "Fréquence (Hz)", peak_phase_32, "Phase (rad)")
    elif args[0] == '1':
        rate, data = wavfile.read('./note_guitare_lad.wav')
        N = len(data)

        envelope = get_enveloppe(data)
        data = appliquer_fenetre(data, N)

        ## Beethoven
        peak_phase_32, peak_freq_32, peak_amp_32 = get_raies_dominantes(data, rate, N, 32, True)
        generate_beethoven(peak_amp_32=peak_amp_32, peak_freq_32=peak_freq_32, peak_phase_32=peak_phase_32, envelope=envelope, N=N, rate=rate)



        show("Spectre des 32 harmoniques principales", peak_freq_32[:32], "Fréquence (Hz)", peak_amp_32[:32], "Amplitude (dB)", )
        show("Phase des 32 harmoniques principales", peak_freq_32[:32], "Fréquence (Hz)", peak_phase_32[:32], "Phase (rad)")

if __name__ == "__main__":
    main()
    input("Press Enter to exit...")










