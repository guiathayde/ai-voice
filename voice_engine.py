"""
Voice synthesis engine using Kokoro model.
Custom implementation for AI voice generation.
"""

from kokoro import KPipeline
import soundfile
import os
from pathlib import Path
from typing import Generator, Tuple
import numpy as np


class SpeechConfig:
    """Configuration manager for speech synthesis settings."""
    
    def __init__(self):
        self.locale_map = {
            'en-US': 'a', 'en-GB': 'b', 'es-ES': 'e',
            'fr-FR': 'f', 'hi-IN': 'h', 'it-IT': 'i',
            'ja-JP': 'j', 'pt-BR': 'p', 'zh-CN': 'z'
        }
        
        self.speaker_catalog = {
            'female_natural': 'af_heart',
            'female_professional': 'af_bella', 
            'female_friendly': 'af_sarah',
            'male_deep': 'am_adam',
            'male_versatile': 'am_michael',
            'british_female_elegant': 'bf_emma',
            'british_female_clear': 'bf_isabella',
            'british_male_formal': 'bm_george',
            'british_male_warm': 'bm_lewis'
        }
    
    def get_language_id(self, locale_string):
        """Convert locale to internal language identifier."""
        return self.locale_map.get(locale_string, 'a')
    
    def get_speaker_id(self, speaker_name):
        """Get internal speaker identifier."""
        return self.speaker_catalog.get(speaker_name, 'af_heart')
    
    def available_speakers(self):
        """Return all available speaker names."""
        return list(self.speaker_catalog.keys())
    
    def available_locales(self):
        """Return all supported locale codes."""
        return list(self.locale_map.keys())


class AudioProcessor:
    """Handles audio file operations and processing."""
    
    def __init__(self, sampling_frequency=24000):
        self.sampling_frequency = sampling_frequency
    
    def save_audio_data(self, audio_array, destination_path):
        """Write audio numpy array to file."""
        output_dir = Path(destination_path).parent
        if output_dir != Path('.'):
            output_dir.mkdir(parents=True, exist_ok=True)
        
        soundfile.write(
            destination_path,
            audio_array,
            self.sampling_frequency
        )
        return destination_path
    
    def get_file_info(self, filepath):
        """Get information about an audio file."""
        if os.path.exists(filepath):
            size_bytes = os.path.getsize(filepath)
            return {
                'path': filepath,
                'size': size_bytes,
                'size_kb': round(size_bytes / 1024, 2)
            }
        return None


class VoiceSynthesizer:
    """Main synthesizer class for converting text to speech."""
    
    def __init__(self, locale='en-US', compute_device=None):
        self.config_manager = SpeechConfig()
        self.audio_handler = AudioProcessor()
        
        lang_identifier = self.config_manager.get_language_id(locale)
        self.synthesis_pipeline = KPipeline(
            lang_code=lang_identifier,
            device=compute_device
        )
        self.current_locale = locale
    
    def generate_speech(self, text_content, speaker='female_natural'):
        """
        Generate speech audio from text.
        Returns generator of (text, phonemes, audio) tuples.
        """
        speaker_id = self.config_manager.get_speaker_id(speaker)
        
        for grapheme_data, phoneme_data, audio_data in self.synthesis_pipeline(
            text_content, 
            voice=speaker_id
        ):
            yield grapheme_data, phoneme_data, audio_data
    
    def text_to_file(self, text_content, output_location, speaker='female_natural'):
        """
        Convert text to speech and save to file.
        Returns list of created file paths.
        """
        created_files = []
        chunk_index = 0
        
        for _, _, audio_chunk in self.generate_speech(text_content, speaker):
            if chunk_index == 0:
                file_destination = output_location
            else:
                base_path = Path(output_location)
                file_destination = str(
                    base_path.parent / f"{base_path.stem}_{chunk_index}{base_path.suffix}"
                )
            
            saved_path = self.audio_handler.save_audio_data(
                audio_chunk,
                file_destination
            )
            created_files.append(saved_path)
            chunk_index += 1
        
        return created_files


class VoiceFactory:
    """Factory for creating voice synthesizer instances."""
    
    @staticmethod
    def create_synthesizer(locale='en-US', device_type=None):
        """Create a new voice synthesizer instance."""
        return VoiceSynthesizer(locale=locale, compute_device=device_type)
    
    @staticmethod
    def get_available_options():
        """Get all available configuration options."""
        config = SpeechConfig()
        return {
            'locales': config.available_locales(),
            'speakers': config.available_speakers()
        }


def demonstrate_basic_usage():
    """Demonstration of basic voice synthesis."""
    print("Initializing voice synthesizer...")
    
    synth = VoiceFactory.create_synthesizer(locale='en-US')
    
    sample_text = "This is a demonstration of the voice synthesis system."
    output_folder = Path('audio_output')
    output_folder.mkdir(exist_ok=True)
    
    print(f"Converting text: {sample_text}")
    
    result_files = synth.text_to_file(
        text_content=sample_text,
        output_location=str(output_folder / 'demo_output.wav'),
        speaker='female_natural'
    )
    
    print(f"Generated {len(result_files)} audio file(s):")
    for filepath in result_files:
        print(f"  → {filepath}")
    
    options = VoiceFactory.get_available_options()
    print(f"\nAvailable speakers: {len(options['speakers'])}")
    print(f"Supported locales: {len(options['locales'])}")


if __name__ == '__main__':
    demonstrate_basic_usage()
