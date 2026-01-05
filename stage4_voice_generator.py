import os
import json
from gtts import gTTS
import subprocess
from pydub import AudioSegment
from pydub.silence import split_on_silence

# Set absolute path to ffmpeg
FFMPEG_PATH = r"C:\ffmpeg\bin\ffmpeg.exe"

# Verify ffmpeg exists
if not os.path.exists(FFMPEG_PATH):
    print(f"⚠️  Warning: FFmpeg not found at {FFMPEG_PATH}")
    FFMPEG_PATH = "ffmpeg"

# Set pydub to use our ffmpeg
AudioSegment.converter = FFMPEG_PATH
AudioSegment.ffmpeg = FFMPEG_PATH


def generate_voice_for_scene(text, scene_number, output_folder='temp_audio'):
    """Generate voice for a single scene"""
    os.makedirs(output_folder, exist_ok=True)
    
    text = text.strip()
    if not text:
        return None
    
    try:
        tts = gTTS(text=text, lang='en', slow=False)
        audio_file = os.path.join(output_folder, f'scene_{scene_number}.mp3')
        tts.save(audio_file)
        
        if os.path.exists(audio_file):
            # Get duration
            audio = AudioSegment.from_mp3(audio_file)
            duration = len(audio) / 1000.0
            print(f"     ✓ Generated: {duration:.1f}s ({len(text)} chars)")
            return audio_file
        else:
            print(f"     ✗ Failed to save")
            return None
            
    except Exception as e:
        print(f"     ✗ Error: {e}")
        return None


def get_video_duration(video_path):
    """Get video duration using ffprobe"""
    try:
        result = subprocess.run([
            FFMPEG_PATH.replace('ffmpeg.exe', 'ffprobe.exe'),
            '-v', 'error',
            '-show_entries', 'format=duration',
            '-of', 'default=noprint_wrappers=1:nokey=1',
            video_path
        ], capture_output=True, text=True)
        
        return float(result.stdout.strip())
    except:
        return None


def add_voice_to_video(video_path, blueprint_json, output_path=None):
    """Add voice narration synced with video timing"""
    
    print(f"🎤 Adding voice narration (synchronized)...\n")
    print(f"📹 Input video: {video_path}")
    print(f"   Exists: {os.path.exists(video_path)}")
    print(f"   Size: {os.path.getsize(video_path)/1024:.1f} KB\n")
    
    try:
        # Check ffmpeg
        try:
            result = subprocess.run([FFMPEG_PATH, '-version'], 
                                  capture_output=True, text=True, timeout=5)
            version = result.stdout.split('\n')[0]
            print(f"✅ {version}\n")
        except FileNotFoundError:
            print(f"❌ FFmpeg not found at: {FFMPEG_PATH}")
            return video_path
        except Exception as e:
            print(f"⚠️  FFmpeg check failed: {e}\n")
            return video_path
        
        # Get video duration
        video_duration = get_video_duration(video_path)
        
        if not video_duration:
            print("⚠️  Could not detect video duration, using default timing\n")
            video_duration = 35.0
        else:
            print(f"📊 Video duration: {video_duration:.1f}s\n")
        
        scenes = blueprint_json.get('storyboard', [])
        
        if not scenes:
            print("❌ No scenes in blueprint")
            return video_path
        
        num_scenes = len(scenes)
        scene_duration = video_duration / num_scenes
        
        print(f"📋 Scenes: {num_scenes}")
        print(f"⏱️  Time per scene: {scene_duration:.1f}s\n")
        
        # Generate audio for each scene
        audio_segments = []
        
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
                print(f"  Scene {i+1}/{num_scenes}: \"{text[:60]}...\"")
                audio_file = generate_voice_for_scene(text, i+1)
                
                if audio_file and os.path.exists(audio_file):
                    # Load audio
                    audio = AudioSegment.from_mp3(audio_file)
                    audio_duration = len(audio) / 1000.0
                    
                    # Adjust speed to fit scene duration
                    if audio_duration > scene_duration * 0.95:
                        # Speed up if too long
                        speedup_factor = audio_duration / (scene_duration * 0.9)
                        audio = audio.speedup(playback_speed=speedup_factor)
                        print(f"     ⚡ Sped up {speedup_factor:.2f}x to fit {scene_duration:.1f}s")
                    
                    elif audio_duration < scene_duration * 0.5:
                        # If too short, add pause at the end
                        silence_duration = int((scene_duration - audio_duration) * 1000)
                        silence = AudioSegment.silent(duration=silence_duration)
                        audio = audio + silence
                        print(f"     ⏸️  Added {silence_duration/1000:.1f}s pause")
                    
                    audio_segments.append(audio)
                    os.remove(audio_file)  # Clean up immediately
            else:
                # Add silence for scene without narration
                silence = AudioSegment.silent(duration=int(scene_duration * 1000))
                audio_segments.append(silence)
                print(f"  Scene {i+1}/{num_scenes}: [Silent]")
        
        if not audio_segments:
            print("\n❌ No narration found in blueprint")
            return video_path
        
        print(f"\n✅ Generated {len(audio_segments)} audio segments\n")
        
        # Combine all audio segments
        print("🔊 Combining audio with timing...")
        
        combined_audio = AudioSegment.empty()
        for segment in audio_segments:
            combined_audio += segment
        
        combined_duration = len(combined_audio) / 1000.0
        
        print(f"   Audio total: {combined_duration:.1f}s")
        print(f"   Video total: {video_duration:.1f}s")
        
        # Adjust final audio to match video exactly
        if combined_duration > video_duration:
            print(f"   Trimming audio to match video...")
            combined_audio = combined_audio[:int(video_duration * 1000)]
        elif combined_duration < video_duration:
            print(f"   Adding silence to match video...")
            silence = AudioSegment.silent(duration=int((video_duration - combined_duration) * 1000))
            combined_audio = combined_audio + silence
        
        # Save combined audio
        os.makedirs('temp_audio', exist_ok=True)
        combined_audio_path = os.path.abspath('temp_audio/combined.mp3')
        combined_audio.export(combined_audio_path, format='mp3', bitrate='192k')
        
        print(f"   ✅ Combined: {os.path.getsize(combined_audio_path)/1024:.1f} KB\n")
        
        # Set output path
        if output_path is None:
            base = os.path.splitext(video_path)[0]
            output_path = f"{base}_with_voice.mp4"
        
        output_path = os.path.abspath(output_path)
        video_path_abs = os.path.abspath(video_path)
        
        print(f"🎬 Merging audio with video...\n")
        
        # Merge video + audio
        result = subprocess.run([
            FFMPEG_PATH, '-y',
            '-i', video_path_abs,
            '-i', combined_audio_path,
            '-map', '0:v',
            '-map', '1:a',
            '-c:v', 'copy',
            '-c:a', 'aac',
            '-b:a', '192k',
            '-shortest',
            output_path
        ], capture_output=True, text=True)
        
        if result.returncode != 0:
            print(f"❌ FFmpeg merge failed!")
            print(f"   STDERR:\n{result.stderr}")
            return video_path
        
        if not os.path.exists(output_path):
            print(f"❌ Output video not created")
            return video_path
        
        # Cleanup
        print("🧹 Cleaning up...")
        
        if os.path.exists(combined_audio_path):
            try:
                os.remove(combined_audio_path)
            except:
                pass
        
        try:
            os.rmdir('temp_audio')
        except:
            pass
        
        print(f"\n{'='*60}")
        print(f"✅ VOICE ADDED & SYNCHRONIZED!")
        print(f"📹 Output: {output_path}")
        print(f"💾 Size: {os.path.getsize(output_path) / (1024*1024):.2f} MB")
        print(f"⏱️  Duration: {video_duration:.1f}s")
        print(f"{'='*60}\n")
        
        return output_path
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return video_path


if __name__ == "__main__":
    print("🎤 Voice Generator Ready")
