"""
Demonstration scripts showing various capabilities of the voice synthesis system.
"""

from voice_engine import VoiceFactory, VoiceSynthesizer, AudioProcessor
from pathlib import Path
import time


class DemoRunner:
    """Manages execution of demonstration scenarios."""
    
    def __init__(self):
        self.output_directory = Path('audio_output')
        self.output_directory.mkdir(exist_ok=True)
        self.audio_proc = AudioProcessor()
    
    def print_separator(self, title):
        """Print a formatted section separator."""
        print("\n" + "=" * 70)
        print(f"  {title}")
        print("=" * 70)
    
    def demo_single_voice(self):
        """Demonstrate single voice synthesis."""
        self.print_separator("Demo 1: Single Voice Synthesis")
        
        synthesizer = VoiceFactory.create_synthesizer(locale='en-US')
        
        content = "Welcome to the AI voice synthesis demonstration. This technology converts text into natural speech."
        
        print(f"Text: {content}")
        print("Speaker: female_natural")
        
        output_path = self.output_directory / 'single_voice_demo.wav'
        files = synthesizer.text_to_file(
            text_content=content,
            output_location=str(output_path),
            speaker='female_natural'
        )
        
        self._show_results(files)
    
    def demo_multiple_speakers(self):
        """Demonstrate different speaker voices."""
        self.print_separator("Demo 2: Multiple Speaker Comparison")
        
        content = "Each speaker has unique vocal characteristics and tone."
        speakers_to_test = [
            'female_natural',
            'male_deep',
            'female_professional',
            'male_versatile'
        ]
        
        synthesizer = VoiceFactory.create_synthesizer(locale='en-US')
        
        for speaker_name in speakers_to_test:
            print(f"\nGenerating with speaker: {speaker_name}")
            output_path = self.output_directory / f'speaker_{speaker_name}.wav'
            
            files = synthesizer.text_to_file(
                text_content=content,
                output_location=str(output_path),
                speaker=speaker_name
            )
            
            self._show_results(files, verbose=False)
    
    def demo_british_accent(self):
        """Demonstrate British English variants."""
        self.print_separator("Demo 3: British English Accent")
        
        synthesizer = VoiceFactory.create_synthesizer(locale='en-GB')
        
        content = "British English pronunciation differs from American English in several ways."
        
        british_speakers = ['british_female_elegant', 'british_male_formal']
        
        for speaker_name in british_speakers:
            print(f"\nSpeaker: {speaker_name}")
            output_path = self.output_directory / f'{speaker_name}_demo.wav'
            
            files = synthesizer.text_to_file(
                text_content=content,
                output_location=str(output_path),
                speaker=speaker_name
            )
            
            self._show_results(files, verbose=False)
    
    def demo_extended_content(self):
        """Demonstrate synthesis of longer text content."""
        self.print_separator("Demo 4: Extended Content Synthesis")
        
        long_content = """
        Voice synthesis technology has advanced significantly in recent years.
        Modern systems can produce highly natural and expressive speech.
        This demonstration shows how longer passages are handled effectively.
        The system processes text and converts it into audio format.
        Quality remains consistent throughout the entire passage.
        """
        
        synthesizer = VoiceFactory.create_synthesizer(locale='en-US')
        
        print(f"Text length: {len(long_content)} characters")
        print("Speaker: female_professional")
        
        output_path = self.output_directory / 'extended_content.wav'
        files = synthesizer.text_to_file(
            text_content=long_content.strip(),
            output_location=str(output_path),
            speaker='female_professional'
        )
        
        self._show_results(files)
    
    def demo_multilingual(self):
        """Demonstrate multiple language support."""
        self.print_separator("Demo 5: Multilingual Capabilities")
        
        test_cases = [
            ('en-US', 'Hello, this is a test in American English.', 'english_us.wav'),
            ('en-GB', 'Greetings, this is British English.', 'english_gb.wav'),
        ]
        
        for locale, text, filename in test_cases:
            print(f"\nLocale: {locale}")
            print(f"Text: {text}")
            
            synthesizer = VoiceFactory.create_synthesizer(locale=locale)
            output_path = self.output_directory / filename
            
            files = synthesizer.text_to_file(
                text_content=text,
                output_location=str(output_path),
                speaker='female_natural'
            )
            
            self._show_results(files, verbose=False)
    
    def _show_results(self, file_list, verbose=True):
        """Display information about generated files."""
        for filepath in file_list:
            info = self.audio_proc.get_file_info(filepath)
            if info:
                if verbose:
                    print(f"  ✓ Created: {info['path']}")
                    print(f"    Size: {info['size_kb']} KB")
                else:
                    print(f"  ✓ {info['path']} ({info['size_kb']} KB)")
    
    def show_capabilities(self):
        """Display system capabilities."""
        self.print_separator("System Capabilities")
        
        options = VoiceFactory.get_available_options()
        
        print("\nSupported Locales:")
        for locale in options['locales']:
            print(f"  • {locale}")
        
        print("\nAvailable Speakers:")
        for speaker in options['speakers']:
            print(f"  • {speaker}")
        
        print(f"\nTotal: {len(options['speakers'])} speakers across {len(options['locales'])} locales")
    
    def run_all_demos(self):
        """Execute all demonstration scenarios."""
        print("\n" + "=" * 70)
        print("  AI VOICE SYNTHESIS - DEMONSTRATION SUITE")
        print("  Open-Source Text-to-Speech Technology")
        print("=" * 70)
        
        self.show_capabilities()
        
        demos = [
            self.demo_single_voice,
            self.demo_multiple_speakers,
            self.demo_british_accent,
            self.demo_extended_content,
            self.demo_multilingual
        ]
        
        for demo_func in demos:
            try:
                demo_func()
                time.sleep(0.5)  # Brief pause between demos
            except Exception as error:
                print(f"\n⚠ Error in {demo_func.__name__}: {error}")
        
        self.print_separator("Demonstration Complete")
        print(f"\nAll audio files saved to: {self.output_directory.absolute()}")
        print("\nNote: For additional language support, install optional packages:")
        print("  • Japanese: pip install misaki[ja]")
        print("  • Chinese: pip install misaki[zh]")
        print("  • Other languages: install espeak-ng system package")


def main():
    """Main entry point for demonstrations."""
    runner = DemoRunner()
    runner.run_all_demos()


if __name__ == '__main__':
    main()
