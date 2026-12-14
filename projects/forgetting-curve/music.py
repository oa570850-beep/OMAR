"""موسيقى خلفية هادئة مُركّبة محليًا (بلا خدمات خارجية).
بساط صوتي ناعم + بيانو خفيف بتتابع هادئ (لا الصغير ← فا ← دو ← صول)، بإيقاع 60 نبضة في الدقيقة، مع صدى.
الإخراج: audio/music.wav (ستيريو 48 كيلوهرتز) بطول يكفي الفيديو بعد المقطع الافتتاحي.
"""
import os
import sys
import wave

import numpy as np

DIR = os.path.dirname(os.path.abspath(__file__))
SR = 48000
BEAT = 1.0  # ثانية لكل نبضة (60 نبضة في الدقيقة)
BAR = 4 * BEAT

# أوتار التتابع بأرقام MIDI
CHORDS = [
    [57, 60, 64],  # لا الصغير
    [53, 57, 60],  # فا
    [48, 52, 55],  # دو
    [55, 59, 62],  # صول
]


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def pad_layer(length):
    t = np.arange(int(length * SR)) / SR
    out = np.zeros((len(t), 2))
    n_bars = int(np.ceil(length / BAR))
    for b in range(n_bars):
        chord = CHORDS[b % 4]
        start = b * BAR
        dur = BAR + 1.5  # تداخل ناعم بين الأوتار
        i0, i1 = int(start * SR), min(len(t), int((start + dur) * SR))
        tt = t[i0:i1] - start
        env = np.minimum(1, tt / 1.2) * np.minimum(1, np.maximum(0, (dur - tt) / 1.5))
        for k, m in enumerate(chord + [chord[0] - 12]):
            f = hz(m)
            for ch, det in ((0, -0.6), (1, 0.6)):
                w = np.sin(2 * np.pi * (f + det) * tt) + 0.25 * np.sin(2 * np.pi * 2 * (f + det) * tt)
                out[i0:i1, ch] += 0.07 * env * w
    return out


def piano_note(f, dur):
    tt = np.arange(int(dur * SR)) / SR
    env = np.exp(-tt * 2.2) * np.minimum(1, tt / 0.008)
    w = (np.sin(2 * np.pi * f * tt) + 0.45 * np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt * 2)
         + 0.18 * np.sin(2 * np.pi * 3 * f * tt) * np.exp(-tt * 3.5))
    return env * w


def piano_layer(length):
    out = np.zeros((int(length * SR), 2))
    n_bars = int(np.ceil(length / BAR))
    # نمط تتابع هادئ: الجذر، الخامسة، الأوكتاف، الثالثة (نصف نبضة بين النغمات)
    for b in range(n_bars):
        c = CHORDS[b % 4]
        pattern = [c[0], c[2], c[0] + 12, c[1] + 12, c[2] + 12, c[1] + 12, c[0] + 12, c[2]]
        for k, m in enumerate(pattern):
            s = b * BAR + k * BEAT / 2
            i0 = int(s * SR)
            if i0 >= len(out):
                break
            note = piano_note(hz(m), 2.5) * (0.16 if k % 2 == 0 else 0.11)
            i1 = min(len(out), i0 + len(note))
            pan = 0.5 + 0.25 * np.sin(k)  # توزيع خفيف بين اليسار واليمين
            out[i0:i1, 0] += note[: i1 - i0] * (1 - pan)
            out[i0:i1, 1] += note[: i1 - i0] * pan
    return out


def reverb(x, seconds=2.4, mix=0.3):
    rng = np.random.default_rng(3)
    n = int(seconds * SR)
    ir_t = np.arange(n) / SR
    out = np.zeros_like(x)
    for ch in range(2):
        ir = rng.standard_normal(n) * np.exp(-ir_t * 3.0)
        ir /= np.sqrt(np.sum(ir ** 2))
        L = len(x) + n
        size = 1 << (L - 1).bit_length()
        wet = np.fft.irfft(np.fft.rfft(x[:, ch], size) * np.fft.rfft(ir, size), size)[: len(x)]
        out[:, ch] = (1 - mix) * x[:, ch] + mix * wet
    return out


def main(length):
    mix = pad_layer(length) + piano_layer(length)
    mix = reverb(mix)
    # تلاشٍ في البداية والنهاية
    n = len(mix)
    fade_in, fade_out = int(2.0 * SR), int(3.0 * SR)
    mix[:fade_in] *= np.linspace(0, 1, fade_in)[:, None]
    mix[-fade_out:] *= np.linspace(1, 0, fade_out)[:, None]
    mix /= np.max(np.abs(mix)) + 1e-9
    mix *= 0.8
    pcm = (mix * 32767).astype(np.int16)
    os.makedirs(os.path.join(DIR, "audio"), exist_ok=True)
    out = os.path.join(DIR, "audio", "music.wav")
    with wave.open(out, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, round(n / SR, 2))


if __name__ == "__main__":
    main(float(sys.argv[1]) if len(sys.argv) > 1 else 81.0)
