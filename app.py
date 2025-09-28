from flask import Flask, render_template, request, jsonify
import speech_recognition as sr
import os
from pydub import AudioSegment

app = Flask(__name__)

# Ensure a temporary directory exists for audio files
if not os.path.exists("temp"):
    os.makedirs("temp")

@app.route('/')
def index():
    """Renders the main page."""
    return render_template('index.html')

@app.route('/transcribe', methods=['POST'])
def transcribe_audio():
    """Receives audio, converts it, transcribes it, and returns the text."""
    if 'audio' not in request.files:
        return jsonify({'error': 'No audio file found'}), 400

    audio_file = request.files['audio']
    
    # Define paths for temporary files
    raw_path = os.path.join("temp", "raw_audio.tmp")
    wav_path = os.path.join("temp", "converted_audio.wav")
    
    audio_file.save(raw_path)

    text = ""
    error = None

    try:
        # Convert audio to a proper WAV format using pydub
        sound = AudioSegment.from_file(raw_path)
        sound.export(wav_path, format="wav")

        # Now use the converted WAV file for recognition
        r = sr.Recognizer()
        with sr.AudioFile(wav_path) as source:
            audio_data = r.record(source)
            # Recognize speech using Whisper in Arabic
            text = r.recognize_whisper(audio_data, model="small", language="arabic")
            
    except sr.UnknownValueError:
        error = "Whisper could not understand the audio."
    except sr.RequestError as e:
        error = f"Whisper service error; {e}"
    except Exception as e:
        # Catch other potential errors (e.g., from pydub)
        error = f"An unexpected error occurred: {str(e)}"
    finally:
        # Clean up the temporary files
        if os.path.exists(raw_path):
            os.remove(raw_path)
        if os.path.exists(wav_path):
            os.remove(wav_path)

    if error:
        return jsonify({'error': error}), 500
    else:
        return jsonify({'text': text})

if __name__ == '__main__':
    app.run(debug=True)