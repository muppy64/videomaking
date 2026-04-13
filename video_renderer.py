import json
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from moviepy import AudioFileClip, ImageClip, CompositeVideoClip, concatenate_audioclips
from moviepy.video.fx.CrossFadeIn import CrossFadeIn
import textwrap

def prepare_image(img_path, output_path, target_size=(1920, 1080)):
    """Resizes and center-crops an image to 16:9 aspect ratio."""
    img = Image.open(img_path).convert("RGB")
    img_ratio = img.width / img.height
    target_ratio = target_size[0] / target_size[1]
    
    if img_ratio > target_ratio:
        new_width = int(target_ratio * img.height)
        offset = (img.width - new_width) / 2
        crop_box = (offset, 0, img.width - offset, img.height)
    else:
        new_height = int(img.width / target_ratio)
        offset = (img.height - new_height) / 2
        crop_box = (0, offset, img.width, img.height - offset)
        
    img = img.crop(crop_box)
    img = img.resize(target_size, Image.Resampling.LANCZOS)
    img.save(output_path)
    return output_path

def create_subtitle_image(text, size=(1920, 1080), font_path="malgun.ttf"):
    """Creates a transparent RGBA image with subtitle text."""
    img = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    
    try:
        font = ImageFont.truetype(font_path, 50)
    except Exception as e:
        print(f"Failed to load font. Error: {e}")
        return img
        
    # Wrap text to fit beautifully on landscape (16:9)
    lines = textwrap.wrap(text, width=45)
    
    # Calculate dimensions
    line_height = 70 # fixed height for font size 50
    line_spacing = 15
    total_height = len(lines) * line_height + (len(lines) - 1) * line_spacing
    
    total_width = 0
    line_widths = []
    
    for line in lines:
        bbox = d.textbbox((0, 0), line, font=font)
        w = bbox[2] - bbox[0]
        line_widths.append((w, line))
        if w > total_width:
            total_width = w
            
    start_y = size[1] - 200 - total_height # Placing subtitles near the bottom
    start_x = (size[0] - total_width) / 2
    
    # Draw a single, solid subtitle background
    padding_x = 35
    padding_y = 25
    d.rectangle([start_x - padding_x, start_y - padding_y, start_x + total_width + padding_x, start_y + total_height + padding_y], fill=(0, 0, 0, 180))
    
    # Draw all text lines
    current_y = start_y
    for w, line in line_widths:
        x = (size[0] - w) / 2
        d.text((x, current_y), line, font=font, fill=(255, 255, 255, 255))
        current_y += line_height + line_spacing
        
    return img

def find_media_file(scene_index):
    assets_dir = Path("assets")
    extensions = [".jpg", ".png", ".jpeg"]
    for ext in extensions:
        file_path = assets_dir / f"scene_{scene_index}{ext}"
        if file_path.exists():
            return str(file_path)
    return None

def render_video():
    print("Starting video rendering process...")
    metadata_path = "current_video_metadata.json"
    if not os.path.exists(metadata_path):
        print(f"Error: {metadata_path} not found.")
        return

    with open(metadata_path, 'r', encoding='utf-8') as f:
        metadata = json.load(f)

    video_clips = []
    audio_clips = []
    
    current_time = 0.0
    fade_duration = 1.0

    print("Loading assets and preparing clips...")
    for i, scene in enumerate(metadata['scenes']):
        scene_idx = i + 1
        
        # 1. Load Audio
        audio_path = scene.get('audio_file', '')
        if not os.path.exists(audio_path):
            print(f"Error: Audio file missing {audio_path}")
            return
            
        audio_clip = AudioFileClip(audio_path)
        audio_clips.append(audio_clip)
        
        # 2. Get Image
        img_path = find_media_file(scene_idx)
        if not img_path:
            print(f"Error: Image for scene {scene_idx} missing in assets/ directory.")
            return
            
        # Process image to 9:16
        processed_img_path = f"assets/processed_scene_{scene_idx}.jpg"
        prepare_image(img_path, processed_img_path)
        
        # Duration
        clip_duration = audio_clip.duration
        if i < len(metadata['scenes']) - 1:
            clip_duration += fade_duration
            
        # Base Video Clip
        v_clip = ImageClip(processed_img_path).with_duration(clip_duration)
        
        # Subtitle
        text_img = create_subtitle_image(scene['text'])
        temp_sub_path = f"assets/temp_sub_{scene_idx}.png"
        text_img.save(temp_sub_path)
        sub_clip = ImageClip(temp_sub_path).with_duration(audio_clip.duration)
        
        # Combine base frame and subtitle
        composed_scene = CompositeVideoClip([v_clip, sub_clip.with_position("center")])
        
        composed_scene = composed_scene.with_start(current_time)
        
        # Add fade effect (except first clip)
        if i > 0:
            composed_scene = composed_scene.with_effects([CrossFadeIn(fade_duration)])
            
        video_clips.append(composed_scene)
        current_time += audio_clip.duration

    print("Compositing video and audio...")
    final_video = CompositeVideoClip(video_clips)
    final_audio = concatenate_audioclips(audio_clips)
    final_video = final_video.with_audio(final_audio)

    output_filename = "final_output.mp4"
    print(f"Exporting video to {output_filename}... This may take a moment.")
    final_video.write_videofile(
        output_filename, 
        fps=30, 
        codec="libx264", 
        audio_codec="aac",
        threads=4,
        preset="ultrafast"
    )
    print("Render complete!")

if __name__ == "__main__":
    render_video()
