from pathlib import Path
import soundfile as sf
from mlx_audio.tts.utils import load_model

model = load_model("./models/Qwen3-TTS-12Hz-0.6B-CustomVoice-bf16")
results = list(model.generate_custom_voice(
    text="I'm so excited to meet you!",
    speaker="Vivian",
    language="English",
    instruct="Very happy and excited.",
))

if not results:
    raise ValueError("No audio generated")

final = results[0]
output_path = Path(__file__).parent / "custom_voice.wav"
sf.write(str(output_path), final.audio, final.sample_rate)
print(f"Audio saved to: {output_path}")