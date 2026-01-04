import json
import os
import g4f


def load_style_profile():
    """Load the manual style analysis from PART A"""
    try:
        with open('manual_analysis/style_profile.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print("⚠️  Warning: style_profile.json not found. Using default style.")
        # Default style profile
        return {
            "style_classification": {
                "primary": "2D explainer",
                "secondary": "flowchart + arrow animations"
            },
            "color_palette": {
                "background": "#1a1a1a",
                "client_color": "#4A90E2",
                "server_color": "#F5A623",
                "text_color": "#FFFFFF"
            },
            "animation_settings": {
                "entry_animation": "fade_in",
                "timing_per_concept": 5
            }
        }


def generate_blueprint(script_json, style_profile):
    """
    Stage 2: Script → Animation Blueprint (AI Automatic)
    
    Input: script_json + manual style_profile
    Output: Storyboard with element_list, animation_instructions, 
            timing, transitions, asset generation prompts
    """
    
    topic = script_json['topic']
    
    print(f"\n{'='*60}")
    print(f"STAGE 2: Generating Blueprint for '{topic}'")
    print(f"{'='*60}\n")
    
    prompt = f"""You are an animation blueprint designer. Convert this script into a detailed animation blueprint.

SCRIPT:
{json.dumps(script_json, indent=2)}

STYLE PROFILE TO FOLLOW:
{json.dumps(style_profile, indent=2)}

Create a detailed animation blueprint. Return ONLY valid JSON in this format:

{{
  "topic": "{topic}",
  "style_profile": "2D explainer + flowchart animation",
  "storyboard": [
    {{
      "scene_number": 1,
      "concept": "Main concept or title for this scene",
      "narration": "Detailed explanation text for this scene from the script",
      "duration": 5,
      "visual_elements": ["rectangle", "text", "arrow"],
      "element_list": [
        {{
          "type": "rectangle",
          "color": "#4A90E2",
          "width": 2,
          "height": 1.5,
          "position": "left",
          "label": "Client"
        }},
        {{
          "type": "text",
          "content": "How HTTP Works",
          "font_size": 48,
          "color": "#FFFFFF",
          "position": "center"
        }}
      ],
      "animation_instructions": [
        "Fade in title text at center",
        "Hold for 3 seconds",
        "Fade out"
      ],
      "timing": "0-5 seconds",
      "transitions": "fade_in, fade_out",
      "asset_prompts": "Clean title card with dark background"
    }}
  ]
}}

Rules:
- CRITICAL: Each scene MUST include "concept" and "narration" fields extracted from the script
- The "concept" field should be the main idea/title of the scene from script
- The "narration" field should be the detailed explanation text from script (at least 50 words)
- Use EXACT colors from style_profile
- Each scene matches script scenes in order
- Include position (left/center/right/top/bottom)
- Animation instructions should be step-by-step
- Keep it simple: rectangles, arrows, text only
- Follow "2D explainer + flowchart" style
- DO NOT wrap in markdown code blocks"""

    try:
        print("🎨 Calling AI to generate blueprint...")
        
        response = g4f.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}]
        )
        
        # Clean response - remove markdown code blocks
        cleaned_response = response.strip()
        
        # Remove ```json and ``` if present
        if cleaned_response.startswith('```json'):
            cleaned_response = cleaned_response[7:]  # Remove ```json
        elif cleaned_response.startswith('```'):
            cleaned_response = cleaned_response[3:]  # Remove ```
        
        if cleaned_response.endswith('```'):
            cleaned_response = cleaned_response[:-3]  # Remove trailing ```
        
        cleaned_response = cleaned_response.strip()
        
        # Parse JSON
        blueprint_json = json.loads(cleaned_response)
        
        # Verify that concept and narration fields exist in scenes
        for i, scene in enumerate(blueprint_json.get('storyboard', [])):
            if 'concept' not in scene:
                # Try to extract from script if missing
                script_scenes = script_json.get('scenes', [])
                if i < len(script_scenes):
                    scene['concept'] = script_scenes[i].get('concept', f'Scene {i+1}')
                else:
                    scene['concept'] = f'Scene {i+1}'
            
            if 'narration' not in scene:
                # Try to extract from script if missing
                script_scenes = script_json.get('scenes', [])
                if i < len(script_scenes):
                    scene['narration'] = script_scenes[i].get('narration', '')
                else:
                    scene['narration'] = ''
        
        # Create blueprints directory
        os.makedirs('blueprints', exist_ok=True)
        
        # Save blueprint
        filename = f'blueprints/{topic.replace(" ", "_")}_blueprint.json'
        with open(filename, 'w') as f:
            json.dump(blueprint_json, f, indent=2)
        
        print(f"✅ Blueprint generated successfully!")
        print(f"📄 Saved to: {filename}")
        print(f"📊 Total scenes: {len(blueprint_json['storyboard'])}")
        print(f"🎨 Style: {blueprint_json['style_profile']}\n")
        
        return blueprint_json
        
    except json.JSONDecodeError as e:
        print(f"❌ Error: AI response was not valid JSON")
        print(f"Error details: {str(e)}")
        print(f"Response preview: {response[:300]}...")
        
        # Try to save the raw response for debugging
        with open('debug_response.txt', 'w') as f:
            f.write(response)
        print("📄 Raw response saved to debug_response.txt")
        
        return None
        
    except Exception as e:
        print(f"❌ Error generating blueprint: {str(e)}")
        return None


def display_blueprint(blueprint_json):
    """Display blueprint in readable format"""
    
    print("\n" + "="*60)
    print(f"BLUEPRINT PREVIEW: {blueprint_json['topic']}")
    print("="*60 + "\n")
    
    print(f"Style: {blueprint_json['style_profile']}\n")
    
    print("-"*60)
    print("STORYBOARD:")
    print("-"*60 + "\n")
    
    for scene in blueprint_json['storyboard']:
        print(f"Scene {scene['scene_number']} ({scene['timing']})")
        print(f"  Concept: {scene.get('concept', 'N/A')}")
        print(f"  Narration: {scene.get('narration', 'N/A')[:60]}...")
        print(f"  Visual Elements: {', '.join(scene['visual_elements'])}")
        print(f"  Element Details:")
        
        for elem in scene['element_list']:
            if elem['type'] == 'rectangle':
                print(f"    - Box: {elem.get('label', 'No label')} ({elem['color']}) at {elem['position']}")
            elif elem['type'] == 'arrow':
                print(f"    - Arrow: {elem.get('from_pos', '?')} → {elem.get('to_pos', '?')} ({elem['color']})")
            elif elem['type'] == 'text':
                print(f"    - Text: '{elem['content'][:40]}...' at {elem['position']}")
        
        print(f"  Animation Steps:")
        for i, step in enumerate(scene['animation_instructions'], 1):
            print(f"    {i}. {step}")
        
        print(f"  Transitions: {scene['transitions']}")
        print()


# Test the blueprint generator
if __name__ == "__main__":
    print("\n🎨 STAGE 2: Blueprint Generation Test\n")
    
    # Load style profile
    style_profile = load_style_profile()
    print("✅ Loaded style profile")
    
    # Load script from Stage 1
    script_file = 'scripts/How_HTTP_Works_script.json'
    
    if os.path.exists(script_file):
        with open(script_file, 'r') as f:
            script_json = json.load(f)
        print(f"✅ Loaded script from {script_file}\n")
        
        # Generate blueprint
        blueprint = generate_blueprint(script_json, style_profile)
        
        if blueprint:
            display_blueprint(blueprint)
            print("\n✅ Stage 2 test complete!")
        else:
            print("\n❌ Stage 2 test failed!")
    else:
        print(f"❌ Script file not found: {script_file}")
        print("Run stage1_script_generator.py first!")
