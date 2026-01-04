from main_pipeline import full_pipeline
from video_config import VIDEO_CONFIGS

print("\n🎬 Quick Video Generator\n")

# Display available lengths
print("Available lengths:")
for key, config in VIDEO_CONFIGS.items():
    print(f"  • {key}: {config['description']}")

print()

# Get user input
topic = input("📹 Topic: ")
video_length = input("⏱️  Length (short/medium/long/ultra) [default: short]: ").strip() or "short"
voice_choice = input("🎤 Add voice? (y/n) [default: y]: ").strip().lower()

add_voice = voice_choice != 'n'

print()

# Generate
result = full_pipeline(topic, video_length, add_voice)

if result:
    print(f"\n{'='*60}")
    print(f"✅ SUCCESS!")
    print(f"📹 Final Video: {result}")
    print(f"{'='*60}\n")
else:
    print("\n❌ FAILED!")
