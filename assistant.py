import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import os
import sys
import subprocess

# Initialize recognizer with adjusted settings
listener = sr.Recognizer()
listener.energy_threshold = 4000 
listener.dynamic_energy_threshold = True
listener.pause_threshold = 0.8

try:
    machine = pyttsx3.init()
    machine.setProperty('rate', 150)
    machine.setProperty('volume', 0.9)
except Exception as e:
    print(f"Error initializing TTS engine: {e}")
    sys.exit(1)

def talk(text):
    print(f"Ira: {text}")
    try:
        machine.say(text)
        machine.runAndWait()
    except Exception as e:
        print(f"Error in speech synthesis: {e}")

def test_microphone_detailed():
    print("\n" + "="*60)
    print("🔍 MICROPHONE DIAGNOSTICS")
    print("="*60)
    
    # List all microphones
    print("\n📋 Available Microphones:")
    mic_list = sr.Microphone.list_microphone_names()
    if not mic_list:
        print("❌ No microphones found!")
        return False
    
    for index, name in enumerate(mic_list):
        print(f"  [{index}] {name}")
    
    # Test default microphone
    print(f"\n🎤 Testing Default Microphone...")
    print("   Please speak NOW for 3 seconds...")
    
    try:
        with sr.Microphone() as source:
            print(f"   - Microphone initialized: ✓")
            print(f"   - Energy threshold: {listener.energy_threshold}")
            
            # Get ambient noise level
            print(f"   - Measuring ambient noise (be quiet)...")
            listener.adjust_for_ambient_noise(source, duration=1)
            print(f"   - Adjusted energy threshold: {listener.energy_threshold}")
            
            # Record
            print(f"   - Recording... SPEAK NOW!")
            audio = listener.listen(source, timeout=5, phrase_time_limit=5)
            print(f"   - Audio captured: ✓ (size: {len(audio.frame_data)} bytes)")
            
            # Try to recognize
            print(f"   - Sending to Google Speech API...")
            text = listener.recognize_google(audio, language='en-US')
            print(f"\n✅ SUCCESS! Recognized: '{text}'")
            return True
            
    except sr.WaitTimeoutError:
        print(f"\n❌ TIMEOUT: No speech detected")
        print(f"   Possible issues:")
        print(f"   - Microphone not picking up sound")
        print(f"   - You didn't speak loud/clear enough")
        print(f"   - Wrong microphone selected")
        return False
        
    except sr.UnknownValueError:
        print(f"\n⚠️  Audio captured but NOT UNDERSTOOD")
        print(f"   Possible issues:")
        print(f"   - Background noise too loud")
        print(f"   - Speech not clear enough")
        print(f"   - Accent/pronunciation issues")
        return False
        
    except sr.RequestError as e:
        print(f"\n❌ GOOGLE API ERROR: {e}")
        print(f"   Possible issues:")
        print(f"   - No internet connection")
        print(f"   - Firewall blocking Google API")
        print(f"   - Google API service down")
        return False
        
    except Exception as e:
        print(f"\n❌ UNEXPECTED ERROR: {e}")
        import traceback
        traceback.print_exc()
        return False

def input_instruction():
    global listener
    
    try:
        with sr.Microphone() as source:
            print("\n🎤 Listening...")
            print(f"Current energy threshold: {listener.energy_threshold}")
            
            # Adjust for ambient noise
            print("   Calibrating... (be quiet)")
            listener.adjust_for_ambient_noise(source, duration=0.5)
            print(f"   Adjusted threshold: {listener.energy_threshold}")
            
            # Listen
            print("Ready! Speak now...")
            audio = listener.listen(source, timeout=10, phrase_time_limit=10)
            
            print(f"Audio captured ({len(audio.frame_data)} bytes)")
            print("Processing with Google...")
            
            instruction = listener.recognize_google(audio, language='en-US')
            instruction = instruction.lower()
            
            print(f"✅ You said: '{instruction}'")
            return instruction
            
    except sr.WaitTimeoutError:
        print("⏰ Timeout - no speech detected")
        return ""
    except sr.UnknownValueError:
        print("❓ Could not understand - try speaking louder and clearer")
        return ""
    except sr.RequestError as e:
        print(f"🌐 API Error: {e} - Check internet connection!")
        return ""
    except Exception as e:
        print(f"⚠️ Error: {e}")
        import traceback
        traceback.print_exc()
        return ""

def play_youtube_song(song_name):
    try:
        song_name = song_name.strip()
        if not song_name:
            return False
        
        search_query = song_name.replace(' ', '+')
        youtube_url = f"https://www.youtube.com/results?search_query={search_query}"
        
        talk(f"Opening YouTube to play {song_name}")
        webbrowser.open(youtube_url)
        return True
    except Exception as e:
        print(f"Error playing song: {e}")
        talk("Sorry, I couldn't open YouTube.")
        return False

def search_web(query):
    try:
        search_query = query.replace(' ', '+')
        search_url = f"https://www.google.com/search?q={search_query}"
        webbrowser.open(search_url)
        return True
    except Exception as e:
        print(f"Error searching web: {e}")
        return False

def open_application(app_name):
    app_mapping = {
        'firefox': 'firefox',
        'chrome': 'google-chrome',
        'browser': 'firefox',
        'terminal': 'gnome-terminal',
        'files': 'nautilus',
        'calculator': 'gnome-calculator',
        'settings': 'gnome-control-center',
        'code': 'code',
        'editor': 'gedit',
    }
    
    app_name_lower = app_name.lower()
    
    for key, command in app_mapping.items():
        if key in app_name_lower:
            try:
                subprocess.Popen([command], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                talk(f"Opening {key}")
                return True
            except:
                pass
    
    try:
        subprocess.Popen([app_name_lower], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return True
    except:
        talk(f"Sorry, I couldn't open {app_name}")
        return False

def play_Ira():
    instruction = input_instruction()
    
    if not instruction:
        return
    
    if 'play' in instruction and ('song' in instruction or 'music' in instruction or 'youtube' in instruction):
        song = instruction.replace('play', '').replace('song', '').replace('music', '').replace('youtube', '').strip()
        if song:
            play_youtube_song(song)
        else:
            talk("Please tell me what song to play")
    
    elif 'open' in instruction:
        app = instruction.replace('open', '').strip()
        if app:
            open_application(app)
        else:
            talk("What would you like me to open?")
    
    elif 'time' in instruction:
        current_time = datetime.datetime.now().strftime('%I:%M %p')
        talk(f"The current time is {current_time}")
    
    elif 'date' in instruction:
        current_date = datetime.datetime.now().strftime('%B %d, %Y')
        talk(f"Today's date is {current_date}")
    
    elif 'how are you' in instruction:
        talk("I'm functioning optimally, thank you! How can I assist you?")
    
    elif 'what is your name' in instruction or 'who are you' in instruction:
        talk("I am Irs, your virtual assistant. How may I help you?")
    
    elif 'stop' in instruction or 'exit' in instruction or 'quit' in instruction or 'bye' in instruction:
        talk("Goodbye! Have a great day.")
        sys.exit(0)
    
    elif 'search' in instruction:
        query = instruction.replace('search', '').replace('for', '').strip()
        if query:
            talk(f"Searching for {query}")
            search_web(query)
        else:
            talk("What would you like me to search for?")
    
    elif 'who is' in instruction:
        query = instruction.replace('who is', '').strip()
        if query:
            try:
                info = wikipedia.summary(query, sentences=2)
                print(f"📚 Info: {info}")
                talk(info)
            except wikipedia.exceptions.DisambiguationError:
                talk("There are multiple matches. Please be more specific.")
            except wikipedia.exceptions.PageError:
                talk(f"Searching web for information about {query}")
                search_web(query)
            except Exception:
                talk("I encountered an error while searching.")
        else:
            talk("Who would you like me to search for?")
    
    elif 'what is' in instruction:
        query = instruction.replace('what is', '').strip()
        if query:
            try:
                info = wikipedia.summary(query, sentences=2)
                print(f"📚 Info: {info}")
                talk(info)
            except wikipedia.exceptions.DisambiguationError:
                talk("There are multiple possibilities. Could you be more specific?")
            except wikipedia.exceptions.PageError:
                talk(f"Searching web for information about {query}")
                search_web(query)
            except Exception:
                talk("Error accessing information.")
        else:
            talk("What would you like me to explain?")
    
    elif 'weather' in instruction:
        talk("You can check weather by saying 'search weather in [your city]'")
        city = instruction.replace('weather', '').replace('in', '').strip()
        if city:
            search_web(f"weather in {city}")
    
    elif 'news' in instruction:
        talk("Opening news")
        webbrowser.open("https://news.google.com")
    
    else:
        talk("I'm not sure how to help with that. You can ask me about time, date, play a song, search the web, or open applications.")

if __name__ == "__main__":
    print("=" * 60)
    print("🤖 IRA ASSISTANT - DEBUG MODE")
    print("=" * 60)
    
    # Run diagnostics first
    print("\n⚙️  Running diagnostics...")
    test_result = test_microphone_detailed()
    
    if not test_result:
        print("\n" + "="*60)
        print("⚠️  MICROPHONE TEST FAILED")
        print("="*60)
        print("\nTroubleshooting steps:")
        print("1. Check microphone is plugged in and working")
        print("2. Test with: arecord -d 3 test.wav && aplay test.wav")
        print("3. Check permissions: ls -l /dev/snd/")
        print("4. Verify internet connection: ping google.com")
        print("5. Try different microphone if available")
        print("\nDo you want to continue anyway? (y/n): ", end='')
        
        choice = input().lower()
        if choice != 'y':
            sys.exit(1)
    
    print("\n" + "="*60)
    print("🚀 Starting Assistant...")
    print("="*60)
    
    talk("Hello! I am Ira, your virtual assistant.")
    talk("How can I help you today?")
    
    while True:
        try:
            play_Ira()
        except KeyboardInterrupt:
            print("\n\n👋 Shutting down...")
            talk("Goodbye!")
            break
        except Exception as e:
            print(f"Unexpected error: {e}")
            import traceback
            traceback.print_exc()
            continue