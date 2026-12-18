"""Measure a voice so two voices can be compared without listening.

    python voice_profile.py a.mp3 b.mp4 ...   (any audio or video file; needs librosa + ffmpeg)

Prints: median pitch (Hz), pitch range (semitones, 10th-90th pct), speech pace (syllable-ish
onsets per second of voiced time), pause share, and brightness (spectral centroid, Hz).
"""
import subprocess, sys, tempfile, os
import numpy as np
import librosa


def load(path, sr=22050):
    # ffmpeg first, so video files work too
    with tempfile.TemporaryDirectory() as d:
        wav = os.path.join(d, "a.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-ac", "1", "-ar", str(sr), wav], check=True)
        y, _ = librosa.load(wav, sr=sr)
    return y, sr


def profile(path):
    y, sr = load(path)
    f0, vflag, _ = librosa.pyin(y, fmin=70, fmax=500, sr=sr, frame_length=2048)
    f0 = f0[vflag & ~np.isnan(f0)]
    rms = librosa.feature.rms(y=y)[0]
    speech = rms > 0.1 * rms.max()
    secs = speech.sum() * 512 / sr
    onsets = librosa.onset.onset_detect(y=y, sr=sr, units="time")
    return {
        "pitch_hz": round(float(np.median(f0)), 0) if len(f0) else None,
        "range_st": round(float(12 * np.log2(np.percentile(f0, 90) / np.percentile(f0, 10))), 1) if len(f0) else None,
        "pace": round(len(onsets) / max(secs, 0.1), 1),
        "pause_pct": round(100 * (1 - speech.mean()), 0),
        "bright_hz": round(float(librosa.feature.spectral_centroid(y=y, sr=sr)[0][speech].mean()), 0),
    }


if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(f"{os.path.basename(p):28s}", profile(p))
