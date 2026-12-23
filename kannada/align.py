#!/usr/bin/env python3
"""Kannada-aware word timing using multilingual faster-whisper.

Usage:
  python kannada/align.py audio/vo.wav --script script.json
  python kannada/align.py audio/vo.wav --script script.json --model medium

Install once: pip install faster-whisper

The recognizer supplies approximate word timestamps. If --script is supplied,
Unicode-aware sequence matching maps those timestamps back to the exact script
spelling. Always review timings before rendering; ASR timestamps are estimates.
"""
from __future__ import annotations
import argparse
import difflib
import json
import sys
import unicodedata
from pathlib import Path

def words_from_script(path: Path) -> list[str]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(raw, list):
        text = " ".join(str(x) for x in raw)
    elif isinstance(raw, str):
        text = raw
    else:
        raise ValueError("script must be a JSON string or a list of sentence strings")
    return text.split()

def norm(token: str) -> str:
    return "".join(ch.casefold() for ch in token if unicodedata.category(ch)[0] in {"L", "N"})

def fallback_word_times(segment_text: str, start: float, end: float) -> list[dict]:
    tokens = segment_text.split()
    if not tokens:
        return []
    weights = [max(1, len(norm(t))) for t in tokens]
    total = sum(weights)
    cursor = start
    result = []
    for token, weight in zip(tokens, weights):
        nxt = cursor + (end - start) * weight / total
        result.append({"word": token, "start": cursor, "end": nxt})
        cursor = nxt
    return result

def get_asr_words(audio: Path, model_name: str, device: str, compute_type: str, language: str) -> list[dict]:
    try:
        from faster_whisper import WhisperModel
    except ImportError as exc:
        raise SystemExit("Missing faster-whisper. Install with: pip install faster-whisper") from exc
    model = WhisperModel(model_name, device=device, compute_type=compute_type)
    segments, info = model.transcribe(str(audio), language=language, word_timestamps=True, vad_filter=True, beam_size=5)
    result: list[dict] = []
    for segment in segments:
        segment_words = getattr(segment, "words", None) or []
        if segment_words:
            for item in segment_words:
                token = (item.word or "").strip()
                if token:
                    result.append({"word": token, "start": float(item.start), "end": float(item.end)})
        else:
            result.extend(fallback_word_times(segment.text, float(segment.start), float(segment.end)))
    if not result:
        raise SystemExit("No words were recognized. Check the audio and try a larger model.")
    print(f"Detected language: {info.language} ({info.language_probability:.2f})", file=sys.stderr)
    return result

def map_to_script(asr: list[dict], script_words: list[str]) -> list[dict]:
    heard_norm = [norm(x["word"]) for x in asr]
    script_norm = [norm(x) for x in script_words]
    matcher = difflib.SequenceMatcher(a=script_norm, b=heard_norm, autojunk=False)
    starts: list[float | None] = [None] * len(script_words)
    ends: list[float | None] = [None] * len(script_words)
    for block in matcher.get_matching_blocks():
        for offset in range(block.size):
            si, ai = block.a + offset, block.b + offset
            starts[si], ends[si] = asr[ai]["start"], asr[ai]["end"]
    matched = [i for i, value in enumerate(starts) if value is not None]
    if not matched:
        raise SystemExit("Could not align script to recognized Kannada. Check the script/audio or omit --script.")
    first, last = matched[0], matched[-1]
    for i in range(first):
        starts[i] = max(0.0, float(starts[first]) - 0.28 * (first - i))
        ends[i] = float(starts[i]) + 0.22
    for i in range(last + 1, len(script_words)):
        starts[i] = float(ends[last]) + 0.02 * (i - last)
        ends[i] = float(starts[i]) + 0.22
    for left, right in zip(matched, matched[1:]):
        if right - left > 1:
            lo, hi = float(ends[left]), float(starts[right])
            count = right - left
            for i in range(left + 1, right):
                starts[i] = lo + (hi - lo) * (i - left) / count
                ends[i] = lo + (hi - lo) * (i - left + 0.75) / count
    return [{"w": word, "s": round(float(starts[i]), 3),
             "e": round(max(float(starts[i]) + 0.04, float(ends[i])), 3)}
            for i, word in enumerate(script_words)]

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audio", type=Path)
    parser.add_argument("--script", type=Path, help="JSON list of Kannada sentences or a JSON string")
    parser.add_argument("--model", default="small", help="faster-whisper model: small, medium, large-v3")
    parser.add_argument("--device", default="cpu", choices=["cpu", "cuda", "auto"])
    parser.add_argument("--compute-type", default="int8")
    parser.add_argument("--language", default="kn", help="Whisper language code; Kannada is kn")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not args.audio.is_file():
        parser.error(f"audio file not found: {args.audio}")
    asr = get_asr_words(args.audio, args.model, args.device, args.compute_type, args.language)
    if args.script:
        timed = map_to_script(asr, words_from_script(args.script))
    else:
        timed = [{"w": x["word"], "s": round(x["start"], 3), "e": round(x["end"], 3)} for x in asr]
    output = args.output or args.audio.with_name(args.audio.stem + ".words.json")
    output.write_text(json.dumps(timed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {output} ({len(timed)} words)")

if __name__ == "__main__":
    main()
