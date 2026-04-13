import asyncio
import sys
from generator import ContentGenerator
from asset_manager import AssetManager
from config import GEMINI_API_KEY
import json

async def main():
    print("CapCut AI Video Automation System")
    print("-" * 40)

    if not GEMINI_API_KEY:
        print("⚠️ Warning: GEMINI_API_KEY not found in environment.")
        print("Please add it to .env or set it as an environment variable.")
        # We can still proceed with audio-only or manual parts, but script gen will fail.

    topic = input("\nEnter video topic (e.g., 'Future of AI'): ").strip()
    if not topic:
        print("Error: Topic cannot be empty.")
        return

    gen = ContentGenerator()

    # 1. Generate Script
    print(f"\n[1/3] Generating script for: {topic}...")
    script_data = await gen.generate_script(topic)
    
    if "error" in script_data:
        print(f"❌ Script Generation Failed: {script_data['error']}")
        return

    print("✅ Script generated successfully!")
    
    # 2. Generate Audio
    print("\n[2/3] Generating TTS audio for each scene...")
    for i, scene in enumerate(script_data['scenes']):
        text = scene['text']
        filename = f"scene_{i+1}_audio"
        audio_path = await gen.generate_audio(text, filename)
        print(f"  - Scene {i+1}: {audio_path}")
        scene['audio_file'] = audio_path

    # Save processed script metadata
    metadata_path = "current_video_metadata.json"
    with open(metadata_path, 'w', encoding='utf-8') as f:
        json.dump(script_data, f, ensure_ascii=False, indent=2)
    
    # 3. Generate CapCut Draft
    print("\n[3/3] Generating CapCut project draft...")
    project_name = input("Enter CapCut project name (default: 'AutoVideo'): ").strip() or "AutoVideo"
    am = AssetManager(metadata_path)
    am.generate_capcut_project(project_name)
    
    print(f"\nAll assets and CapCut project are ready!")
    print(f"Open CapCut and look for project: {project_name}")
    print("For final export (bypass Pro), refer to bypass_guide.md.")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        sys.exit(0)
