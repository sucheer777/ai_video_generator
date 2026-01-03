import g4f
import json
import os
import re  # Add this
from video_config import get_config, get_prompt_instructions
def generate_script(topic, video_length="medium"):
    """
    Stage 1: Topic → Script (AI Automatic)
    """
    
    # Get configuration
    config = get_config(video_length)
    detail_instructions = get_prompt_instructions(config)
    
    print(f"\n{'='*60}")
    print(f"STAGE 1: Generating Script for '{topic}'")
    print(f"📊 Length: {config['name']} ({config['duration']}s)")
    print(f"📝 Detail: {config['detail_level'].upper()}")
    print(f"📋 Required scenes: {config['num_scenes']}")
    print(f"{'='*60}\n")
    
    prompt = f"""You are a technical education video script writer. Create a detailed video script for: "{topic}"

VIDEO CONFIGURATION:
- Total Duration: {config['duration']} seconds
- Number of Scenes: EXACTLY {config['num_scenes']} scenes (MANDATORY)
- Scene Duration: {config['scene_duration']} seconds each
- Detail Level: {config['detail_level']}

DETAIL INSTRUCTIONS:
{detail_instructions}

CRITICAL REQUIREMENTS:
1. You MUST create EXACTLY {config['num_scenes']} scenes - no more, no less
2. Each scene must have DIFFERENT content and concepts
3. Break down the topic into {config['num_scenes']} distinct parts
4. Do NOT repeat concepts across scenes
5. Each scene should cover a unique aspect of the topic

EXAMPLE BREAKDOWN for CNNs with 18 scenes:
- Scene 1: Introduction
- Scene 2: Input image representation
- Scene 3: Convolutional filters
- Scene 4: Feature detection
- Scene 5: ReLU activation
- Scene 6: Pooling layers
- Scene 7: Deep layer hierarchy
- Scene 8: Feature maps
- Scene 9: Multiple channels
- Scene 10: Stride and padding
- Scene 11: Flattening
- Scene 12: Fully connected layers
- Scene 13: Softmax classification
- Scene 14: Training process
- Scene 15: Backpropagation
- Scene 16: Applications
- Scene 17: Architecture variants
- Scene 18: Summary

Return ONLY valid JSON:
{{
  "topic": "{topic}",
  "total_duration": {config['duration']},
  "detail_level": "{config['detail_level']}",
  "narration_script": "Brief overview of entire video content",
  "scenes": [
    {{
      "scene_number": 1,
      "concept": "Unique concept name",
      "explanation": "2-3 sentences explaining this specific aspect",
      "voiceover_text": "What narrator says for this scene",
      "duration": {config['scene_duration']},
      "visual_description": "Specific visual for this concept"
    }},
    ... CONTINUE FOR ALL {config['num_scenes']} SCENES ...
  ]
}}

IMPORTANT:
- Create EXACTLY {config['num_scenes']} unique scenes
- Each scene covers ONE specific concept
- NO markdown code blocks
- NO control characters or newlines in strings
- Return pure JSON only
"""

    max_retries = 3
    for attempt in range(max_retries):
        try:
            print(f"📝 Calling AI to generate script (Attempt {attempt + 1}/{max_retries})...")
            
            response = g4f.ChatCompletion.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}]
            )
            
            # Clean response
            cleaned_response = response.strip()
            
            if cleaned_response.startswith('```json'):
                cleaned_response = cleaned_response[7:]
            elif cleaned_response.startswith('```'):
                cleaned_response = cleaned_response[3:]
            
            if cleaned_response.endswith('```'):
                cleaned_response = cleaned_response[:-3]
            
            cleaned_response = cleaned_response.strip()
            
            # Remove control characters
            import re
            cleaned_response = re.sub(r'[\x00-\x1f\x7f-\x9f]', ' ', cleaned_response)
            cleaned_response = cleaned_response.replace('\\"', '"')
            cleaned_response = re.sub(r'\s+', ' ', cleaned_response)
            
            # Parse JSON
            try:
                script_json = json.loads(cleaned_response)
            except json.JSONDecodeError:
                start = cleaned_response.find('{')
                end = cleaned_response.rfind('}') + 1
                
                if start != -1 and end > start:
                    json_str = cleaned_response[start:end]
                    json_str = re.sub(r'[\x00-\x1f\x7f-\x9f]', ' ', json_str)
                    json_str = re.sub(r'\s+', ' ', json_str)
                    script_json = json.loads(json_str)
                else:
                    raise
            
            # VALIDATE: Check scene count
            num_scenes = len(script_json.get('scenes', []))
            
            if num_scenes < config['num_scenes']:
                print(f"⚠️  Warning: Only {num_scenes} scenes generated, need {config['num_scenes']}")
                
                if attempt < max_retries - 1:
                    print(f"   Retrying to get all {config['num_scenes']} scenes...\n")
                    continue
                else:
                    print(f"   Proceeding with {num_scenes} scenes (not ideal)\n")
            else:
                print(f"✅ Generated {num_scenes} scenes (target: {config['num_scenes']})")
            
            # Add config info
            script_json['config'] = {
                'length': video_length,
                'name': config['name']
            }
            
            # Save
            os.makedirs('scripts', exist_ok=True)
            filename = f'scripts/{topic.replace(" ", "_")}_{video_length}_script.json'
            
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(script_json, f, indent=2, ensure_ascii=False)
            
            print(f"✅ Script generated successfully!")
            print(f"📄 Saved to: {filename}")
            print(f"📊 Total scenes: {len(script_json['scenes'])}")
            print(f"⏱️  Total duration: {script_json['total_duration']} seconds")
            print(f"🎯 Detail level: {script_json.get('detail_level', 'N/A')}\n")
            
            return script_json
            
        except Exception as e:
            print(f"❌ Attempt {attempt + 1} failed: {str(e)}")
            
            if attempt == max_retries - 1:
                print(f"\n❌ All {max_retries} attempts failed")
                
                with open('debug_script_response.txt', 'w', encoding='utf-8') as f:
                    f.write("=== RAW RESPONSE ===\n")
                    f.write(response)
                    f.write("\n\n=== CLEANED RESPONSE ===\n")
                    f.write(cleaned_response if 'cleaned_response' in locals() else "N/A")
                
                print("📄 Debug info saved to debug_script_response.txt")
                return None
            
            print(f"   Retrying...\n")
            continue
    
    return None


def display_script(script_json):
    """Display script in readable format"""
    
    print("\n" + "="*60)
    print(f"SCRIPT PREVIEW: {script_json['topic']}")
    print("="*60 + "\n")
    
    print(f"Duration: {script_json['total_duration']} seconds")
    print(f"\nFull Narration:\n{script_json['narration_script']}\n")
    
    print("-"*60)
    print("SCENE BREAKDOWN:")
    print("-"*60 + "\n")
    
    for scene in script_json['scenes']:
        print(f"Scene {scene['scene_number']}: {scene['concept']}")
        print(f"  Duration: {scene['duration']}s")
        print(f"  Voiceover: {scene['voiceover_text']}")
        print(f"  Visual: {scene['visual_description']}")
        print()


# Test the script generator
if __name__ == "__main__":
    # Test with sample topics
    test_topics = [
        "How HTTP Works",
        "How DNS Works",
        "TCP vs UDP"
    ]
    
    print("\n🎬 STAGE 1: Script Generation Test\n")
    
    # Generate script for first topic
    topic = test_topics[0]
    script = generate_script(topic)
    
    if script:
        display_script(script)
        print("\n✅ Stage 1 test complete!")
    else:
        print("\n❌ Stage 1 test failed!")
