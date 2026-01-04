from stage1_script_generator import generate_script
from stage2_blueprint_generator import generate_blueprint, load_style_profile
from stage3_video_generator import generate_video_windows
from video_config import VIDEO_CONFIGS
import os
import shutil


def full_pipeline(topic, video_length="medium", add_voice=True):
    """
    Complete pipeline: Topic → Script → Blueprint → Video → Voice
    
    Args:
        topic: Video topic
        video_length: "short", "medium", "long", or "ultra"
        add_voice: Whether to add AI voice narration (default: True)
    """
    
    print(f"\n{'='*60}")
    print(f"🎬 AI VIDEO SYNTHESIS SYSTEM")
    print(f"{'='*60}")
    print(f"📌 Topic: {topic}")
    print(f"⏱️  Length: {VIDEO_CONFIGS[video_length]['name']}")
    print(f"🎤 Voice: {'Enabled' if add_voice else 'Disabled'}")
    print(f"{'='*60}\n")
    
    # Stage 1: Script
    print("┌" + "─"*58 + "┐")
    print("│  STAGE 1: Topic → Script Generation                     │")
    print("└" + "─"*58 + "┘\n")
    
    script = generate_script(topic, video_length)
    
    if not script:
        print("❌ Pipeline failed at Stage 1")
        return None
    
    print(f"✅ Stage 1 Complete: {len(script['scenes'])} scenes generated\n")
    
    # Stage 2: Blueprint
    print("┌" + "─"*58 + "┐")
    print("│  STAGE 2: Script → Animation Blueprint                  │")
    print("└" + "─"*58 + "┘\n")
    
    style_profile = load_style_profile()
    blueprint = generate_blueprint(script, style_profile)
    
    if not blueprint:
        print("❌ Pipeline failed at Stage 2")
        return None
    
    print(f"✅ Stage 2 Complete: Blueprint with {len(blueprint['storyboard'])} scenes created\n")
    
    # Stage 3: Video
    print("┌" + "─"*58 + "┐")
    print("│  STAGE 3: Blueprint → MP4 Video                         │")
    print("└" + "─"*58 + "┘\n")
    
    # Clear Manim cache to prevent reusing old videos
    print("🧹 Clearing render cache...")
    if os.path.exists('media'):
        try:
            shutil.rmtree('media')
        except Exception as e:
            print(f"⚠️  Cache clear warning: {e}")
    
    if os.path.exists('partial_movie_files'):
        try:
            shutil.rmtree('partial_movie_files')
        except:
            pass
    
    video_path = generate_video_windows(blueprint, topic)
    
    if not video_path:
        print("❌ Pipeline failed at Stage 3")
        return None
    
    print(f"✅ Stage 3 Complete: Video rendered successfully\n")
    
    # Stage 4: Add Voice (Optional)
    final_video = video_path
    
    if add_voice:
        print("\n┌──────────────────────────────────────────────────────────┐")
        print("│  STAGE 4: Adding AI Voice Narration                    │")
        print("└──────────────────────────────────────────────────────────┘\n")
        
        try:
            from stage4_voice_generator import add_voice_to_video
            
            if video_path and os.path.exists(video_path):
                video_path = add_voice_to_video(video_path, blueprint_json)
            else:
                print("❌ No video found to add voice to")
                
        except ImportError as e:
            print(f"⚠️  Voice generation skipped")
            print(f"   Error: {e}")
            print(f"   Install: pip install gtts moviepy pydub")
        except Exception as e:
            print(f"❌ Voice generation failed: {e}")

    
    # Summary
    print(f"\n{'='*60}")
    print(f"🎉 PIPELINE COMPLETE!")
    print(f"{'='*60}")
    print(f"📹 Video: {final_video}")
    print(f"📄 Script: scripts/{topic.replace(' ', '_')}_{video_length}_script.json")
    print(f"🎨 Blueprint: blueprints/{topic.replace(' ', '_')}_blueprint.json")
    
    if os.path.exists(final_video):
        size_mb = os.path.getsize(final_video) / (1024 * 1024)
        if size_mb < 1:
            print(f"💾 Size: {os.path.getsize(final_video) / 1024:.1f} KB")
        else:
            print(f"💾 Size: {size_mb:.2f} MB")
    
    print(f"{'='*60}\n")
    
    return final_video


# Main execution
if __name__ == "__main__":
    print("\n" + "="*60)
    print("   AI VIDEO SYNTHESIS SYSTEM - FULL PIPELINE")
    print("="*60 + "\n")
    
    # Show length options
    print("📊 Video Length Options:\n")
    for key, config in VIDEO_CONFIGS.items():
        print(f"  {key.upper()}: {config['name']}")
        print(f"    • Duration: {config['duration']}s")
        print(f"    • Scenes: {config['num_scenes']}")
        print(f"    • Detail: {config['detail_level']}")
        print()
    
    # Choose mode
    print("Choose mode:")
    print("1. Quick demo (medium length)")
    print("2. Custom topic with length selection")
    print("3. Batch generation")
    print()
    
    choice = input("Enter choice (1/2/3): ").strip()
    
    if choice == "1":
        # Quick demo
        topic = "How HTTP Works"
        length = "medium"
        
        # Ask about voice
        voice_choice = input("\nAdd AI voice narration? (y/n) [default: y]: ").strip().lower()
        add_voice = voice_choice != 'n'
        
        print(f"\n🎬 Generating: {topic} ({length})\n")
        full_pipeline(topic, length, add_voice)
    
    elif choice == "2":
        # Custom topic with length
        topic = input("\nEnter your topic: ").strip()
        
        print("\nSelect video length:")
        print("1. Short (30-40s)")
        print("2. Medium (60-90s) - Recommended")
        print("3. Long (2-3 min)")
        print("4. Ultra (4 min)")
        
        length_choice = input("Enter choice (1/2/3/4): ").strip()
        
        length_map = {
            "1": "short",
            "2": "medium",
            "3": "long",
            "4": "ultra"
        }
        
        length = length_map.get(length_choice, "medium")
        
        # Ask about voice
        voice_choice = input("\nAdd AI voice narration? (y/n) [default: y]: ").strip().lower()
        add_voice = voice_choice != 'n'
        
        if topic:
            print(f"\n🎬 Generating: {topic} ({length})\n")
            full_pipeline(topic, length, add_voice)
        else:
            print("❌ No topic entered")
    
    elif choice == "3":
        # Batch with different lengths
        topics = [
            ("How HTTP Works", "short"),
            ("How Neural Networks Work", "medium"),
            ("How Blockchain Works", "long")
        ]
        
        # Ask about voice for batch
        voice_choice = input("\nAdd AI voice narration to all videos? (y/n) [default: y]: ").strip().lower()
        add_voice = voice_choice != 'n'
        
        print(f"\n🎬 Batch generating {len(topics)} videos...\n")
        
        for topic, length in topics:
            print(f"\n{'='*60}")
            print(f"Generating: {topic} ({length})")
            print(f"{'='*60}\n")
            full_pipeline(topic, length, add_voice)
    
    else:
        print("\n❌ Invalid choice")
    
    print("\n✅ All done! Check the 'output/' folder for your videos.\n")
