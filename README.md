# Qwen3-TTS with MLX-Audio

This project implements local deployment of Qwen3-TTS on macOS using `mlx-audio`, supporting Custom Voice, Voice Cloning, and Voice Design.

## Prerequisites

- macOS with Apple Silicon (M1/M2/M3)
- Python 3

## Setup

1.  **Initialize Environment**
    Run the setup script to create a virtual environment and install dependencies:

    ```bash
    ./setup.sh
    ```

2.  **Activate Environment**

    ```bash
    source .venv/bin/activate
    ```

3.  **Download Models**
    Download the required Qwen3 models (this may take some time depending on your connection):
    ```bash
    ./download_models.sh
    ```

## Usage

Ensure your virtual environment is activated (`source .venv/bin/activate`).

### 1. Custom Voice

Generates a custom voice sample based on text and speaker instructions.

```bash
python custom_voice.py
```

Output: `custom_voice.wav`

### 2. Voice Cloning

Uses the generated `custom_voice.wav` as a reference to clone the voice for new text.
_Note: Run `custom_voice.py` first to generate the reference audio._

```bash
python voice_clone.py
```

Output: `voice_clone.wav`

### 3. Voice Design

Generates speech based on a text prompt and voice design instructions (e.g., "cheerful young female voice").

```bash
python voice_design.py
```

Output: `voice_design.wav`

## Models

- `Qwen3-TTS-12Hz-0.6B-CustomVoice-bf16`
- `Qwen3-TTS-12Hz-0.6B-Base-bf16`
- `Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit`
