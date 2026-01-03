from gtts import gTTS
from playsound import playsound

audio="speech.mp3"
language='en'
text='I am V.Sowmya Sree. My father name is Kondaiah. My mother name is Padmavathi. I have one brother is name is Chethan Kumar'
s=gTTS(text=text, lang=language, slow =False)
s.save(audio)
playsound(audio)
print("--audio is playing--")
