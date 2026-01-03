from main_pipeline import full_pipeline
from video_config import VIDEO_CONFIGS

print("\n🎬 Quick Video Generator\n")

# Select your topic
topic = "how http works"

# Select video length
print("Available lengths:")
for key, config in VIDEO_CONFIGS.items():
    print(f"  • {key}: {config['description']}")

print()

# Choose length
video_length = "short"  # Change to: "short", "medium", "long", or "ultra"

print(f"📹 Topic: {topic}")
print(f"⏱️  Length: {VIDEO_CONFIGS[video_length]['name']}\n")

# Generate
result = full_pipeline(topic, video_length)

if result:
    print(f"\n✅ SUCCESS! Video: {result}")
else:
    print("\n❌ FAILED!")
