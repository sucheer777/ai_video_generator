from manim import *
import json

# Scene data
SCENES = [
  {
    "scene_number": 1,
    "duration": 7,
    "visual_elements": [
      "rectangle",
      "arrow",
      "text"
    ],
    "element_list": [
      {
        "type": "rectangle",
        "color": "#4A90E2",
        "width": 2,
        "height": 1,
        "position": "left",
        "label": "Client"
      },
      {
        "type": "rectangle",
        "color": "#F5A623",
        "width": 2,
        "height": 1,
        "position": "right",
        "label": "Server"
      },
      {
        "type": "arrow",
        "color": "#FFFFFF",
        "start": "Client",
        "end": "Server",
        "label": "Two-way data flow"
      },
      {
        "type": "text",
        "content": "Web sockets provide a two-way communication channel over a single TCP connection.",
        "font_size": 24,
        "color": "#FFFFFF",
        "position": "center"
      }
    ],
    "animation_instructions": [
      "Fade in client and server rectangles from left and right respectively",
      "Draw arrows indicating bi-directional flow",
      "Display explanatory text at the center",
      "Hold for the scene duration",
      "Fade out all elements"
    ],
    "timing": "0-7 seconds",
    "transitions": "fade_in, draw_arrows, fade_out",
    "asset_prompts": "Simple flowchart with arrows indicating two-way communication"
  },
  {
    "scene_number": 2,
    "duration": 7,
    "visual_elements": [
      "rectangle",
      "arrow",
      "text"
    ],
    "element_list": [
      {
        "type": "rectangle",
        "color": "#4A90E2",
        "width": 2,
        "height": 1,
        "position": "left",
        "label": "Client"
      },
      {
        "type": "rectangle",
        "color": "#F5A623",
        "width": 2,
        "height": 1,
        "position": "right",
        "label": "Server"
      },
      {
        "type": "arrow",
        "color": "#FFFFFF",
        "start": "Client",
        "end": "Server",
        "label": "HTTP Handshake"
      },
      {
        "type": "text",
        "content": "A handshake upgrades HTTP to WebSocket protocol.",
        "font_size": 24,
        "color": "#FFFFFF",
        "position": "center"
      }
    ],
    "animation_instructions": [
      "Fade in client and server rectangles",
      "Draw arrow labeled 'HTTP Handshake' from client to server",
      "Display explanation text beneath",
      "Maintain for scene duration",
      "Fade out elements"
    ],
    "timing": "0-7 seconds",
    "transitions": "fade_in, draw_arrow, fade_out",
    "asset_prompts": "Diagram illustrating handshake process with labeled arrow"
  },
  {
    "scene_number": 3,
    "duration": 7,
    "visual_elements": [
      "rectangle",
      "arrow",
      "text"
    ],
    "element_list": [
      {
        "type": "rectangle",
        "color": "#4A90E2",
        "width": 2,
        "height": 1,
        "position": "left",
        "label": "Client"
      },
      {
        "type": "rectangle",
        "color": "#F5A623",
        "width": 2,
        "height": 1,
        "position": "right",
        "label": "Server"
      },
      {
        "type": "arrow",
        "color": "#FFFFFF",
        "start": "Client",
        "end": "Server",
        "label": "Data Transmission"
      },
      {
        "type": "arrow",
        "color": "#FFFFFF",
        "start": "Server",
        "end": "Client",
        "label": "Data Transmission"
      },
      {
        "type": "text",
        "content": "Data flows seamlessly in both directions without re-connection.",
        "font_size": 24,
        "color": "#FFFFFF",
        "position": "center"
      }
    ],
    "animation_instructions": [
      "Fade in client and server rectangles",
      "Draw bidirectional arrows labeled 'Data Transmission'",
      "Display explanation text in the center",
      "Hold scene",
      "Fade out elements"
    ],
    "timing": "0-7 seconds",
    "transitions": "fade_in, draw_both_arrows, fade_out",
    "asset_prompts": "Flowchart showing continuous data packets moving back and forth"
  },
  {
    "scene_number": 4,
    "duration": 7,
    "visual_elements": [
      "rectangle",
      "arrow",
      "text"
    ],
    "element_list": [
      {
        "type": "rectangle",
        "color": "#4A90E2",
        "width": 2,
        "height": 1,
        "position": "left",
        "label": "Client"
      },
      {
        "type": "rectangle",
        "color": "#F5A623",
        "width": 2,
        "height": 1,
        "position": "right",
        "label": "Server"
      },
      {
        "type": "arrow",
        "color": "#FFFFFF",
        "start": "Client",
        "end": "Server",
        "label": "Close Frame"
      },
      {
        "type": "arrow",
        "color": "#FFFFFF",
        "start": "Server",
        "end": "Client",
        "label": "Close Frame"
      },
      {
        "type": "text",
        "content": "Either can initiate closure with a close frame, ending the connection.",
        "font_size": 24,
        "color": "#FFFFFF",
        "position": "center"
      }
    ],
    "animation_instructions": [
      "Fade in client and server rectangles",
      "Draw arrows labeled 'Close Frame' in both directions",
      "Display closing explanation text",
      "Hold for scene duration",
      "Fade out all elements"
    ],
    "timing": "0-7 seconds",
    "transitions": "fade_in, draw_both_arrows, fade_out",
    "asset_prompts": "Animation of connection closing with frames visual"
  },
  {
    "scene_number": 5,
    "duration": 7,
    "visual_elements": [
      "rectangle",
      "icon",
      "text"
    ],
    "element_list": [
      {
        "type": "rectangle",
        "color": "#4A90E2",
        "width": 2,
        "height": 1,
        "position": "left",
        "label": "Client"
      },
      {
        "type": "rectangle",
        "color": "#F5A623",
        "width": 2,
        "height": 1,
        "position": "right",
        "label": "Server"
      },
      {
        "type": "icon",
        "content": "Chat Icon",
        "color": "#FFFFFF",
        "position": "center",
        "label": "Use Cases"
      },
      {
        "type": "text",
        "content": "Web sockets are used for real-time applications like chat, gaming, and notifications.",
        "font_size": 24,
        "color": "#FFFFFF",
        "position": "bottom"
      }
    ],
    "animation_instructions": [
      "Fade in client and server rectangles",
      "Display icons representing applications (chat, game, notification)",
      "Overlay a central icon labeled 'Use Cases'",
      "Show descriptive text below",
      "Hold scene",
      "Fade out all elements"
    ],
    "timing": "0-7 seconds",
    "transitions": "fade_in, display_icons, fade_out",
    "asset_prompts": "Icons representing chat, gaming, notifications connected via web sockets"
  }
]

(Scene):
    """AI-powered scene that analyzes and visualizes concepts dynamically"""
    
    def __init__(self, scene_data, **kwargs):
        self.scene_data = scene_data
        self.concept = scene_data.get('concept', 'Unknown Concept')
        self.narration = scene_data.get('narration', '')
        
        # Theme colors
        self.primary_color = "#3498db"
        self.secondary_color = "#e74c3c"
        self.accent_color = "#f39c12"
        self.success_color = "#2ecc71"
        
        super().__init__(**kwargs)
    
    def construct(self):
        self.camera.background_color = "#1a1a1a"
        
        # Ask AI to analyze the concept and choose visualization
        viz_type = self.analyze_concept_with_ai(self.concept)
        
        print(f"🎨 Scene: {self.concept[:50]}")
        print(f"   Visualization: {viz_type}\n")
        
        # Render based on AI decision
        if viz_type == "PROCESS":
            self.render_process_flow()
        elif viz_type == "ARCHITECTURE":
            self.render_architecture()
        elif viz_type == "COMPARISON":
            self.render_comparison()
        elif viz_type == "MECHANISM":
            self.render_mechanism()
        elif viz_type == "TRANSFORMATION":
            self.render_transformation()
        else:
            self.render_concept()
    
    def analyze_concept_with_ai(self, concept_text):
        """Ask AI to classify the concept"""
        
        prompt = f"""Analyze this educational concept and choose the BEST visualization type:

Concept: "{concept_text}"

Choose ONE:
- PROCESS: Step-by-step flow with arrows (login → verify → token)
- ARCHITECTURE: System structure with components (encoder-decoder, layers)
- COMPARISON: Side-by-side differences (GET vs POST, before/after)
- MECHANISM: How something works internally (attention mechanism, engine)
- TRANSFORMATION: Data changing form (input → processing → output)

Respond with ONLY the type name."""

        try:
            response = client.models.generate_content(
                model='gemini-1.5-flash',
                contents=prompt
            )
            result = response.text.strip().upper()
            
            valid_types = ["PROCESS", "ARCHITECTURE", "COMPARISON", "MECHANISM", "TRANSFORMATION"]
            if result in valid_types:
                return result
            else:
                return "PROCESS"  # Default
                
        except Exception as e:
            print(f"⚠️ AI analysis failed: {e}")
            return "PROCESS"
    
    # ==========================================
    # PROCESS FLOW (arrows connecting steps)
    # ==========================================
    
    def render_process_flow(self):
        """Flowchart with arrows showing process steps"""
        
        # Title
        title = Text(self.concept[:45], font_size=20, color=self.accent_color)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title, run_time=0.5))
        
        # Extract key steps from narration using AI
        steps = self.extract_steps_from_narration()
        
        if len(steps) < 2:
            steps = ["Input", "Process", "Output"]
        
        # Create flowchart
        boxes = []
        arrows = []
        
        num_steps = min(len(steps), 4)  # Max 4 steps for clarity
        spacing = 2.5
        start_x = -(num_steps - 1) * spacing / 2
        
        for i, step in enumerate(steps[:num_steps]):
            # Create box
            box = RoundedRectangle(
                corner_radius=0.15,
                width=2,
                height=1.2,
                color=self.primary_color,
                fill_opacity=0.3,
                stroke_width=3
            )
            box.shift(RIGHT * (start_x + i * spacing))
            
            # Step text
            step_text = Text(step[:15], font_size=16, color=WHITE)
            step_text.move_to(box)
            
            boxes.append(VGroup(box, step_text))
            
            # Arrow to next step
            if i < num_steps - 1:
                arrow = Arrow(
                    box.get_right(),
                    box.get_right() + RIGHT * (spacing - 2),
                    color=self.accent_color,
                    stroke_width=4,
                    buff=0.1,
                    max_tip_length_to_length_ratio=0.2
                )
                arrows.append(arrow)
        
        # Animate flowchart
        for i, box_group in enumerate(boxes):
            self.play(FadeIn(box_group, scale=0.9), run_time=0.4)
            if i < len(arrows):
                self.play(Create(arrows[i]), run_time=0.3)
        
        self.wait(1.5)
        
        # Clear
        self.play(
            *[FadeOut(b) for b in boxes],
            *[FadeOut(a) for a in arrows],
            FadeOut(title),
            run_time=0.5
        )
    
    # ==========================================
    # ARCHITECTURE (components/layers)
    # ==========================================
    
    def render_architecture(self):
        """System architecture with components"""
        
        # Title
        title = Text(self.concept[:45], font_size=20, color=self.accent_color)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title, run_time=0.5))
        
        # Extract components
        components = self.extract_components_from_narration()
        
        if len(components) < 2:
            components = ["Input Layer", "Processing", "Output Layer"]
        
        # Create architecture diagram
        blocks = []
        num_components = min(len(components), 4)
        
        for i, comp in enumerate(components[:num_components]):
            # Stacked blocks
            block = RoundedRectangle(
                corner_radius=0.1,
                width=4,
                height=1,
                color=self.primary_color,
                fill_opacity=0.2 + i * 0.15,
                stroke_width=3
            )
            block.shift(UP * (2 - i * 1.3))
            
            # Component label
            label = Text(comp[:25], font_size=16, color=WHITE)
            label.move_to(block)
            
            blocks.append(VGroup(block, label))
        
        # Show architecture
        for block_group in blocks:
            self.play(FadeIn(block_group, shift=DOWN * 0.3), run_time=0.5)
        
        self.wait(1.5)
        
        # Clear
        self.play(*[FadeOut(b) for b in blocks], FadeOut(title), run_time=0.5)
    
    # ==========================================
    # COMPARISON (side by side)
    # ==========================================
    
    def render_comparison(self):
        """Side-by-side comparison"""
        
        # Title
        title = Text(self.concept[:45], font_size=20, color=self.accent_color)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title, run_time=0.5))
        
        # Extract comparison items
        items = self.extract_comparison_items()
        
        # Left side
        left_box = RoundedRectangle(
            corner_radius=0.15,
            width=2.5,
            height=2,
            color=self.primary_color,
            fill_opacity=0.3,
            stroke_width=3
        ).shift(LEFT * 3)
        
        left_label = Text(items[0][:20], font_size=18, color=WHITE)
        left_label.move_to(left_box)
        
        # Right side
        right_box = RoundedRectangle(
            corner_radius=0.15,
            width=2.5,
            height=2,
            color=self.secondary_color,
            fill_opacity=0.3,
            stroke_width=3
        ).shift(RIGHT * 3)
        
        right_label = Text(items[1][:20], font_size=18, color=WHITE)
        right_label.move_to(right_box)
        
        # VS label
        vs_label = Text("VS", font_size=28, color=self.accent_color, weight=BOLD)
        
        # Animate
        self.play(
            FadeIn(VGroup(left_box, left_label), shift=RIGHT * 0.5),
            FadeIn(VGroup(right_box, right_label), shift=LEFT * 0.5),
            run_time=0.6
        )
        self.play(Write(vs_label), run_time=0.3)
        self.wait(1.5)
        
        # Clear
        self.play(
            FadeOut(VGroup(left_box, left_label, right_box, right_label, vs_label, title)),
            run_time=0.5
        )
    
    # ==========================================
    # MECHANISM (how it works internally)
    # ==========================================
    
    def render_mechanism(self):
        """Show internal mechanism"""
        
        # Title
        title = Text(self.concept[:45], font_size=20, color=self.accent_color)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title, run_time=0.5))
        
        # Central component
        center_box = RoundedRectangle(
            corner_radius=0.2,
            width=3,
            height=2,
            color=self.primary_color,
            fill_opacity=0.3,
            stroke_width=3
        )
        
        center_label = Text("Core\nMechanism", font_size=18, color=WHITE)
        center_label.move_to(center_box)
        
        self.play(FadeIn(VGroup(center_box, center_label), scale=0.8), run_time=0.5)
        
        # Input/Output arrows
        input_arrow = Arrow(
            LEFT * 5, center_box.get_left(),
            color=self.success_color, stroke_width=4, buff=0.1
        )
        input_label = Text("Input", font_size=14, color=self.success_color)
        input_label.next_to(input_arrow, UP, buff=0.1)
        
        output_arrow = Arrow(
            center_box.get_right(), RIGHT * 5,
            color=self.accent_color, stroke_width=4, buff=0.1
        )
        output_label = Text("Output", font_size=14, color=self.accent_color)
        output_label.next_to(output_arrow, UP, buff=0.1)
        
        self.play(
            Create(input_arrow), Write(input_label),
            run_time=0.4
        )
        self.play(
            Create(output_arrow), Write(output_label),
            run_time=0.4
        )
        
        self.wait(1.5)
        
        # Clear
        self.play(
            FadeOut(VGroup(center_box, center_label, input_arrow, input_label, 
                          output_arrow, output_label, title)),
            run_time=0.5
        )
    
    # ==========================================
    # TRANSFORMATION (data changing)
    # ==========================================
    
    def render_transformation(self):
        """Show data transformation"""
        
        # Title
        title = Text(self.concept[:45], font_size=20, color=self.accent_color)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title, run_time=0.5))
        
        # Before state
        before_box = RoundedRectangle(
            corner_radius=0.15, width=2, height=1.5,
            color=self.secondary_color, fill_opacity=0.3, stroke_width=3
        ).shift(LEFT * 3.5)
        before_label = Text("Input\nData", font_size=16, color=WHITE)
        before_label.move_to(before_box)
        
        # After state
        after_box = RoundedRectangle(
            corner_radius=0.15, width=2, height=1.5,
            color=self.success_color, fill_opacity=0.3, stroke_width=3
        ).shift(RIGHT * 3.5)
        after_label = Text("Transformed\nData", font_size=16, color=WHITE)
        after_label.move_to(after_box)
        
        # Transform arrow
        transform_arrow = Arrow(
            before_box.get_right(), after_box.get_left(),
            color=self.accent_color, stroke_width=5, buff=0.2
        )
        transform_label = Text("Transform", font_size=14, color=self.accent_color)
        transform_label.next_to(transform_arrow, UP, buff=0.1)
        
        # Animate
        self.play(FadeIn(VGroup(before_box, before_label)), run_time=0.4)
        self.play(Create(transform_arrow), Write(transform_label), run_time=0.5)
        self.play(FadeIn(VGroup(after_box, after_label), scale=0.9), run_time=0.4)
        
        self.wait(1.5)
        
        # Clear
        self.play(
            FadeOut(VGroup(before_box, before_label, after_box, after_label,
                          transform_arrow, transform_label, title)),
            run_time=0.5
        )
    
    # ==========================================
    # CONCEPT (simple visual)
    # ==========================================
    
    def render_concept(self):
        """Simple concept visualization"""
        
        # Title + description
        title = Text(self.concept[:50], font_size=22, color=self.accent_color)
        title.to_edge(UP, buff=0.5)
        
        # Key visual
        visual = Circle(radius=1.5, color=self.primary_color, fill_opacity=0.2, stroke_width=4)
        icon = Text("💡", font_size=64).move_to(visual)
        
        # Short description
        desc = Text(self.narration[:60], font_size=14, color=WHITE)
        desc.next_to(visual, DOWN, buff=0.8)
        desc.set_width(min(desc.width, 10))
        
        self.play(Write(title), run_time=0.5)
        self.play(FadeIn(visual, scale=0.8), Write(icon), run_time=0.5)
        self.play(Write(desc), run_time=0.6)
        
        self.wait(1.5)
        
        self.play(FadeOut(VGroup(title, visual, icon, desc)), run_time=0.5)
    
    # ==========================================
    # AI EXTRACTION HELPERS (NEW GEMINI)
    # ==========================================
    
    def extract_steps_from_narration(self):
        """Use AI to extract process steps"""
        prompt = f"""Extract 3-4 key steps from this explanation as SHORT labels (2-3 words each):

"{self.narration}"

Respond ONLY with steps separated by | 
Example: Input Data | Process | Validate | Output"""

        try:
            response = client.models.generate_content(
                model='gemini-1.5-flash',
                contents=prompt
            )
            result = response.text.strip()
            steps = [s.strip() for s in result.split('|') if s.strip()]
            return steps[:4]
            
        except:
            return ["Start", "Process", "End"]
    
    def extract_components_from_narration(self):
        """Extract architecture components"""
        prompt = f"""Extract 3-4 system components from this explanation as SHORT labels (2-4 words):

"{self.narration}"

Respond ONLY with components separated by |
Example: Input Layer | Hidden Layer | Output Layer"""

        try:
            response = client.models.generate_content(
                model='gemini-1.5-flash',
                contents=prompt
            )
            result = response.text.strip()
            components = [c.strip() for c in result.split('|') if c.strip()]
            return components[:4]
            
        except:
            return ["Component 1", "Component 2", "Component 3"]
    
    def extract_comparison_items(self):
        """Extract items being compared"""
        prompt = f"""Extract the TWO items being compared from this text as SHORT labels (1-3 words):

"{self.concept}"

Respond ONLY with two items separated by |
Example: Client | Server"""

        try:
            response = client.models.generate_content(
                model='gemini-1.5-flash',
                contents=prompt
            )
            result = response.text.strip()
            items = [i.strip() for i in result.split('|') if i.strip()]
            if len(items) >= 2:
                return items[:2]
            else:
                return ["Option A", "Option B"]
                
        except:
            return ["Option A", "Option B"]


# ==========================================
# VIDEO GENERATOR
# ==========================================


class MasterScene(Scene):
    def construct(self):
        self.camera.background_color = "#1a1a1a"
        
        for scene_data in SCENES:
            subscene = AIUniversalScene(scene_data)
            subscene.construct = lambda s=subscene: AIUniversalScene.construct(s)
            subscene.camera = self.camera
            subscene.renderer = self.renderer
            subscene.construct()
