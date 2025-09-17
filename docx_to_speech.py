#!/usr/bin/env python3
"""
Text-to-Speech Application for DOCX Files
Converts DOCX files to MP3 with English (Indian accent) female voice and paragraph pauses
"""

import os
import sys
import time
from docx import Document
from gtts import gTTS
from pydub import AudioSegment
from pydub.silence import generate_silence
import pygame
import re

class DocxToSpeechConverter:
    def __init__(self):
        self.voice_lang = 'en-IN'  # English (India) - Indian female voice
        self.slow_speed = False
        self.pause_duration = 500  # 0.5 seconds in milliseconds
        pygame.mixer.init()
        
    def clean_text(self, text):
        """Clean text for better speech synthesis"""
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        # Remove special characters that might cause issues
        text = re.sub(r'[^\w\s\.\,\!\?\;\:\-\(\)]', '', text)
        return text
    
    def extract_paragraphs(self, docx_path):
        """Extract paragraphs from DOCX file"""
        try:
            doc = Document(docx_path)
            paragraphs = []
            
            for paragraph in doc.paragraphs:
                if paragraph.text.strip():  # Only non-empty paragraphs
                    cleaned_text = self.clean_text(paragraph.text)
                    if cleaned_text:
                        paragraphs.append(cleaned_text)
            
            return paragraphs
        except Exception as e:
            print(f"Error reading DOCX file {docx_path}: {e}")
            return []
    
    def text_to_speech(self, text, output_file):
        """Convert text to speech using gTTS"""
        try:
            tts = gTTS(text=text, lang=self.voice_lang, slow=self.slow_speed)
            tts.save(output_file)
            return True
        except Exception as e:
            print(f"Error converting text to speech: {e}")
            return False
    
    def create_pause_audio(self, duration_ms):
        """Create a pause audio segment"""
        return AudioSegment.silent(duration=duration_ms)
    
    def combine_audio_files(self, audio_files, output_file):
        """Combine multiple audio files with pauses between them"""
        try:
            combined = AudioSegment.empty()
            pause = self.create_pause_audio(self.pause_duration)
            
            for i, audio_file in enumerate(audio_files):
                # Load the audio file
                audio = AudioSegment.from_mp3(audio_file)
                combined += audio
                
                # Add pause after each paragraph except the last one
                if i < len(audio_files) - 1:
                    combined += pause
            
            # Export the combined audio
            combined.export(output_file, format="mp3")
            return True
        except Exception as e:
            print(f"Error combining audio files: {e}")
            return False
    
    def convert_docx_to_mp3(self, docx_path):
        """Convert a single DOCX file to MP3"""
        try:
            # Extract paragraphs
            paragraphs = self.extract_paragraphs(docx_path)
            if not paragraphs:
                print(f"No paragraphs found in {docx_path}")
                return False
            
            print(f"Found {len(paragraphs)} paragraphs in {docx_path}")
            
            # Create temporary directory for individual paragraph audio files
            temp_dir = "temp_audio"
            os.makedirs(temp_dir, exist_ok=True)
            
            # Convert each paragraph to speech
            audio_files = []
            for i, paragraph in enumerate(paragraphs):
                temp_audio_file = os.path.join(temp_dir, f"paragraph_{i}.mp3")
                print(f"Converting paragraph {i+1}/{len(paragraphs)}...")
                
                if self.text_to_speech(paragraph, temp_audio_file):
                    audio_files.append(temp_audio_file)
                else:
                    print(f"Failed to convert paragraph {i+1}")
                    return False
            
            # Generate output filename
            base_name = os.path.splitext(os.path.basename(docx_path))[0]
            output_file = f"{base_name}_speech.mp3"
            
            # Combine all audio files with pauses
            print("Combining audio files with pauses...")
            if self.combine_audio_files(audio_files, output_file):
                print(f"Successfully created {output_file}")
                
                # Clean up temporary files
                for audio_file in audio_files:
                    try:
                        os.remove(audio_file)
                    except:
                        pass
                try:
                    os.rmdir(temp_dir)
                except:
                    pass
                
                return True
            else:
                print("Failed to combine audio files")
                return False
                
        except Exception as e:
            print(f"Error converting {docx_path}: {e}")
            return False
    
    def play_audio(self, audio_file):
        """Play the generated audio file"""
        try:
            pygame.mixer.music.load(audio_file)
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(10)
        except Exception as e:
            print(f"Error playing audio: {e}")
    
    def find_docx_files(self, directory="."):
        """Find all DOCX files in the specified directory"""
        docx_files = []
        for file in os.listdir(directory):
            if file.lower().endswith('.docx'):
                docx_files.append(os.path.join(directory, file))
        return docx_files
    
    def process_all_docx_files(self, directory="."):
        """Process all DOCX files in the specified directory"""
        docx_files = self.find_docx_files(directory)
        
        if not docx_files:
            print("No DOCX files found in the current directory.")
            return
        
        print(f"Found {len(docx_files)} DOCX files to process:")
        for docx_file in docx_files:
            print(f"  - {os.path.basename(docx_file)}")
        
        print("\nStarting conversion process...")
        
        success_count = 0
        for docx_file in docx_files:
            print(f"\nProcessing: {os.path.basename(docx_file)}")
            if self.convert_docx_to_mp3(docx_file):
                success_count += 1
        
        print(f"\nConversion complete! Successfully processed {success_count}/{len(docx_files)} files.")
        
        if success_count > 0:
            print("\nGenerated MP3 files:")
            for docx_file in docx_files:
                base_name = os.path.splitext(os.path.basename(docx_file))[0]
                mp3_file = f"{base_name}_speech.mp3"
                if os.path.exists(mp3_file):
                    print(f"  - {mp3_file}")

def main():
    """Main function to run the text-to-speech application"""
    print("=== DOCX to MP3 Text-to-Speech Converter ===")
    print("English (Indian accent) Female Voice with Paragraph Pauses")
    print("=" * 50)
    
    converter = DocxToSpeechConverter()
    
    # Check if command line argument is provided
    if len(sys.argv) > 1:
        # Process specific file
        docx_file = sys.argv[1]
        if os.path.exists(docx_file) and docx_file.lower().endswith('.docx'):
            print(f"Processing single file: {docx_file}")
            converter.convert_docx_to_mp3(docx_file)
        else:
            print(f"Error: {docx_file} is not a valid DOCX file.")
    else:
        # Process all DOCX files in current directory
        print("Processing all DOCX files in current directory...")
        converter.process_all_docx_files()
    
    print("\nDone!")

if __name__ == "__main__":
    main()