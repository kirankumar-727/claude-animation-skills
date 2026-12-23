# Kannada production layer

A separate compatibility layer for producing 60–90 second Kannada explainer Reels with the existing animation skills. It does not modify upstream skill engines.

## Current workflow

1. Write script.json as a UTF-8 JSON array, one Kannada sentence per item.
2. Generate narration with the existing ElevenLabs helper or ElevenLabs app. Kannada is listed for Eleven v3 and Eleven v4; Multilingual v2 does not list Kannada. The repository helper defaults to Multilingual v2, so explicitly set ELEVEN_MODEL=eleven_v3 for the first API audition. Save the approved take as audio/vo.wav (convert MP3 with FFmpeg if needed).
3. Generate Kannada-aware word timings:

~~~bash
pip install faster-whisper
python kannada/align.py audio/vo.wav --script script.json --model small
~~~

3. For an ElevenLabs API voice audition, from the reel folder run the existing helper with ELEVEN_MODEL=eleven_v3 and ELEVENLABS_API_KEY configured. Generate a WAV/MP3 take, then convert it to audio/vo.wav with FFmpeg. Review the Kannada pronunciation before accepting the take.

4. Generate readable caption beats:

~~~bash
python kannada/captions.py audio/vo.words.json --format json --output audio/captions.json
~~~

5. Review timing JSON and captions against the actual voice before animation.
6. Build individual scenes with the appropriate existing skill, then assemble against the narration timeline.

## Why this is separate

The existing kit/words.py uses an English-only normalization expression when matching recognized words back to a script. Kannada characters are discarded. Its bundled Parakeet setup is not a verified Kannada alignment path. This layer uses multilingual Whisper transcription and Unicode-aware matching instead.

## Accuracy notes

- faster-whisper word timestamps are estimates, not forced-alignment ground truth.
- With --script, Unicode-aware sequence matching preserves exact Kannada spelling when recognized words match.
- Missed words are interpolated between matched words. Inspect them; interpolated times are not measured.
- If narration differs materially from the script, fix the script or use the ASR transcript; do not blindly force a bad match.
- Start with small on CPU. Try medium if Kannada recognition quality is poor. Larger models need more RAM and take longer.
- CUDA is optional and requires a compatible environment.

## Typography

Use a Kannada-capable font such as Noto Sans Kannada. Bundle a properly licensed font file or load it from a locally installed font. In HTML templates, define an explicit @font-face and apply it to every Kannada text/caption element. Verify vowel signs, conjuncts, glyph coverage, line breaks and readability at 1080x1920.

Suggested CSS after placing the licensed WOFF2 font at fonts/NotoSansKannada-Variable.woff2:

~~~css
@font-face {
  font-family: 'Noto Sans Kannada';
  src: url('./fonts/NotoSansKannada-Variable.woff2') format('woff2');
  font-style: normal;
  font-weight: 100 900;
  font-display: swap;
}
.kn, .kn-caption { font-family: 'Noto Sans Kannada', sans-serif; }
~~~

## Reel timing and visual production

Target 60–90 seconds, 9:16, 1080x1920, 30 fps. Use sentence-level narration beats as the master timeline. Plan shots around visual actions, not a fixed number of cuts. Use 3D for physical mechanisms, cutaways for internal structure, and 2D/infographics for quantities and relationships.

Use existing engines as scene generators; do not stretch a 4.4-second Vox demo into a complete explainer without redesigning its scene and timing. Inspect stills/contact sheets before full rendering.

## Known limitations

- This layer has not yet been run against a real Kannada voiceover in this repository environment.
- It does not generate an ElevenLabs voice, download fonts, modify existing skill templates, or assemble a finished long-form Reel.
- The first pilot must validate Kannada glyph rendering, ASR timing quality and final voice/video synchronization before this becomes the standard workflow.
