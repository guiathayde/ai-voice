from pathlib import Path
import soundfile as sf
from mlx_audio.tts.utils import load_model

model = load_model("./models/Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit")
results = list(model.generate_voice_design(
    text="Big brother, you're back!",
    language="English",
    instruct="A cheerful young female voice with high pitch and energetic tone.",
))

if not results:
    raise ValueError("No audio generated")

final = results[0]
output_path = Path(__file__).parent / "voice_design.wav"
sf.write(str(output_path), final.audio, final.sample_rate)
print(f"Audio saved to: {output_path}")