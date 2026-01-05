import g4f
import json
import os
import re


def generate_script(topic, duration=35, detail='SHORT', length_name='short'):
    """Generate educational video script using g4f"""
    
    # Calculate scenes based on duration
    scene_map = {
        'short': (35, 5, 'BASIC'),
        'medium': (75, 8, 'MODERATE'),
        'long': (150, 12, 'DETAILED'),
        'ultra': (240, 16, 'COMPREHENSIVE')
    }
    
    duration, num_scenes, detail_level = scene_map.get(length_name, (35, 5, 'BASIC'))
    
    print(f"\n{'='*60}")
    print(f"STAGE 1: Generating Script for '{topic}'")
    print(f"📊 Length: {length_name.capitalize()} ({duration}s)")
    print(f"📝 Detail: {detail_level}")
    print(f"📋 Required scenes: {num_scenes}")
    print(f"{'='*60}\n")
    
    prompt = f"""Generate a {num_scenes}-scene educational video script about: {topic}

Requirements:
- Exactly {num_scenes} scenes
- Each scene: 6-8 seconds
- Total duration: ~{duration} seconds
- Detail level: {detail_level}
- Include concept, narration, and visual description for each scene

Output as JSON:
{{
  "topic": "{topic}",
  "scenes": [
    {{
      "scene_number": 1,
      "concept": "Brief concept",
      "narration": "What to say (1-2 sentences)",
      "visual": "What to show"
    }}
  ]
}}"""
    
    max_attempts = 3
    
    for attempt in range(1, max_attempts + 1):
        print(f"📝 Calling AI to generate script (Attempt {attempt}/{max_attempts})...")
        
        try:
            response = g4f.ChatCompletion.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                timeout=60
            )
            
            # Extract JSON
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            
            if json_match:
                script_json = json.loads(json_match.group())
                
                if 'scenes' in script_json and len(script_json['scenes']) >= num_scenes - 1:
                    print(f"✅ Generated {len(script_json['scenes'])} scenes (target: {num_scenes})")
                    print(f"✅ Script generated successfully!")
                    
                    # Save
                    os.makedirs('scripts', exist_ok=True)
                    filename = f"scripts/{topic.replace(' ', '_')}_{length_name}_script.json"
                    
                    with open(filename, 'w', encoding='utf-8') as f:
                        json.dump(script_json, f, indent=2, ensure_ascii=False)
                    
                    print(f"📄 Saved to: {filename}")
                    print(f"📊 Total scenes: {len(script_json['scenes'])}")
                    print(f"⏱️  Total duration: {duration} seconds")
                    print(f"🎯 Detail level: {detail_level.lower()}\n")
                    
                    return script_json
            
            print(f"⚠️  Attempt {attempt} failed: Invalid response format")
            
        except Exception as e:
            print(f"⚠️  Attempt {attempt} failed: {str(e)[:100]}")
    
    print(f"❌ Failed after {max_attempts} attempts")
    return None


if __name__ == "__main__":
    print("\n📝 Script Generator Ready\n")
