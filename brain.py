from voice_assistant import VoiceAssistant
import time

va = VoiceAssistant()

print("Say 'Jarvis' to activate me.")

active = False
last_active_time = 0
silent_count = 0

while True:
    text = va.listen()

    if not text:
        continue

    text = text.lower().strip()

    # Wake word detection
    if not active and ("jarvis" in text or "jarvis, wake up" in text):
        active = True
        last_active_time = time.time()
        va.speak("Yes sir")

        # Remove wake word so command can be processed if attached
        cleaned_text = text.replace("jarvis", "").replace("wake up", "").strip()
        if cleaned_text:
            va.reply(cleaned_text)

    # Active mode
    elif active:
        # Check for timeout
        if time.time() - last_active_time > 10:
            active = False
            va.speak("Jarvis is now sleeping.")
            continue
        
        if not text:
            silent_count += 1
            if silent_count >= 3:
                va.speak("I haven't heard anything for a while. Going back to sleep.")
                silent_count = 0
            continue
        else:
            silent_count = 0
        last_active_time = time.time()  # Reset timer
        va.reply(text)

    else:
        print("Wake word not detected. Listening again...")
