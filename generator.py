import asyncio
import edge_tts
import google.generativeai as genai
from config import GEMINI_API_KEY, ASSETS_DIR, SCRIPTS_DIR
import json
import os

class ContentGenerator:
    def __init__(self):
        # Debug: check if key is loaded
        # print(f"DEBUG: GEMINI_API_KEY loaded: {bool(GEMINI_API_KEY)}")
        if GEMINI_API_KEY:
            genai.configure(api_key=GEMINI_API_KEY)
            self.model = genai.GenerativeModel('gemini-1.5-flash')
        else:
            self.model = None

    async def generate_script(self, topic):
        """Generates a 60s shorts script with scenes and prompts."""
        if not self.model:
            return "Error: GEMINI_API_KEY not set."

        prompt = f"""
        Create a 60-second vertical video (Shorts/TikTok) script for the topic: '{topic}'.
        Return the result in JSON format ONLY.
        Structure:
        {{
            "title": "Video title",
            "scenes": [
                {{
                    "text": "Spoken narration text",
                    "image_prompt": "Detailed visual description for AI image generation",
                    "duration": 5
                }}
            ]
        }}
        Make it engaging and high-retention.
        """
        response = self.model.generate_content(prompt)
        try:
            # Clean up potential markdown formatting in response
            content = response.text.strip()
            if content.startswith("```json"):
                content = content[7:-3].strip()
            return json.loads(content)
        except Exception as e:
            return {{"error": str(e), "raw": response.text}}

    async def generate_audio(self, text, filename, voice="ko-KR-SunHiNeural"):
        """Generates audio using Edge TTS."""
        output_path = ASSETS_DIR / f"{filename}.mp3"
        communicate = edge_tts.Communicate(text, voice)
        await communicate.save(output_path)
        return str(output_path)

# Example usage
if __name__ == "__main__":
    async def test():
        gen = ContentGenerator()
        # Script generation requires API key, skipping in local test if not set
        if GEMINI_API_KEY:
            script = await gen.generate_script("AI technology in 2026")
            print(json.dumps(script, indent=2))
        
        # Audio generation (no key required)
        print("Generating test audio...")
        path = await gen.generate_audio("안녕하세요. 캡컷 자동화 테스트입니다.", "test_audio")
        print(f"Audio saved to: {path}")

    asyncio.run(test())
