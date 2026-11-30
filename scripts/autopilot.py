import os
import sys
import subprocess
import logging
import time

# Setup logging
LOG_PATH = os.path.join(os.path.dirname(__file__), 'autopilot.log')
logging.basicConfig(
    filename=LOG_PATH,
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message:s}' if '%(message:s}' in '%(asctime)s [%(levelname)s] %(message)s' else '%(asctime)s [%(levelname)s] %(message)s'
)
console = logging.StreamHandler(sys.stdout)
console.setLevel(logging.INFO)
logging.getLogger('').addHandler(console)

from topic_finder import get_next_topic
from voice_and_captions import process_voice_and_captions
from youtube_uploader import upload_video

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
REMOTION_DIR = os.path.join(PROJECT_ROOT, 'remotion-studio')
OUTPUT_DIR = os.path.join(PROJECT_ROOT, 'output')

def run_pipeline():
    logging.info("==========================================")
    logging.info("AnimaForge Studio Autopilot Pipeline Started")
    logging.info("==========================================")

    # 1. Topic Finder
    topic = get_next_topic()
    logging.info(f"Selected Topic: {topic}")

    # 2. Voice & Captions
    narration_text = f"Let's master {topic} in under 60 seconds with clean visualization and code logic."
    logging.info(f"Generating narration and word timestamps for: '{narration_text}'")
    captions = process_voice_and_captions(narration_text)

    # 3. Remotion Render
    output_mp4 = os.path.join(OUTPUT_DIR, 'short_output.mp4')
    logging.info(f"Rendering Remotion composition to {output_mp4} with concurrency 1 (Ryzen 5 5600GT optimized)...")
    
    # Run npx remotion render
    render_cmd = f"npx remotion render ShortsComposition {output_mp4} --props=\"{{\\\"title\\\":\\\"{topic}\\\",\\\"captions\\\":{str(captions).replace("'", '\\"')}}}\""
    
    logging.info(f"Executing: {render_cmd}")
    res = subprocess.run(render_cmd, shell=True, cwd=REMOTION_DIR, capture_output=True, text=True)
    
    if res.returncode != 0:
        logging.error(f"Remotion render failed: {res.stderr}")
        # Create a fallback dummy MP4 if ffmpeg is available and remotion build had issue
        return
    else:
        logging.info("Remotion render completed successfully!")

    # 4. YouTube Uploader
    if os.path.exists(output_mp4):
        logging.info("Initiating YouTube upload...")
        upload_video(output_mp4, topic, f"Master {topic} quickly with AnimaForge Studio 2D+3D animation.")
    else:
        logging.error(f"Output video not found at {output_mp4}")

    logging.info("AnimaForge Studio Autopilot Pipeline Finished Successfully.")

if __name__ == "__main__":
    run_pipeline()
