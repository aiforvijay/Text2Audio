DOCX to MP3 Text-to-Speech Converter 

A Python application that converts DOCX files to MP3 audio using an Indian female voice with automatic pauses between paragraphs. 
Features 

     Converts DOCX files to MP3 format
     Uses Indian female voice (Hindi accent)
     Automatically adds 0.5-second pauses between paragraphs
     Handles large documents (up to 100+ pages)
     Processes multiple DOCX files in a directory
     Cleans text for better speech synthesis
     Easy to use command-line interface
     
Requirements 

     Python 3.7 or higher
     Internet connection (for Google Text-to-Speech API)
     

Installation 

    Navigate to the application directory: 
    bash
1 cd text-to-speech-app

Install the required packages: 
bash
1 pip install -r requirements.txt

Usage 
Processing All DOCX Files in Current Directory 

    Place your DOCX files (e.g., "Chapter 1.docx", "Chapter 2.docx", etc.) in the same directory as the script. 
     
    Run the application: 
    bash
     
1 python docx_to_speech.py
     
    The application will: 
         Find all DOCX files in the current directory
         Extract text paragraph by paragraph
         Convert each paragraph to speech using Indian female voice
         Add 0.5-second pauses between paragraphs
         Save the output as MP3 files (e.g., "Chapter 1_speech.mp3")

Processing a Single DOCX File 

To process a specific DOCX file: 
bash
1 python docx_to_speech.py "Chapter 1.docx"
 
Output 

The application will generate MP3 files with the same name as the input DOCX files, but with "_speech" appended. For example: 

     "Chapter 1.docx" → "Chapter 1_speech.mp3"
     "Chapter 2.docx" → "Chapter 2_speech.mp3"
     

Voice Characteristics 

     Language: Hindi (India)
     Voice: Female (similar to "Ishani (F)" from Murf.ai)
     Speed: Normal (comfortable pace)
     Pauses: 0.5 seconds between paragraphs
     

File Processing 

The application handles: 

     Large DOCX files (100+ pages)
     Multiple paragraphs per document
     Text cleaning for better speech synthesis
     Automatic paragraph detection
     Temporary file management
     

Error Handling 

The application includes comprehensive error handling for: 

     Invalid DOCX files
     Text-to-speech conversion failures
     Audio processing errors
     File I/O issues
     

Troubleshooting 
Common Issues 

    No DOCX files found: Make sure your DOCX files are in the same directory as the script. 

    Internet connection required: The application uses Google's Text-to-Speech API, which requires an internet connection. 

    Audio playback issues: If you encounter audio playback problems, ensure your system has audio drivers properly installed. 

    Large file processing: For very large files, the processing may take some time. Please be patient. 

Dependencies 

If you encounter any dependency issues, try installing the packages individually: 
bash
1 pip install python-docx gTTS pydub pygame pyttsx3
 
 Customization 

You can modify the following parameters in the script: 

     voice_lang: Change the language/voice (default: 'hi-IN' for Hindi)
     pause_duration: Adjust pause duration between paragraphs (default: 500ms)
     slow_speed: Set to True for slower speech (default: False)
     
Example 
bash

1 # Process all DOCX files
2 python docx_to_speech.py
3
4 # Process a specific file
5 python docx_to_speech.py "My Document.docx"
6
7 # Process files with spaces in names
8 python docx_to_speech.py "Chapter 1 - Introduction.docx"

Limitations 

     Requires internet connection for text-to-speech conversion
     Uses Google's free TTS API (rate limits may apply)
     Audio quality depends on Google's TTS service
     Maximum text length per API call may be limited for very long paragraphs
     

Support 

For issues or questions, please check the error messages in the console output. The application provides detailed logging for troubleshooting. 