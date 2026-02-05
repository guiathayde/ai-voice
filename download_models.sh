#!/bin/bash

# Ensure we are in the project root
cd "$(dirname "$0")"

# Check if huggingface-cli is available
if ! command -v huggingface-cli &> /dev/null; then
    echo "huggingface-cli could not be found. Please active the virtual environment or install huggingface_hub."
    echo "Try running: source .venv/bin/activate"
    exit 1
fi

echo "Downloading Qwen3-TTS-12Hz-0.6B-CustomVoice-bf16..."
huggingface-cli download mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-bf16 --local-dir ./models/Qwen3-TTS-12Hz-0.6B-CustomVoice-bf16

echo "Downloading Qwen3-TTS-12Hz-0.6B-Base-bf16..."
huggingface-cli download mlx-community/Qwen3-TTS-12Hz-0.6B-Base-bf16 --local-dir ./models/Qwen3-TTS-12Hz-0.6B-Base-bf16

echo "Downloading Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit..."
huggingface-cli download mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit --local-dir ./models/Qwen3-TTS-12Hz-1.7B-VoiceDesign-8bit

echo "All models downloaded."