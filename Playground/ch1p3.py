# Install an external module and use it to perform an operation of your interest


# gtts is used to convert text to speech. 
# It is a Python library and CLI tool to interface with Google Translate's text-to-speech API.
from gtts import gTTS

tts = gTTS("hey you disgusting shit, mi chusso?", lang="ko")
tts.save("hello.mp3")
