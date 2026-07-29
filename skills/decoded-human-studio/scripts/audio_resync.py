"""
Decoded Human — audio re-sync helper.

Purpose: when the narrator voice changes, narrator.txt's pre-recording
timestamps (paced at a wpm estimate) drift from the real recording. This
script does NOT fully automate a fix — real per-line alignment needs a
human (or an interactive Claude pass) to match narration lines to the
right pause, since a script has many more mid-sentence breath pauses than
line breaks. What this gives you:

  1. Real total duration of the recording (no ffmpeg required — the
     `soundfile` package decodes mp3 directly via bundled libsndfile).
  2. The implied actual words-per-minute, compared against the wpm figure
     narrator.txt's estimate was paced at, so you know the drift ratio.
  3. A list of candidate pause/line-boundary timestamps detected from
     silence gaps in the audio, to use as ground truth when re-timestamping
     narrator.txt line by line (there will be more candidates than lines —
     pick the ones that land at sentence boundaries, in order).

Usage:
    pip install soundfile numpy   # first run only
    python audio_resync.py <path-to-mp3> <word-count> <old-wpm>

Example:
    python audio_resync.py "S01E10 recording.mp3" 806 130
"""

import sys

import numpy as np
import soundfile as sf


def measure_pace(path: str, word_count: int, old_wpm: float) -> None:
    data, sr = sf.read(path)
    if data.ndim > 1:
        data = data.mean(axis=1)

    duration_s = len(data) / sr
    actual_wpm = word_count / (duration_s / 60)

    print(f"Real duration:      {duration_s:.2f}s ({int(duration_s // 60)}:{duration_s % 60:05.2f})")
    print(f"Word count:         {word_count}")
    print(f"Old wpm estimate:   {old_wpm}")
    print(f"Implied actual wpm: {actual_wpm:.1f}")
    print(f"Drift ratio (actual/old): {actual_wpm / old_wpm:.3f}x")
    print()

    _print_pause_candidates(data, sr)


def _print_pause_candidates(data: np.ndarray, sr: int, frame_ms: int = 20, hop_ms: int = 10,
                             silence_percentile: float = 20.0, min_silence_ms: int = 150) -> None:
    frame_len = int(sr * frame_ms / 1000)
    hop_len = int(sr * hop_ms / 1000)
    n_frames = 1 + (len(data) - frame_len) // hop_len

    rms = np.zeros(n_frames)
    for i in range(n_frames):
        start = i * hop_len
        seg = data[start:start + frame_len]
        rms[i] = np.sqrt(np.mean(seg ** 2) + 1e-12)
    rms_db = 20 * np.log10(rms + 1e-9)

    threshold_db = np.percentile(rms_db, silence_percentile)
    is_silent = rms_db < threshold_db
    min_silence_frames = min_silence_ms // hop_ms

    regions = []
    i = 0
    while i < len(is_silent):
        if is_silent[i]:
            j = i
            while j < len(is_silent) and is_silent[j]:
                j += 1
            if j - i >= min_silence_frames:
                regions.append((i * hop_ms / 1000, j * hop_ms / 1000))
            i = j
        else:
            i += 1

    print(f"Detected {len(regions)} candidate pauses (threshold {threshold_db:.1f} dB, "
          f"min {min_silence_ms}ms). Line boundaries are a subset of these, in order:")
    for start, end in regions:
        mins, secs = divmod(start, 60)
        print(f"  {int(mins)}:{secs:05.2f}  (gap {start:.2f}s -> {end:.2f}s, {end - start:.2f}s long)")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print(__doc__)
        sys.exit(1)
    measure_pace(sys.argv[1], int(sys.argv[2]), float(sys.argv[3]))
