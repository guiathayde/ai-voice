from pathlib import Path
import soundfile as sf
from mlx_audio.tts.utils import load_model

model = load_model("./models/Qwen3-TTS-12Hz-0.6B-Base-bf16")
results = list(model.generate(
    text="A unified Text-to-Speech demo featuring three powerful modes",
    ref_audio="custom_voice.wav",
    ref_text="I'm so excited to meet you!",
))

if not results:
    raise ValueError("No audio generated")

final = results[0]
output_path = Path(__file__).parent / "voice_clone.wav"
sf.write(str(output_path), final.audio, final.sample_rate)
print(f"Audio saved to: {output_path}")