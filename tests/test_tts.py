from TTS.api import TTS

# Pick a pre-trained model from Coqui
tts = TTS(model_name="tts_models/en/ljspeech/tacotron2-DDC")

# Convert text to speech and save it as a file
tts.tts_to_file(
    text="Hello Sarthak, Aurora at your service.",
    file_path="out.wav"
)

print("TTS complete. Check the 'out.wav' file.")
