import streamlit as st
import asyncio
import json
import os
import time
import subprocess
from generator import ContentGenerator
from pathlib import Path

st.set_page_config(page_title="AI 자동 숏츠 메이커", page_icon="🎬", layout="wide")

st.title("🎬 AI 숏츠 자동 제작 대시보드")
st.markdown("주제만 입력하면 1분 숏츠가 자동으로 뚝딱! 자막까지 완벽하게 완성됩니다.")

# --- Sidebar ---
st.sidebar.header("⚙️ 설정")
st.sidebar.markdown("이전 결과물을 불러옵니다.")
if st.sidebar.button("결과물 새로고침"):
    st.rerun()

# --- Main App ---
topic = st.text_input("💡 어떤 주제로 영상을 만들까요?", placeholder="예: 직장인을 위한 스트레스 해소법")

if st.button("1️⃣ 대본 및 음성 생성하기"):
    if not topic:
        st.warning("주제를 입력해주세요!")
    else:
        with st.spinner("AI가 대본을 작성하고 스튜디오급 음성을 생성 중입니다... (약 1분 소요)"):
            try:
                gen = ContentGenerator()
                loop = asyncio.new_event_loop()
                asyncio.set_event_loop(loop)
                script_data = loop.run_until_complete(gen.generate_script(topic))
                
                if "error" in script_data:
                    st.error(f"대본 생성 실패: {script_data['error']}")
                else:
                    st.success("대본 생성 완료!")
                    
                    # Generate audio
                    audio_progress = st.progress(0)
                    total_scenes = len(script_data['scenes'])
                    
                    for i, scene in enumerate(script_data['scenes']):
                        text = scene['text']
                        filename = f"scene_{i+1}_audio"
                        audio_path = loop.run_until_complete(gen.generate_audio(text, filename))
                        scene['audio_file'] = audio_path
                        audio_progress.progress((i + 1) / total_scenes)
                    
                    # Save metadata
                    with open("current_video_metadata.json", "w", encoding="utf-8") as f:
                        json.dump(script_data, f, ensure_ascii=False, indent=2)
                        
                    st.success("음성 파일 생성 완료!")
                    loop.close()
            except Exception as e:
                st.error(f"오류가 발생했습니다: {e}")

st.divider()

# --- Asset Checking ---
st.subheader("2️⃣ 준비물 확인 (이미지/영상)")
metadata_path = "current_video_metadata.json"

if os.path.exists(metadata_path):
    with open(metadata_path, 'r', encoding='utf-8') as f:
        metadata = json.load(f)
    
    st.markdown(f"**현재 영상 주제**: {metadata.get('title', '제목 없음')}")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("각 장면에 필요한 **이미지 가이드**입니다. `assets/` 폴더에 파일 이름에 맞게 넣어주세요. (jpg, png)")
        for i, scene in enumerate(metadata['scenes']):
            scene_idx = i + 1
            asset_exists = any(Path("assets").joinpath(f"scene_{scene_idx}{ext}").exists() for ext in [".jpg", ".png", ".jpeg"])
            status = "✅ 준비됨" if asset_exists else "❌ 사진 필요"
            
            st.markdown(f"**장면 {scene_idx} ({status})**")
            st.markdown(f"- **나레이션**: {scene['text']}")
            st.markdown(f"- **이미지 추천**: {scene['image_prompt']}")
    
    with col2:
        st.info("💡 팁: 'scene_1.jpg' 처럼 이름을 정확히 맞춰주셔야 영상에 반영됩니다.")
        
    st.divider()
    
    # --- Video Rendering ---
    st.subheader("3️⃣ 최종 영상 렌더링 (자막 자동 추가)")
    st.markdown("모든 사진이 준비되었다면 아래 버튼을 눌러 영상을 완성하세요.")
    
    if st.button("🚀 최종 MP4 영상 만들기 (자막 포함)"):
        with st.spinner("동영상을 인코딩하고 있습니다... 컴퓨터 사양에 따라 수분이 소요될 수 있습니다."):
            # Run the video_renderer.py script
            result = subprocess.run(["python", "video_renderer.py"], capture_output=True, text=True)
            if result.returncode == 0:
                st.success("✨ 영상 렌더링이 완료되었습니다!")
                st.balloons()
            else:
                st.error("렌더링 중 오류가 발생했습니다.")
                st.code(result.stderr)

st.divider()

# --- Final Video Player ---
final_video_path = "final_output.mp4"
if os.path.exists(final_video_path):
    st.subheader("🎬 완성된 영상 확인")
    with open(final_video_path, "rb") as video_file:
        video_bytes = video_file.read()
    st.video(video_bytes)
    
    with open(final_video_path, "rb") as file:
        btn = st.download_button(
            label="💾 영상 다운로드",
            data=file,
            file_name="auto_shorts.mp4",
            mime="video/mp4"
        )
