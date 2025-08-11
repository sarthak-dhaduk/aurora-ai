import whisper
import warnings
warnings.filterwarnings("ignore", message="FP16 is not supported on CPU")
m = whisper.load_model("medium")  # Options: tiny, base, small, medium, large
result = m.transcribe("tests/Recording.m4a")
print(result["text"])
