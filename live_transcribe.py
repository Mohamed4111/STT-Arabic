import speech_recognition as sr

def main():
    """
    Captures audio from the microphone and transcribes it using Whisper in Arabic.
    """
    # Initialize the recognizer
    r = sr.Recognizer()

    # Use the default microphone as the audio source
    with sr.Microphone() as source:
        print("جاري ضبط الضوضاء المحيطة... يرجى الانتظار.")
        # Listen for 1 second to adjust for ambient noise
        r.adjust_for_ambient_noise(source)
        
        print("تحدث الآن! (أو قل 'توقف' للخروج)")

        while True:
            try:
                # Listen for audio from the microphone
                audio = r.listen(source)

                # Recognize speech using Whisper in Arabic
                # You can choose different models like "tiny", "base", "small", "medium", "large"
                text = r.recognize_whisper(audio, model="base", language="arabic")
                
                # The output needs to be handled correctly for Arabic text in some terminals
                print(f"يعتقد ويسبر أنك قلت: {text}")

                # Check for a stop command in Arabic
                if "توقف" in text:
                    print("جاري إيقاف النسخ.")
                    break

            except sr.UnknownValueError:
                print("لم يتمكن ويسبر من فهم الصوت")
            except sr.RequestError as e:
                print(f"تعذر طلب النتائج من ويسبر؛ {e}")
            except KeyboardInterrupt:
                print("تمت المقاطعة بواسطة المستخدم. جار الخروج.")
                break

if __name__ == "__main__":
    main()