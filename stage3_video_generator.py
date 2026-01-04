from manim import *
import json
import os
import re

config.quality = "medium_quality"
config.preview = False

class UniversalGeneratedScene(Scene):
    """Universal scene generator with topic-specific templates"""
    
    def __init__(self, blueprint_data, **kwargs):
        self.blueprint = blueprint_data
        self.topic = blueprint_data.get('topic', 'Unknown Topic')
        super().__init__(**kwargs)
    
    def construct(self):
        self.camera.background_color = "#1a1a1a"
        
        # Use generic for ALL topics
        self.render_generic_animation()
    
    # ==========================================
    # GENERIC VISUALIZATION (SMART)
    # ==========================================
    
    def render_generic_animation(self):
        """Smart generic visualization that reads actual content"""
        
        # Title
        title = Text(self.topic[:40], font_size=28, color=WHITE)
        self.play(Write(title))
        self.wait(1.8)
        self.play(FadeOut(title))
        
        # Process each scene intelligently
        for i, scene_data in enumerate(self.blueprint.get('storyboard', [])[:6]):
            # Store current scene for access in render methods
            self.current_scene_data = scene_data
            
            # Get text from element_list
            text_content = ""
            for element in scene_data.get('element_list', []):
                if element.get('type') == 'text':
                    text_content = element.get('content', '')
                    break
            
            concept = scene_data.get('concept', text_content if text_content else f"Scene {i+1}")
            narration = scene_data.get('narration', text_content)
            
            # Analyze concept to choose visualization
            concept_lower = (concept + ' ' + narration).lower()
            
            # Smart detection
            if any(word in concept_lower for word in ['flow', 'process', 'step', 'first', 'then', 'finally', 'handshake', 'connection', 'request', 'response']):
                self.render_process_scene(concept, narration)
            elif any(word in concept_lower for word in ['architecture', 'layer', 'component', 'structure', 'stack']):
                self.render_architecture_scene(concept, narration)
            elif any(word in concept_lower for word in ['difference', 'vs', 'compare', 'between', 'unlike']):
                self.render_comparison_scene(concept, narration)
            elif any(word in concept_lower for word in ['how', 'works', 'mechanism', 'internal', 'inside']):
                self.render_mechanism_scene(concept, narration)
            elif any(word in concept_lower for word in ['benefit', 'advantage', 'feature', 'why', 'important', 'use case']):
                self.render_benefits_scene(concept, narration)
            else:
                self.render_concept_scene(concept, narration)
        
        # Summary
        summary = Text("Key Concepts Covered", font_size=26, color=WHITE)
        self.play(Write(summary))
        self.wait(2)
        self.play(FadeOut(summary))
    
    # ==========================================
    # SMART SCENE RENDERERS
    # ==========================================
    
    def render_process_scene(self, concept, narration):
        """Flowchart with actual content and arrows"""
        
        # Get scene data
        scene_data = self.current_scene_data
        
        # Extract labels from blueprint
        labels = []
        for element in scene_data.get('element_list', []):
            label = element.get('label', '')
            if label and len(label) > 1 and element.get('type') in ['rectangle', 'circle']:
                labels.append(label)
        
        # Get text content
        text_content = ""
        for element in scene_data.get('element_list', []):
            if element.get('type') == 'text':
                text_content = element.get('content', '')
                break
        
        # Fallback: extract from narration
        if not labels:
            words = [w.strip('.,!?:') for w in narration.split() if len(w) > 3]
            labels = [w.capitalize() for w in words[:4] if w.capitalize() not in ['This', 'That', 'With', 'From']]
        
        if len(labels) < 2:
            labels = ["Start", "Process", "End"]
        
        print(f"   📌 Rendering flow: {labels}")
        
        # Title from text content
        title = Text(text_content[:60] if text_content else concept[:45], font_size=16, color=YELLOW).to_edge(UP, buff=0.3)
        self.play(Write(title, run_time=0.4))
        
        # Create flowchart boxes
        boxes = []
        arrows = []
        num = min(len(labels), 4)
        
        if num <= 2:
            # Horizontal layout for 2 items
            spacing = 4
            start_x = -2
            for i, label in enumerate(labels[:2]):
                box = RoundedRectangle(
                    corner_radius=0.2, width=2.5, height=1.5,
                    color=BLUE, fill_opacity=0.3, stroke_width=4
                )
                box.shift(RIGHT * (start_x + i * spacing))
                text = Text(label[:20], font_size=15, color=WHITE).move_to(box)
                boxes.append(VGroup(box, text))
                
                if i == 0:
                    arrow = Arrow(box.get_right(), box.get_right() + RIGHT * 1.5, 
                                color=YELLOW, stroke_width=5, buff=0.1)
                    arrows.append(arrow)
        
        elif num == 3:
            # Triangle layout
            positions = [UP * 1.5, DOWN * 1.5 + LEFT * 2, DOWN * 1.5 + RIGHT * 2]
            for i, (label, pos) in enumerate(zip(labels[:3], positions)):
                box = RoundedRectangle(
                    corner_radius=0.2, width=2, height=1.2,
                    color=BLUE, fill_opacity=0.3, stroke_width=4
                )
                box.shift(pos)
                text = Text(label[:18], font_size=14, color=WHITE).move_to(box)
                boxes.append(VGroup(box, text))
                
                if i < 2:
                    next_box = boxes[i].submobjects[0]
                    if i == 0:
                        arrow = Arrow(next_box.get_bottom(), positions[1] + UP * 0.6,
                                    color=YELLOW, stroke_width=4, buff=0.1)
                    else:
                        arrow = Arrow(boxes[1].submobjects[0].get_right(), positions[2] + LEFT * 1,
                                    color=YELLOW, stroke_width=4, buff=0.1)
                    arrows.append(arrow)
        
        else:
            # Horizontal flow for 4+
            spacing = 2.0
            start_x = -(num - 1) * spacing / 2
            for i, label in enumerate(labels[:num]):
                box = RoundedRectangle(
                    corner_radius=0.15, width=1.7, height=1,
                    color=BLUE, fill_opacity=0.3, stroke_width=3
                )
                box.shift(RIGHT * (start_x + i * spacing))
                text = Text(label[:15], font_size=13, color=WHITE).move_to(box)
                boxes.append(VGroup(box, text))
                
                if i < num - 1:
                    arrow = Arrow(
                        box.get_right(), box.get_right() + RIGHT * 0.3,
                        color=YELLOW, stroke_width=4, buff=0.1
                    )
                    arrows.append(arrow)
        
        # Animate
        for i, box in enumerate(boxes):
            self.play(FadeIn(box, scale=0.9), run_time=0.25)
            if i < len(arrows):
                self.play(Create(arrows[i]), run_time=0.2)
        
        self.wait(1.8)
        self.play(*[FadeOut(b) for b in boxes], *[FadeOut(a) for a in arrows], FadeOut(title), run_time=0.3)
    
    def render_architecture_scene(self, concept, narration):
        """Layered architecture"""
        scene_data = self.current_scene_data
        
        # Extract labels
        labels = []
        for element in scene_data.get('element_list', []):
            label = element.get('label', '')
            if label and len(label) > 1:
                labels.append(label)
        
        if len(labels) < 3:
            labels = ["Layer 1", "Layer 2", "Layer 3"]
        
        # Get text
        text_content = ""
        for element in scene_data.get('element_list', []):
            if element.get('type') == 'text':
                text_content = element.get('content', '')
                break
        
        print(f"   📌 Rendering architecture: {labels[:3]}")
        
        title = Text(text_content[:60] if text_content else concept[:45], font_size=16, color=YELLOW).to_edge(UP, buff=0.3)
        self.play(Write(title, run_time=0.4))
        
        blocks = []
        for i, comp in enumerate(labels[:3]):
            block = RoundedRectangle(
                corner_radius=0.1, width=5, height=0.9,
                color=BLUE, fill_opacity=0.2 + i * 0.15, stroke_width=3
            )
            block.shift(UP * (1.2 - i * 1.2))
            label = Text(comp[:25], font_size=15, color=WHITE).move_to(block)
            blocks.append(VGroup(block, label))
        
        for block in blocks:
            self.play(FadeIn(block, shift=DOWN * 0.2), run_time=0.5)
        
        self.wait(1.8)
        self.play(*[FadeOut(b) for b in blocks], FadeOut(title), run_time=0.5)
    
    def render_comparison_scene(self, concept, narration):
        """Side-by-side comparison"""
        scene_data = self.current_scene_data
        
        # Extract labels
        labels = []
        for element in scene_data.get('element_list', []):
            label = element.get('label', '')
            if label and len(label) > 1:
                labels.append(label)
        
        left_text = labels[0] if len(labels) > 0 else "Option A"
        right_text = labels[1] if len(labels) > 1 else "Option B"
        
        # Get text
        text_content = ""
        for element in scene_data.get('element_list', []):
            if element.get('type') == 'text':
                text_content = element.get('content', '')
                break
        
        print(f"   📌 Rendering comparison: {left_text} vs {right_text}")
        
        title = Text(text_content[:60] if text_content else concept[:45], font_size=16, color=YELLOW).to_edge(UP, buff=0.3)
        self.play(Write(title, run_time=0.4))
        
        left = RoundedRectangle(corner_radius=0.15, width=2.5, height=2, color=BLUE, fill_opacity=0.3, stroke_width=3).shift(LEFT * 3)
        left_label = Text(left_text[:20], font_size=16, color=WHITE).move_to(left)
        
        right = RoundedRectangle(corner_radius=0.15, width=2.5, height=2, color=RED, fill_opacity=0.3, stroke_width=3).shift(RIGHT * 3)
        right_label = Text(right_text[:20], font_size=16, color=WHITE).move_to(right)
        
        vs = Text("VS", font_size=26, color=YELLOW, weight=BOLD)
        
        self.play(FadeIn(VGroup(left, left_label)), run_time=0.3)
        self.play(Write(vs), run_time=0.2)
        self.play(FadeIn(VGroup(right, right_label)), run_time=0.3)
        self.wait(1.8)
        self.play(FadeOut(VGroup(left, left_label, right, right_label, vs, title)), run_time=0.3)
    
    def render_mechanism_scene(self, concept, narration):
        """How it works internally"""
        scene_data = self.current_scene_data
        
        # Extract labels
        labels = []
        for element in scene_data.get('element_list', []):
            label = element.get('label', '')
            if label and len(label) > 1:
                labels.append(label)
        
        center_text = labels[0][:20] if labels else "Core"
        
        # Get text
        text_content = ""
        for element in scene_data.get('element_list', []):
            if element.get('type') == 'text':
                text_content = element.get('content', '')
                break
        
        print(f"   📌 Rendering mechanism: {center_text}")
        
        title = Text(text_content[:60] if text_content else concept[:45], font_size=16, color=YELLOW).to_edge(UP, buff=0.3)
        self.play(Write(title, run_time=0.4))
        
        center = RoundedRectangle(corner_radius=0.2, width=3, height=2, color=BLUE, fill_opacity=0.3, stroke_width=3)
        label = Text(center_text, font_size=16, color=WHITE).move_to(center)
        
        self.play(FadeIn(VGroup(center, label), scale=0.8), run_time=0.4)
        
        input_arrow = Arrow(LEFT * 5, center.get_left(), color=GREEN, stroke_width=4, buff=0.1)
        input_label = Text("Input", font_size=13, color=GREEN).next_to(input_arrow, UP, buff=0.1)
        
        output_arrow = Arrow(center.get_right(), RIGHT * 5, color=YELLOW, stroke_width=4, buff=0.1)
        output_label = Text("Output", font_size=13, color=YELLOW).next_to(output_arrow, UP, buff=0.1)
        
        self.play(Create(input_arrow), Write(input_label), run_time=0.25)
        self.play(Create(output_arrow), Write(output_label), run_time=0.25)
        self.wait(1.8)
        self.play(FadeOut(VGroup(center, label, input_arrow, input_label, output_arrow, output_label, title)), run_time=0.3)
    
    def render_benefits_scene(self, concept, narration):
        """Benefits/features list"""
        scene_data = self.current_scene_data
        
        # Extract labels
        labels = []
        for element in scene_data.get('element_list', []):
            label = element.get('label', '')
            if label and len(label) > 1:
                labels.append(label)
        
        # Get text
        text_content = ""
        for element in scene_data.get('element_list', []):
            if element.get('type') == 'text':
                text_content = element.get('content', '')
                break
        
        # Use labels or extract from narration
        if not labels:
            sentences = narration.split('.')[:3]
            labels = []
            for sent in sentences:
                words = sent.strip().split()[:5]
                if words:
                    labels.append(' '.join(words))
        
        if not labels:
            labels = ["Feature 1", "Feature 2", "Feature 3"]
        
        print(f"   📌 Rendering benefits: {len(labels)} items")
        
        title = Text(text_content[:60] if text_content else concept[:45], font_size=16, color=YELLOW).to_edge(UP, buff=0.3)
        self.play(Write(title, run_time=0.4))
        
        bullets = VGroup()
        for i, point in enumerate(labels[:4]):
            bullet = Text(f"• {point[:35]}", font_size=15, color=WHITE)
            bullet.shift(UP * (1.2 - i * 0.8))
            bullets.add(bullet)
        
        for bullet in bullets:
            self.play(Write(bullet), run_time=0.3)
        
        self.wait(1.8)
        self.play(FadeOut(bullets), FadeOut(title), run_time=0.3)
    
    def render_concept_scene(self, concept, narration):
        """Show actual text content in card"""
        
        scene_data = self.current_scene_data
        
        # Get text from blueprint
        text_content = ""
        for element in scene_data.get('element_list', []):
            if element.get('type') == 'text':
                text_content = element.get('content', '')
                break
        
        # Use narration if no text
        display_text = text_content if text_content else narration
        
        # Get labels for bullet points
        labels = []
        for element in scene_data.get('element_list', []):
            label = element.get('label', '')
            if label and len(label) > 1:
                labels.append(label)
        
        print(f"   📌 Rendering concept: {concept[:30]}")
        
        # Title
        title = Text(concept[:50], font_size=18, color=YELLOW).to_edge(UP, buff=0.3)
        self.play(Write(title, run_time=0.4))
        
        if labels and len(labels) >= 2:
            # Show as list
            bullets = VGroup()
            for i, label in enumerate(labels[:4]):
                bullet = Text(f"• {label[:30]}", font_size=15, color=WHITE)
                bullet.shift(UP * (1.2 - i * 0.8))
                bullets.add(bullet)
            
            for bullet in bullets:
                self.play(Write(bullet), run_time=0.5)
            
            self.wait(1.8)
            self.play(FadeOut(bullets), FadeOut(title), run_time=0.5)
        
        else:
            # Show as card
            box = RoundedRectangle(corner_radius=0.2, width=6.5, height=2.5, 
                                   color=BLUE, fill_opacity=0.2, stroke_width=3)
            
            desc = Text(display_text[:100], font_size=14, color=WHITE)
            desc.move_to(box)
            desc.set_width(min(desc.width, 6))
            
            self.play(FadeIn(box), Write(desc), run_time=0.5)
            self.wait(1.8)
            self.play(FadeOut(VGroup(title, box, desc)), run_time=0.5)


# ==========================================
# VIDEO GENERATOR FUNCTION
# ==========================================
def generate_video_windows(blueprint_json, topic):
    """Generate video from blueprint"""
    
    print(f"\n{'='*60}")
    print(f"STAGE 3: Generating Video for '{topic}'")
    print(f"{'='*60}\n")
    
    print("🎬 Rendering with Manim...")
    print("⏳ Please wait 30-60 seconds...\n")
    
    try:
        os.makedirs('output', exist_ok=True)
        output_name = topic.replace(' ', '_').replace(',', '').replace("'", '')
        config.output_file = output_name
        
        scene = UniversalGeneratedScene(blueprint_json)
        scene.render()
        
        # Find video in multiple possible locations
        video_path = None
        possible_paths = [
            os.path.join('media', 'videos', '720p30'),
            os.path.join('media', 'videos', '480p15'),
            os.path.join('media', 'videos', '1080p60')
        ]
        
        print("🔍 Searching for generated video...\n")
        
        for media_videos in possible_paths:
            if os.path.exists(media_videos):
                mp4_files = [f for f in os.listdir(media_videos) if f.endswith('.mp4')]
                if mp4_files:
                    latest_file = max(mp4_files, key=lambda f: os.path.getmtime(os.path.join(media_videos, f)))
                    video_path = os.path.join(media_videos, latest_file)
                    print(f"✅ Found video: {video_path}")
                    break
        
        # If not found, search entire media folder
        if not video_path and os.path.exists('media'):
            print("   Searching entire media folder...")
            for root, dirs, files in os.walk('media'):
                for file in files:
                    if file.endswith('.mp4') and output_name in file:
                        video_path = os.path.join(root, file)
                        print(f"✅ Found video: {video_path}")
                        break
                if video_path:
                    break
        
        # Copy to output folder
        if video_path and os.path.exists(video_path):
            import shutil
            final_path = f"output/{output_name}_FINAL.mp4"
            shutil.copy(video_path, final_path)
            
            print(f"\n{'='*60}")
            print(f"✅ VIDEO COMPLETE!")
            print(f"📹 Output: {final_path}")
            print(f"💾 Size: {os.path.getsize(final_path) / (1024*1024):.2f} MB")
            print(f"{'='*60}\n")
            
            return final_path
        else:
            print(f"\n❌ Video not found in any location")
            print(f"   Searched: {possible_paths}")
            return None
    
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return None



if __name__ == "__main__":
    print("\n🎬 Video Generator Ready\n")
