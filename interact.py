"""
Interactive command-line application for voice synthesis.
"""

import sys
import argparse
from pathlib import Path
from voice_engine import VoiceFactory, SpeechConfig


class CommandLineInterface:
    """Handles command-line interactions for voice synthesis."""
    
    def __init__(self):
        self.config = SpeechConfig()
        self.parser = self._build_argument_parser()
    
    def _build_argument_parser(self):
        """Construct the argument parser with all options."""
        parser = argparse.ArgumentParser(
            prog='voice-synth',
            description='AI Voice Synthesis - Convert text to natural speech',
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog=self._get_usage_examples()
        )
        
        # Input source group
        input_options = parser.add_mutually_exclusive_group()
        input_options.add_argument(
            'content',
            nargs='?',
            help='Text content to synthesize'
        )
        input_options.add_argument(
            '--input-file',
            metavar='FILE',
            help='Read text from file'
        )
        
        # Output configuration
        parser.add_argument(
            '--output',
            '-o',
            default='audio_output/speech.wav',
            metavar='PATH',
            help='Output file path (default: audio_output/speech.wav)'
        )
        
        # Voice configuration
        parser.add_argument(
            '--speaker',
            '-s',
            default='female_natural',
            metavar='NAME',
            help='Speaker voice name (default: female_natural)'
        )
        
        parser.add_argument(
            '--locale',
            '-l',
            default='en-US',
            metavar='CODE',
            help='Language locale code (default: en-US)'
        )
        
        # Hardware configuration
        parser.add_argument(
            '--device',
            choices=['cpu', 'cuda', 'mps'],
            metavar='TYPE',
            help='Computation device (cpu, cuda, mps)'
        )
        
        # Information commands
        parser.add_argument(
            '--list-speakers',
            action='store_true',
            help='Show all available speaker voices'
        )
        
        parser.add_argument(
            '--list-locales',
            action='store_true',
            help='Show all supported language locales'
        )
        
        parser.add_argument(
            '--show-info',
            action='store_true',
            help='Display system information'
        )
        
        return parser
    
    def _get_usage_examples(self):
        """Return formatted usage examples."""
        return """
Examples:
  Basic synthesis:
    python interact.py "Hello world" -o greeting.wav
  
  Specific speaker:
    python interact.py "Good morning" -s male_deep -o morning.wav
  
  British accent:
    python interact.py "Hello there" -l en-GB -s british_male_formal
  
  From file:
    python interact.py --input-file story.txt -o story.wav
  
  List options:
    python interact.py --list-speakers
    python interact.py --list-locales
"""
    
    def display_speaker_list(self):
        """Print all available speakers."""
        print("Available Speakers:")
        print("-" * 50)
        for speaker_name in self.config.available_speakers():
            speaker_id = self.config.get_speaker_id(speaker_name)
            print(f"  {speaker_name:30} → {speaker_id}")
    
    def display_locale_list(self):
        """Print all supported locales."""
        print("Supported Locales:")
        print("-" * 50)
        for locale in self.config.available_locales():
            lang_id = self.config.get_language_id(locale)
            print(f"  {locale:15} → {lang_id}")
    
    def display_system_info(self):
        """Print system capabilities."""
        options = VoiceFactory.get_available_options()
        print("System Information:")
        print("-" * 50)
        print(f"Speakers available: {len(options['speakers'])}")
        print(f"Locales supported: {len(options['locales'])}")
        print("\nQuick start:")
        print("  1. python voice_engine.py     # Run basic demo")
        print("  2. python demonstrate.py      # Run all examples")
        print("  3. python interact.py --help  # Show this interface help")
    
    def read_text_from_file(self, filepath):
        """Load text content from a file."""
        try:
            file_path = Path(filepath)
            content = file_path.read_text(encoding='utf-8').strip()
            print(f"Loaded {len(content)} characters from {filepath}")
            return content
        except FileNotFoundError:
            print(f"Error: File not found - {filepath}", file=sys.stderr)
            return None
        except Exception as error:
            print(f"Error reading file: {error}", file=sys.stderr)
            return None
    
    def process_synthesis_request(self, args):
        """Handle the synthesis request with given arguments."""
        # Get text content
        if args.input_file:
            text_content = self.read_text_from_file(args.input_file)
            if text_content is None:
                return 1
        elif args.content:
            text_content = args.content
        else:
            print("Error: No text provided", file=sys.stderr)
            self.parser.print_help()
            return 1
        
        if not text_content:
            print("Error: Empty text content", file=sys.stderr)
            return 1
        
        # Initialize synthesizer
        print(f"\nInitializing synthesizer...")
        print(f"  Locale: {args.locale}")
        print(f"  Speaker: {args.speaker}")
        if args.device:
            print(f"  Device: {args.device}")
        
        try:
            synthesizer = VoiceFactory.create_synthesizer(
                locale=args.locale,
                device_type=args.device
            )
        except Exception as error:
            print(f"Initialization failed: {error}", file=sys.stderr)
            return 1
        
        # Perform synthesis
        preview_text = text_content[:60]
        if len(text_content) > 60:
            preview_text += "..."
        print(f"\nSynthesizing: '{preview_text}'")
        
        try:
            output_files = synthesizer.text_to_file(
                text_content=text_content,
                output_location=args.output,
                speaker=args.speaker
            )
            
            print(f"\n✓ Success! Created {len(output_files)} file(s):")
            for file_path in output_files:
                file_size = Path(file_path).stat().st_size
                print(f"  → {file_path} ({file_size:,} bytes)")
            
            return 0
            
        except Exception as error:
            print(f"\nSynthesis error: {error}", file=sys.stderr)
            print("\nTroubleshooting:", file=sys.stderr)
            print("  • Ensure dependencies are installed: pip install -r requirements.txt", file=sys.stderr)
            print("  • For non-English: install language-specific packages", file=sys.stderr)
            print("  • Try --device cpu if experiencing hardware issues", file=sys.stderr)
            return 1
    
    def execute(self, arguments=None):
        """Main execution method."""
        args = self.parser.parse_args(arguments)
        
        # Handle information requests
        if args.list_speakers:
            self.display_speaker_list()
            return 0
        
        if args.list_locales:
            self.display_locale_list()
            return 0
        
        if args.show_info:
            self.display_system_info()
            return 0
        
        # Process synthesis request
        return self.process_synthesis_request(args)


def main():
    """Entry point for CLI application."""
    interface = CommandLineInterface()
    exit_code = interface.execute()
    sys.exit(exit_code)


if __name__ == '__main__':
    main()
