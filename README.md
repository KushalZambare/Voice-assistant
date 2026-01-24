# Ira - AI Virtual Assistant

A Python-based voice-controlled virtual assistant that uses speech recognition and text-to-speech to interact with users. Ira can perform various tasks including web searches, playing music, opening applications, providing information, and more.

## Features

- 🎤 **Voice Input**: Speech recognition using Google Speech API
- 🔊 **Voice Output**: Text-to-speech responses
- 🌐 **Web Search**: Search the web and open results
- 🎵 **Music Playback**: Play songs on YouTube
- 🚀 **Application Launcher**: Open applications by voice command
- 📅 **Time & Date**: Get current time and date
- 📚 **Information Lookup**: Search Wikipedia for information
- 📰 **News**: Quick access to news websites
- 🔍 **Microphone Diagnostics**: Built-in diagnostics to test microphone setup

## Requirements

- Python 3.7+
- Linux-based OS (uses GNOME applications)
- Internet connection (for API calls and web search)
- Working microphone
- Active speakers/headphones

## Installation

1. Clone or download the project:
```bash
cd ai-super-assistant
```

2. Install required Python packages:
```bash
pip install speech_recognition pyttsx3 wikipedia
```

3. Install system dependencies (for Linux):
```bash
sudo apt-get install python3-pyaudio
```

4. (Optional) Install Google Chrome for better web browsing support:
```bash
sudo apt-get install google-chrome-stable
```

## Usage

Run the assistant:
```bash
python3 assistant.py
```

The assistant will:
1. Run microphone diagnostics to test your setup
2. Display available microphones
3. Perform a test recording
4. Start listening for commands

## Voice Commands

### General Commands
- "What is your name?" / "Who are you?" → Introduces itself
- "How are you?" → Status check
- "Exit" / "Stop" / "Quit" / "Bye" → Shuts down the assistant

### Time & Date
- "What time is it?" → Provides current time
- "What's the date?" → Provides current date

### Music & Media
- "Play [song name]" → Opens YouTube with song search
- "Play music [artist/song]" → Opens YouTube

### Web Browsing
- "Search for [query]" → Performs Google search
- "News" → Opens Google News

### Information
- "Who is [person]?" → Looks up information on Wikipedia
- "What is [topic]?" → Searches for information
- "Weather in [city]" → Opens weather search

### Applications
- "Open [application]" → Launches an application

**Supported applications**: Firefox, Chrome, Terminal, Files, Calculator, Settings, VS Code, Text Editor, and many more.

## Troubleshooting

### Microphone Not Working

1. Check if microphone is plugged in:
```bash
arecord -d 3 test.wav && aplay test.wav
```

2. Check microphone permissions:
```bash
ls -l /dev/snd/
```

3. List available microphones:
```bash
python3 -c "import speech_recognition as sr; print(sr.Microphone.list_microphone_names())"
```

### Google API Connection Issues

- Verify internet connection:
```bash
ping google.com
```

- Check firewall settings that might block API calls

### Speech Not Recognized

- Speak clearly and at a normal volume
- Reduce background noise
- Ensure proper microphone input level

## Configuration

Edit these settings in `assistant.py` to customize:

```python
listener.energy_threshold = 4000      # Microphone sensitivity
listener.pause_threshold = 0.8        # Pause detection threshold
machine.setProperty('rate', 150)      # Speech speed
machine.setProperty('volume', 0.9)    # Speech volume
```

## Project Structure

```
ai-super-assistant/
├── assistant.py       # Main assistant script
└── README.md         # This file
```

## Dependencies

- **speech_recognition**: Speech-to-text using Google API
- **pyttsx3**: Text-to-speech engine
- **wikipedia**: Wikipedia information lookup
- **webbrowser**: Built-in Python module for web browsing

## System Requirements

- CPU: Any modern processor
- RAM: 512MB minimum
- Storage: ~100MB for dependencies
- OS: Linux (optimized for GNOME desktop)

## Limitations

- Requires internet connection for Google Speech API
- Speech recognition accuracy depends on audio quality
- Limited to Linux GNOME applications
- No offline speech recognition available

## Future Enhancements

- Support for more operating systems (Windows, macOS)
- Offline speech recognition
- Integration with more services (calendar, email, weather APIs)
- Custom wake word detection
- Learning from user interactions
- Multi-language support

## License

This project is provided as-is for personal use.

## Notes

- The assistant is named "Ira" (not "Iris" as mentioned in code)
- First time setup will test your microphone configuration
- Audio processing happens locally; transcription is sent to Google
- The assistant runs in a continuous loop until you say "exit" or "quit"

## Support

For issues or questions, check the troubleshooting section above or verify all dependencies are properly installed.
