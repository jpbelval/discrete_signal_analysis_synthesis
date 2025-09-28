import numpy as np
from scipy.io import wavfile

notes = {
            "DO": 0.562,
            "DOd": 0.595,
            "RE": 0.630,
            "REd": 0.667,
            "MI": 0.707,
            "FA": 0.749,
            "FAd": 0.794,
            "SOL": 0.841,
            "SOLd": 0.891,
            "LA": 0.944,
            "LAd": 1,
            "SI": 1.06
         }

def synth(baseAmp, freqBase, facteurNote, basePhase, envelop, N, rate):
    note = np.zeros(N)
    t = np.arange(N)/rate
    for i in range(32):
        note += baseAmp[i]*np.cos(2*np.pi*freqBase[i]*facteurNote*t + basePhase[i])
    return note * envelop

def generate_beethoven(peak_amp_32, peak_freq_32, peak_phase_32, envelope, N, rate):
    signal = synth(peak_amp_32, peak_freq_32, notes["SOL"], peak_phase_32, envelope, N, rate)
    signal = np.append(signal, synth(peak_amp_32, peak_freq_32, notes["SOL"], peak_phase_32, envelope, N, rate))
    signal = np.append(signal, synth(peak_amp_32, peak_freq_32, notes["SOL"], peak_phase_32, envelope, N, rate))
    signal = np.append(signal, synth(peak_amp_32, peak_freq_32, notes["REd"], peak_phase_32, envelope, N, rate))
    signal = np.append(signal, synth(peak_amp_32, peak_freq_32, 0, peak_phase_32, envelope, N, rate))
    signal = np.append(signal, synth(peak_amp_32, peak_freq_32, notes["FA"], peak_phase_32, envelope, N, rate))
    signal = np.append(signal, synth(peak_amp_32, peak_freq_32, notes["FA"], peak_phase_32, envelope, N, rate))
    signal = np.append(signal, synth(peak_amp_32, peak_freq_32, notes["FA"], peak_phase_32, envelope, N, rate))
    signal = np.append(signal, synth(peak_amp_32, peak_freq_32, notes["RE"], peak_phase_32, envelope, N, rate))
    signal /= np.max(np.abs(signal))
    signal_int16 = np.int16(signal * 32767)

    wavfile.write("new_sound.wav", rate, signal_int16)