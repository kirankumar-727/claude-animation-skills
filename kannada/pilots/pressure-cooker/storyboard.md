# Pilot 01 — Pressure cooker: why does it whistle?

**Status:** script draft / storyboard draft. Voiceover and render not yet produced.  
**Target:** 70–80 seconds, 9:16, 1080×1920, 30 fps.  
**Language:** natural Kannada.  
**Visual principle:** demonstrate the actual mechanism; do not replace the cooker, steam, regulator or valve with abstract dots.

## Editorial thesis

The whistle is not random noise. In common weighted-valve stovetop cookers, steam pressure periodically lifts the regulator, allowing steam to escape; the regulator then settles again. The cooker also raises water's boiling temperature, helping food cook faster.

## Science guardrails

- Explain the general mechanism, not every cooker design. Some cookers use different pressure regulators and may not whistle in the same way.
- Do not claim that all steam is trapped. Air and steam are vented during the pressure-building process in many designs.
- Do not give one universal cooking temperature or pressure: it varies by cooker and operating setting.
- Do not show anyone opening a pressurized cooker. End with a brief instruction to follow the manufacturer's manual and wait until pressure has fully released.
- Verify the exact regulator design against a reference cooker before final animation.

## Scene plan

| Time | Engine | What the viewer sees | Narration purpose |
|---|---|---|---|
| 00–05 | Zach 3D | Realistic Indian kitchen; cooker whistles; camera pushes toward the regulator | Curiosity hook |
| 05–14 | Zach 3D | Cut through lid into water heating; steam forms and rises | Steam generation and pressure |
| 14–27 | Zach 3D + graphic overlay | Side-by-side ordinary pot and sealed pressure cooker; water temperature indicator rises differently | Higher pressure raises boiling point |
| 27–43 | Zach 3D / custom mechanism | Close-up of vent, weighted regulator lifting, steam escaping, weight settling; repeat once in slow motion | Explain the whistle mechanism |
| 43–57 | Breakdown-inspired custom cutaway | Label lid, gasket, vent pipe, regulator and safety valve; show only parts present on the selected reference cooker | Make the mechanism legible |
| 57–70 | Graph / infographic | Simple pressure-versus-boiling-point relationship; no unsourced numerical curve | Reinforce the science |
| 70–78 | Zach 3D | Return to complete cooker; steam becomes a controlled release; end on regulator | Payoff and safe-use reminder |

## Visual continuity rules

- Choose one recognizable cooker model and keep its lid, handles, gasket, vent and regulator consistent across all shots.
- Steam must originate from the correct vent path, not from random lid seams.
- The regulator movement must be small and mechanically plausible.
- Use a real cutaway, not a floating exploded parts cloud, for the main explanation.
- Use Kannada labels only where they clarify a physical part. Keep the narration subtitles separate from diagram labels.
- No decorative English labels in the final video unless they are standard technical terms.

## Voiceover script

See script.json. Generate an ElevenLabs audition using a Kannada-capable model (Eleven v3 is listed as supporting Kannada). The repository helper defaults to Multilingual v2, which does not list Kannada; set ELEVEN_MODEL=eleven_v3 for the audition. Compare three male voices and review the pronunciation of “ಪ್ರೆಶರ್”, “ತಾಪಮಾನ”, “ಒತ್ತಡ”, and “ವಾಲ್ವ್”.

## Acceptance checks

1. Native Kannada listener approves pronunciation and naturalness.
2. Audio duration lands between 60 and 90 seconds without artificially speeding the voice.
3. Kannada glyphs render correctly, including vowel signs and conjuncts.
4. Every scene matches the spoken line and the actual cooker mechanism.
5. No unsafe depiction of opening a pressurized cooker.
6. Captions are checked against audio, not accepted blindly from ASR.
7. The finished render is inspected frame-by-frame around regulator movement and steam release.

## Sources

- Bureau of Indian Standards, *Domestic Pressure Cooker*, working principle and pressure-regulating devices: https://www.bis.gov.in/wp-content/uploads/2023/06/Pressure-Cooker-Formatted.pdf
- Exploratorium, *Pressure Cooking*, explanation of trapped steam, pressure and boiling point: https://www.exploratorium.edu/food/pressure-cooking
- Hawkins, FAQ, recognizing operating pressure on a weighted regulator: https://www.buyhawkins.in/FAQ.aspx
- ElevenLabs, supported languages and models: https://elevenlabs.io/docs/help-center/other/what-languages-do-you-support/

The sources above support the general principle. The specific visual design must be matched to the cooker model selected for the animation.
