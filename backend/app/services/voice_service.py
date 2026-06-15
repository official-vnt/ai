import asyncio
import edge_tts
from faster_whisper import WhisperModel

class VoiceService:
    def __init__(self):
        # We will initialize Faster-Whisper with 'large-v3' using CUDA on the RTX 4050
        # For initialization efficiency, we load it only when needed or asynchronously
        self.whisper_model = None
        self.device = "cuda"
        self.compute_type = "float16" # Optimized for RTX 40 series
        self.tts_voice = "en-US-JennyNeural" # Default Edge TTS voice

    def _load_whisper(self):
        if not self.whisper_model:
            print("Loading Faster-Whisper model into VRAM...")
            self.whisper_model = WhisperModel("large-v3", device=self.device, compute_type=self.compute_type)

    def transcribe_audio(self, audio_path: str) -> str:
        self._load_whisper()
        segments, info = self.whisper_model.transcribe(audio_path, beam_size=5)
        text = "".join([segment.text for segment in segments])
        return text

    async def generate_speech(self, text: str, output_path: str):
        communicate = edge_tts.Communicate(text, self.tts_voice)
        await communicate.save(output_path)

voice_service = VoiceService()
