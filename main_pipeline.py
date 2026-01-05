import os
import json
import sys


def print_header():
    print("\n" + "="*60)
    print("🎬 AI VIDEO SYNTHESIS SYSTEM")
    print("="*60)


def print_stage_header(stage_num, stage_name):
    print("\n┌" + "─"*58 + "┐")
    print(f"│  STAGE {stage_num}: {stage_name:<46} │")
    print("└" + "─"*58 + "┘\n")


def get_video_settings():
    """Get user input for video generation"""
    
    print("\n📌 Topic: ", end="")
    topic = input().strip()
    
    if not topic:
        print("❌ Topic cannot be empty")
        sys.exit(1)
    
    print("\nSelect video length:")
    print("1. Short (30-40s)")
    print("2. Medium (60-90s) - Recommended")
    print("3. Long (2-3 min)")
    print("4. Ultra (4 min)")
    print("Enter choice (1/2/3/4): ", end="")
    
    length_choice = input().strip()
    length_map = {
        '1': ('short', 35, 'SHORT'),
        '2': ('medium', 75, 'MEDIUM'),
        '3': ('long', 150, 'LONG'),
        '4': ('ultra', 240, 'ULTRA')
    }
    
    if length_choice not in length_map:
        print("❌ Invalid choice, using Medium")
        length_choice = '2'
    
    length_name, duration, detail = length_map[length_choice]
    
    return topic, length_name, duration, detail


def generate_video():
    """Main video generation pipeline"""
    from stage1_script_generator import generate_script
    from stage2_blueprint_generator import generate_blueprint
    from stage3_video_generator import generate_video_windows
    
    print_header()
    
    # Get user input
    topic, length_name, duration, detail = get_video_settings()
    
    print(f"\n🎬 Generating: {topic} ({length_name})")
    
    print("\n" + "="*60)
    print("📌 Topic:", topic)
    print("⏱️  Length:", length_name.capitalize())
    print("="*60)
    
    # Stage 1: Script
    print_stage_header(1, "Topic → Script Generation")
    
    script_json = generate_script(topic, duration, detail, length_name)
    
    if not script_json:
        print("❌ Pipeline failed at Stage 1")
        return
    
    print("\n✅ Stage 1 Complete: Script generated\n")
    
    # Stage 2: Blueprint
    print_stage_header(2, "Script → Animation Blueprint")
    
    blueprint_json = generate_blueprint(script_json, topic)
    
    if not blueprint_json:
        print("❌ Pipeline failed at Stage 2")
        return
    
    print("\n✅ Stage 2 Complete: Blueprint created\n")
    
    # Stage 3: Video
    print_stage_header(3, "Blueprint → MP4 Video")
    
    print("🧹 Clearing render cache...")
    
    video_path = generate_video_windows(blueprint_json, topic)
    
    if not video_path:
        print("❌ Pipeline failed at Stage 3")
        return
    
    print("\n✅ Stage 3 Complete: Video rendered successfully\n")
    
    # Final summary
    output_filename = topic.replace(' ', '_').replace(',', '').replace("'", '')
    script_path = f"scripts/{output_filename}_{length_name}_script.json"
    blueprint_path = f"blueprints/{output_filename}_blueprint.json"
    
    print("\n" + "="*60)
    print("🎉 VIDEO GENERATION COMPLETE!")
    print("="*60)
    print(f"📹 Video: {video_path}")
    print(f"📄 Script: {script_path}")
    print(f"🎨 Blueprint: {blueprint_path}")
    
    if os.path.exists(video_path):
        size_kb = os.path.getsize(video_path) / 1024
        print(f"💾 Size: {size_kb:.1f} KB")
    
    print("="*60 + "\n")


def main():
    """Main entry point"""
    try:
        generate_video()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!\n")
        sys.exit(0)


if __name__ == "__main__":
    main()
