import json
import uuid
import time
from pathlib import Path
from config import CAPCUT_DRAFT_PATH

class CapCutDraftGenerator:
    def __init__(self, project_name="AutoVideo"):
        self.project_name = project_name
        self.project_id = str(uuid.uuid4())
        self.draft_dir = CAPCUT_DRAFT_PATH / self.project_name
        
    def create_basic_skeleton(self):
        """Creates a minimal draft_content.json structure."""
        return {
            "version": 7,
            "duration": 0,
            "fps": 30,
            "tracks": [],
            "materials": {
                "videos": [],
                "audios": [],
                "texts": []
            },
            "canvas_config": {
                "ratio": "9:16",
                "width": 1080,
                "height": 1920
            }
        }

    def add_video_segment(self, content, file_path, start_time=0, duration=5000000):
        """Adds a video/image segment to the timeline. Duration in microseconds."""
        clip_id = str(uuid.uuid4())
        material_id = str(uuid.uuid4())
        
        # Add to materials
        content["materials"]["videos"].append({
            "id": material_id,
            "path": str(file_path),
            "type": "video" if file_path.suffix.lower() in [".mp4", ".mov"] else "image",
            "duration": duration
        })
        
        # Ensure a video track exists
        if not content["tracks"] or content["tracks"][0]["type"] != "video":
            content["tracks"].insert(0, {"id": str(uuid.uuid4()), "type": "video", "segments": []})
            
        # Add to track segment
        content["tracks"][0]["segments"].append({
            "id": clip_id,
            "material_id": material_id,
            "target_timerange": {"start": start_time, "duration": duration},
            "source_timerange": {"start": 0, "duration": duration}
        })
        return content

    def add_audio_segment(self, content, file_path, start_time=0, duration=5000000):
        """Adds an audio segment to the timeline."""
        clip_id = str(uuid.uuid4())
        material_id = str(uuid.uuid4())
        
        content["materials"]["audios"].append({
            "id": material_id,
            "path": str(file_path),
            "duration": duration
        })
        
        # Add to audio track (usually at index 1 or separate)
        audio_track = next((t for t in content["tracks"] if t["type"] == "audio"), None)
        if not audio_track:
            audio_track = {"id": str(uuid.uuid4()), "type": "audio", "segments": []}
            content["tracks"].append(audio_track)
            
        audio_track["segments"].append({
            "id": clip_id,
            "material_id": material_id,
            "target_timerange": {"start": start_time, "duration": duration},
            "source_timerange": {"start": 0, "duration": duration}
        })
        return content

    def save_draft(self, content, custom_path=None):
        """Saves the draft to the CapCut project directory or a custom path."""
        target_root = custom_path if custom_path else CAPCUT_DRAFT_PATH
        
        if not target_root or not target_root.exists():
            print(f"Warning: Base path not found, saving to local 'drafts' folder.")
            target_root = Path(__file__).parent / "drafts"
            
        self.draft_dir = target_root / self.project_name
        self.draft_dir.mkdir(parents=True, exist_ok=True)
        content_path = self.draft_dir / "draft_content.json"
        meta_path = self.draft_dir / "draft_meta_info.json"
        
        # Meta info is required for CapCut to see the project
        meta_info = {
            "draft_id": self.project_id,
            "draft_name": self.project_name,
            "draft_updated_time": int(time.time() * 1000),
            "draft_created_time": int(time.time() * 1000),
            "draft_root_path": str(target_root),
        }
        
        with open(content_path, 'w', encoding='utf-8') as f:
            json.dump(content, f, ensure_ascii=False, indent=2)
            
        with open(meta_path, 'w', encoding='utf-8') as f:
            json.dump(meta_info, f, ensure_ascii=False, indent=2)
            
        print(f"Project '{self.project_name}' created at: {self.draft_dir}")
        return True

if __name__ == "__main__":
    gen = CapCutDraftGenerator("TestAutomationProject")
    skeleton = gen.create_basic_skeleton()
    gen.save_draft(skeleton)
