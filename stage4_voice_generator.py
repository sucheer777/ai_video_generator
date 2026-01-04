import os
import json
from gtts import gTTS
import subprocess


def generate_voice_for_scene(text, scene_number, output_folder='temp_audio'):
    """Generate voice for a single scene"""
    os.makedirs(output_folder, exist_ok=True)
    
    text = text.strip()
    if not text:
        return None
    
    tts = gTTS(text=text, lang='en', slow=False)
    audio_file = os.path.join(output_folder, f'scene_{scene_number}.mp3')
    tts.save(audio_file)
    
    print(f"     ✓ Generated: {len(text)} chars")
    return audio_file


def add_voice_to_video(video_path, blueprint_json, output_path=None):
    """Add voice narration using ffmpeg"""
    
    print(f"🎤 Adding voice narration...\n")
    
    try:
        scenes = blueprint_json.get('storyboard', [])
        
        if not scenes:
            print("❌ No scenes in blueprint")
            return video_path
        
        # Generate audio for each scene
        audio_files = []
        
        print("🎙️  Generating speech:\n")
        
        for i, scene in enumerate(scenes):
            narration = scene.get('narration', '').strip()
            concept = scene.get('concept', '').strip()
            
            # Fallback to element text
            if not narration:
                for element in scene.get('element_list', []):
                    if element.get('type') == 'text':
                        narration = element.get('content', '').strip()
                        break
            
            text = narration if narration else concept
            
            if text and len(text) > 5:
                print(f"  Scene {i+1}: \"{text[:70]}...\"")
                audio_file = generate_voice_for_scene(text, i+1)
                if audio_file:
                    audio_files.append(audio_file)
        
        if not audio_files:
            print("\n❌ No narration found in blueprint")
            return video_path
        
        print(f"\n✅ Generated {len(audio_files)} audio clips\n")
        
        # Concatenate audio files
        print("🔊 Combining audio...")
        
        # Create file list for ffmpeg
        with open('temp_audio/filelist.txt', 'w') as f:
            for audio in audio_files:
                f.write(f"file '{os.path.abspath(audio)}'\n")
        
        combined_audio = 'temp_audio/combined.mp3'
        
        # Concatenate with ffmpeg
        subprocess.run([
            'ffmpeg', '-y', '-f', 'concat', '-safe', '0',
            '-i', 'temp_audio/filelist.txt',
            '-c', 'copy', combined_audio
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        if not os.path.exists(combined_audio):
            print("❌ Failed to combine audio")
            return video_path
        
        # Set output path
        if output_path is None:
            base = os.path.splitext(video_path)[0]
            output_path = f"{base}_with_voice.mp4"
        
        print("🎬 Merging audio with video...\n")
        
        # Merge video + audio with ffmpeg
        subprocess.run([
            'ffmpeg', '-y',
            '-i', video_path,
            '-i', combined_audio,
            '-c:v', 'copy',
            '-c:a', 'aac',
            '-b:a', '192k',
            '-shortest',
            output_path
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        if not os.path.exists(output_path):
            print("❌ Failed to merge video and audio")
            return video_path
        
        # Cleanup
        print("🧹 Cleaning up...")
        for audio_file in audio_files:
            if os.path.exists(audio_file):
                os.remove(audio_file)
        
        if os.path.exists(combined_audio):
            os.remove(combined_audio)
        
        if os.path.exists('temp_audio/filelist.txt'):
            os.remove('temp_audio/filelist.txt')
        
        try:
            os.rmdir('temp_audio')
        except:
            pass
        
        print(f"\n{'='*60}")
        print(f"✅ VOICE ADDED!")
        print(f"📹 Output: {output_path}")
        print(f"💾 Size: {os.path.getsize(output_path) / (1024*1024):.2f} MB")
        print(f"{'='*60}\n")
        
        return output_path
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return video_path


if __name__ == "__main__":
    print("🎤 Voice Generator Ready")
