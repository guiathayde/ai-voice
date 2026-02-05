# AI Voice - Kokoro TTS

> **Free Open-Source Alternative to ElevenLabs**

A professional text-to-speech (TTS) suite powered by Kokoro TTS - a lightweight, high-quality voice synthesis model with professional voice cloning, design & emotional control capabilities.

## 🌟 Features

- **High-Quality Voice Synthesis**: 82M parameter model that rivals commercial alternatives
- **Multiple Languages**: Support for English (American & British), Spanish, French, Italian, Portuguese, Japanese, Chinese, and Hindi
- **Various Voice Options**: Multiple male and female voices with different characteristics
- **Lightweight**: Efficient model that can run on CPU or GPU
- **Open-Source**: Apache 2.0 license - free for commercial and personal use
- **Easy to Use**: Simple Python API for quick integration

## 📋 Requirements

- Python 3.8 or higher
- pip package manager

## 🚀 Quick Start

### Installation

1. Clone this repository:
```bash
git clone https://github.com/guiathayde/ai-voice.git
cd ai-voice
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. (Optional) For additional language support:
```bash
# For Japanese
pip install misaki[ja]

# For Chinese
pip install misaki[zh]

# For Spanish, French, Hindi, Italian, Portuguese (system dependency)
# Linux:
sudo apt-get install espeak-ng
# macOS:
brew install espeak
```

### Basic Usage

```python
from voice_engine import VoiceFactory

# Create a synthesizer
synth = VoiceFactory.create_synthesizer(locale='en-US')

# Generate speech
synth.text_to_file(
    text_content="Hello! This is Kokoro TTS.",
    output_location='audio_output/hello.wav',
    speaker='female_natural'
)
```

### Run Examples

```bash
# Run the main demo
python voice_engine.py

# Run comprehensive demonstrations
python demonstrate.py

# Interactive CLI
python interact.py "Your text here" -o output.wav
```

## 🎤 Available Voices

### American English (`locale='en-US'`)
- `female_natural` - Warm and natural voice
- `female_professional` - Clear and professional voice
- `female_friendly` - Friendly and engaging voice
- `male_deep` - Deep and confident voice
- `male_versatile` - Natural and versatile voice

### British English (`locale='en-GB'`)
- `british_female_elegant` - Elegant and refined voice
- `british_female_clear` - Clear and articulate voice
- `british_male_formal` - Distinguished and authoritative voice
- `british_male_warm` - Warm and approachable voice

## 🌍 Supported Languages

| Language | Locale Code | Notes |
|----------|------------|-------|
| American English | `en-US` | Default, multiple voices |
| British English | `en-GB` | Multiple voices |
| Spanish | `es-ES` | Requires espeak-ng |
| French | `fr-FR` | Requires espeak-ng |
| Hindi | `hi-IN` | Requires espeak-ng |
| Italian | `it-IT` | Requires espeak-ng |
| Japanese | `ja-JP` | Requires misaki[ja] |
| Portuguese | `pt-BR` | Requires espeak-ng |
| Chinese | `zh-CN` | Requires misaki[zh] |

## 💡 Usage Examples

### Example 1: Basic Synthesis
```python
from voice_engine import VoiceFactory

synth = VoiceFactory.create_synthesizer(locale='en-US')
synth.text_to_file(
    text_content="Welcome to Kokoro TTS!",
    output_location='welcome.wav',
    speaker='female_natural'
)
```

### Example 2: Multiple Voices
```python
from voice_engine import VoiceFactory

synth = VoiceFactory.create_synthesizer(locale='en-US')

speakers = ['female_natural', 'male_deep', 'female_professional']
for speaker in speakers:
    synth.text_to_file(
        text_content="Testing different voices",
        output_location=f'output_{speaker}.wav',
        speaker=speaker
    )
```

### Example 3: Different Languages
```python
from voice_engine import VoiceFactory

# Spanish
synth_spanish = VoiceFactory.create_synthesizer(locale='es-ES')
synth_spanish.text_to_file("Hola mundo", 'spanish.wav')

# French
synth_french = VoiceFactory.create_synthesizer(locale='fr-FR')
synth_french.text_to_file("Bonjour le monde", 'french.wav')
```

### Example 4: CLI Usage
```bash
# Basic synthesis
python interact.py "Hello world" -o greeting.wav

# With specific speaker
python interact.py "Good morning" -s male_deep -o morning.wav

# British accent
python interact.py "Hello there" -l en-GB -s british_male_formal

# From file
python interact.py --input-file story.txt -o story.wav

# List available options
python interact.py --list-speakers
python interact.py --list-locales
```

## 🔧 API Reference

### VoiceFactory Class

**create_synthesizer(locale='en-US', device_type=None)**
- `locale`: Language locale code (e.g., 'en-US', 'en-GB')
- `device_type`: Computation device ('cpu', 'cuda', 'mps', or None for auto)
- Returns: VoiceSynthesizer instance

**get_available_options()**
- Returns: Dictionary with available locales and speakers

### VoiceSynthesizer Class

**text_to_file(text_content, output_location, speaker='female_natural')**
- `text_content`: Text to convert to speech
- `output_location`: Path to save audio file
- `speaker`: Speaker voice name
- Returns: List of generated file paths

**generate_speech(text_content, speaker='female_natural')**
- `text_content`: Text to synthesize
- `speaker`: Speaker voice name  
- Returns: Generator yielding (graphemes, phonemes, audio) tuples

## 📁 Project Structure

```
ai-voice/
├── voice_engine.py     # Core synthesis engine
├── demonstrate.py      # Comprehensive demonstrations
├── interact.py         # Command-line interface
├── settings.yaml       # Configuration settings
├── requirements.txt    # Python dependencies
├── .gitignore         # Git ignore patterns
├── README.md          # This file
└── audio_output/      # Generated audio files (created automatically)
```

## 🎯 Use Cases

- **Audiobook Creation**: Convert books and articles to speech
- **Virtual Assistants**: Add voice capabilities to chatbots and AI assistants
- **Accessibility**: Make content accessible to visually impaired users
- **Content Creation**: Generate voiceovers for videos and podcasts
- **E-Learning**: Create educational content with natural-sounding narration
- **Prototyping**: Quick voice interface prototyping without API costs

## 🆚 Comparison with ElevenLabs

| Feature | Kokoro TTS | ElevenLabs |
|---------|------------|------------|
| Cost | Free (Open-Source) | Paid subscription |
| License | Apache 2.0 | Proprietary |
| Deployment | Self-hosted | Cloud-based |
| Privacy | Full control | Data sent to cloud |
| Voice Quality | Excellent | Excellent |
| Languages | 9+ | 29+ |
| Customization | Full access to model | Limited by API |
| Usage Limits | None | Based on plan |

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project uses the Kokoro TTS model, which is licensed under the Apache 2.0 License.

## 🙏 Acknowledgments

- **Kokoro TTS**: Created by [hexgrad](https://github.com/hexgrad/kokoro)
- Inspired by the Medium article on free open-source alternatives to ElevenLabs
- Built as a professional TTS suite for voice cloning, design & emotional control

## 📚 Resources

- [Kokoro TTS Repository](https://github.com/hexgrad/kokoro)
- [Kokoro TTS Model on Hugging Face](https://huggingface.co/hexgrad/Kokoro-82M)
- [Documentation](https://deepwiki.com/hexgrad/kokoro)

## 🐛 Troubleshooting

### Common Issues

**Installation fails**
```bash
# Upgrade pip first
pip install --upgrade pip

# Install with verbose output for debugging
pip install -r requirements.txt -v
```

**espeak-ng not found** (for non-English languages)
```bash
# Linux (Ubuntu/Debian)
sudo apt-get update && sudo apt-get install espeak-ng

# macOS
brew install espeak
```

**CUDA/GPU issues**
```bash
# Force CPU usage
synth = VoiceFactory.create_synthesizer(locale='en-US', device_type='cpu')
```

---

**Made with ❤️ for the open-source community**
