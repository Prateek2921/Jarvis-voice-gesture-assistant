from voice_assistant import VoiceAssistant

va = VoiceAssistant()
text = va.listen()
va.reply(text)  