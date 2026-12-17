"""صوت حماسي للمقطع الافتتاحي، مُركّب محليًا ومتزامن مع حركة الصورة في hook.py:
- 0.08 ث: ضربة أوركسترالية (ري الصغير) + طبل عميق + صنج — مع ظهور «٦٦٪».
- 0.55 ث: ضربة ثانية (سي بيمول) — مع ظهور الجملة.
- 1.00 ث: ضربة ثالثة (دو).
- 1.25 ← 2.6 ث: قرع طبول يتسارع + صفير صاعد + صنج معكوس يبلغ الذروة مع الومضة البيضاء.
الإخراج: audio/hook_sfx.wav (ستيريو 48 كيلوهرتز، 2.6 ث).
"""
import os
import wave

import numpy as np

DIR = os.path.dirname(os.path.abspath(__file__))
SR = 48000
DUR = float(os.environ.get("HOOK_DUR", "3.0"))
rng = np.random.default_rng(11)


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def place(buf, sig, t0, gain=1.0, pan=0.5):
    i0 = int(t0 * SR)
    if i0 >= len(buf):
        return
    i1 = min(len(buf), i0 + len(sig))
    buf[i0:i1, 0] += sig[: i1 - i0] * gain * (1 - pan) * 2
    buf[i0:i1, 1] += sig[: i1 - i0] * gain * pan * 2


def tt(d):
    return np.arange(int(d * SR)) / SR


def kick(d=0.6):
    t = tt(d)
    f = 45 + 140 * np.exp(-t * 28)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 6) * np.minimum(1, t / 0.002)


def snare(d=0.25):
    t = tt(d)
    n = rng.standard_normal(len(t))
    n = np.diff(n, prepend=0)  # تمرير عالٍ بسيط
    return 0.5 * n * np.exp(-t * 20) + 0.6 * np.sin(2 * np.pi * 190 * t) * np.exp(-t * 25)


def crash(d=2.0):
    t = tt(d)
    n = np.diff(np.diff(rng.standard_normal(len(t)), prepend=0), prepend=0)
    return n * np.exp(-t * 2.2) * np.minimum(1, t / 0.004)


def stab(notes, d=0.9):
    """ضربة نحاسية/وترية: موجة غنية بالتوافقيات بغلاف حادّ ثم تلاشٍ."""
    t = tt(d)
    env = np.minimum(1, t / 0.006) * (0.35 + 0.65 * np.exp(-t * 6)) * np.minimum(1, (d - t) / 0.25)
    sig = np.zeros(len(t))
    for m in notes:
        f = hz(m)
        for k in range(1, 9):
            vib = 1 + 0.003 * np.sin(2 * np.pi * 5.5 * t)
            sig += np.sin(2 * np.pi * f * k * vib * t) / k * np.exp(-t * k * 0.9)
    return sig * env / len(notes)


def riser(t0, t1):
    t = tt(t1 - t0)
    x = t / (t1 - t0)
    f = 180 + 1400 * x ** 2
    ph = 2 * np.pi * np.cumsum(f) / SR
    noise = np.diff(rng.standard_normal(len(t)), prepend=0)
    return (0.5 * np.sin(ph) + 0.35 * noise) * x ** 2


def reverse_cymbal(d):
    c = crash(d)[::-1]
    return c * np.linspace(0, 1, len(c)) ** 2


def reverb(x, seconds=1.2, mix=0.22):
    n = int(seconds * SR)
    ir = rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 4.0)
    ir /= np.sqrt(np.sum(ir ** 2))
    out = np.zeros_like(x)
    size = 1 << (len(x) + n - 1).bit_length()
    for ch in range(2):
        wet = np.fft.irfft(np.fft.rfft(x[:, ch], size) * np.fft.rfft(ir, size), size)[: len(x)]
        out[:, ch] = (1 - mix) * x[:, ch] + mix * wet
    return out


def main():
    buf = np.zeros((int(DUR * SR), 2))
    hits = [(0.08, [50, 53, 57, 62], 0.95, 1.0),   # ري الصغير
            (0.55, [46, 50, 53, 58], 0.45, 0.85),  # سي بيمول
            (1.00, [48, 52, 55, 60], 0.3, 0.8)]    # دو
    for t0, chord, d, g in hits:
        place(buf, stab(chord, d), t0, 0.55 * g)
        place(buf, stab([n - 12 for n in chord[:2]], d), t0, 0.35 * g)
        place(buf, kick(), t0, 0.9 * g)
    place(buf, crash(2.2), 0.08, 0.16)
    # قرع يتسارع حتى الذروة
    t, gap = 1.25, 0.18
    while t < DUR - 0.03:
        place(buf, snare(), t, 0.22 + 0.25 * (t - 1.25) / (DUR - 1.25), pan=0.45 + 0.1 * rng.random())
        t += gap
        gap = max(0.045, gap * 0.82)
    place(buf, kick(0.3), 1.25, 0.6)
    place(buf, kick(0.3), 1.85, 0.6)
    place(buf, riser(1.2, DUR), 1.2, 0.35)
    rc = reverse_cymbal(1.3)
    place(buf, rc, DUR - len(rc) / SR, 0.22)
    buf = reverb(buf)
    buf[: int(0.004 * SR)] *= np.linspace(0, 1, int(0.004 * SR))[:, None]
    buf /= np.max(np.abs(buf)) + 1e-9
    buf *= 0.9
    out = os.path.join(DIR, "audio", "hook_sfx.wav")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with wave.open(out, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((buf * 32767).astype(np.int16).tobytes())
    print(out)


if __name__ == "__main__":
    main()
