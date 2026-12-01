# voice/ — Sharath's cloned narration voice (free, local)
ZipVoice (sherpa-onnx 1.12.30, models from GitHub releases) cloned from a 10 s clip of Sharath (sharath_prompt.wav).
Approved settings (1 Dec 2026): guidance 3.0, 8 steps, script.json "speed": 0.97 (his chosen take +10%), no pitch change.
1. bash voice/setup_clone.sh ~/.faceless-shorts/venv/bin/python
2. python3 voice/make_voice_clone.py SKILL/scripts/voice.py <project>/tools/voice_clone.py
3. ~/.faceless-shorts/venv/bin/python <project>/tools/voice_clone.py <project>   -> must print "sharath_clone"
