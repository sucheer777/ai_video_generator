from manim import *
import json
import os
import re

config.quality = "low_quality"
config.preview = False

class UniversalGeneratedScene(Scene):
    """Universal scene generator with topic-specific templates"""
    
    def __init__(self, blueprint_data, **kwargs):
        self.blueprint = blueprint_data
        self.topic = blueprint_data.get('topic', 'Unknown Topic')
        super().__init__(**kwargs)
    
    def construct(self):
        self.camera.background_color = "#1a1a1a"
        
        # Detect topic and use appropriate visualization
        topic_lower = self.topic.lower()
        
        if any(word in topic_lower for word in ['cnn', 'convolutional']):
            self.render_cnn_animation()
        elif any(word in topic_lower for word in ['rocket', 'space', 'propulsion']):
            self.render_rocket_animation()
        elif any(word in topic_lower for word in ['http', 'protocol', 'dns', 'tcp']):
            self.render_protocol_animation()
        elif any(word in topic_lower for word in ['neural network', 'deep learning']):
            self.render_neural_network_animation()
        elif any(word in topic_lower for word in ['gear', 'mechanical']):
            self.render_mechanical_animation()
        else:
            self.render_generic_animation()
    
    # ==========================================
    # CNN VISUALIZATION
    # ==========================================
    
    def render_cnn_animation(self):
        """CNN-specific visualization"""
        
        # Title
        title = Text("Convolutional Neural Networks", font_size=32, color=WHITE)
        self.play(Write(title))
        self.wait(1)
        self.play(FadeOut(title))
        
        # Scene 1: Input Image Grid
        grid = VGroup(*[
            Square(side_length=0.3, color=BLUE, fill_opacity=0.5).shift(RIGHT * j * 0.3 + UP * i * 0.3)
            for i in range(5) for j in range(5)
        ]).shift(LEFT * 3)
        
        label1 = Text("Input Image", font_size=20, color=YELLOW).next_to(grid, UP)
        self.play(FadeIn(grid), Write(label1))
        self.wait(2)
        
        # Scene 2: Convolutional Filter
        filter_box = Square(side_length=0.9, color=YELLOW, stroke_width=4)
        filter_box.move_to(grid[0])
        
        filter_label = Text("Filter", font_size=18, color=YELLOW).next_to(filter_box, DOWN)
        self.play(Create(filter_box), Write(filter_label))
        
        # Slide filter
        for _ in range(3):
            self.play(filter_box.animate.shift(RIGHT * 0.3), run_time=0.3)
        
        self.wait(1)
        self.play(FadeOut(filter_box), FadeOut(filter_label))
        
        # Scene 3: Feature Maps
        feature_maps = VGroup(*[
            Rectangle(height=1.2, width=1.2, color=GREEN, fill_opacity=0.4).shift(RIGHT * i * 1.5)
            for i in range(3)
        ]).shift(RIGHT * 1)
        
        label2 = Text("Feature Maps", font_size=20, color=YELLOW).next_to(feature_maps, UP)
        
        self.play(FadeOut(grid), FadeOut(label1))
        self.play(FadeIn(feature_maps), Write(label2))
        self.wait(2)
        self.play(FadeOut(feature_maps), FadeOut(label2))
        
        # Scene 4: Neural Network Layers
        layers = VGroup()
        for i in range(4):
            layer = Rectangle(height=2, width=1, color=BLUE, fill_opacity=0.2 + i*0.15)
            layer.shift(RIGHT * i * 1.5 - LEFT * 2.5)
            layers.add(layer)
        
        label3 = Text("Deep Layers", font_size=20, color=YELLOW).to_edge(UP)
        self.play(FadeIn(layers), Write(label3))
        self.wait(2)
        self.play(FadeOut(layers), FadeOut(label3))
        
        # Summary
        summary = Text("CNNs Extract Visual Features", font_size=24, color=WHITE)
        self.play(Write(summary))
        self.wait(2)
        self.play(FadeOut(summary))
    
    # ==========================================
    # ROCKET VISUALIZATION
    # ==========================================
    
    def render_rocket_animation(self):
        """Rocket-specific visualization"""
        
        # Title
        title = Text("How Rockets Work", font_size=36, color=WHITE)
        self.play(Write(title))
        self.wait(1)
        self.play(FadeOut(title))
        
        # Scene 1: Rocket structure
        body = Rectangle(height=2.5, width=0.6, color=WHITE, fill_opacity=0.9)
        nose = Triangle(color=RED, fill_opacity=0.9).scale(0.4).rotate(PI)
        nose.next_to(body, UP, buff=0)
        
        fin1 = Triangle(color=BLUE, fill_opacity=0.8).scale(0.25).rotate(-PI/2)
        fin1.next_to(body, DOWN + LEFT, buff=0)
        fin2 = fin1.copy().next_to(body, DOWN + RIGHT, buff=0)
        
        rocket = VGroup(body, nose, fin1, fin2).shift(DOWN * 2)
        
        label1 = Text("Rocket Structure", font_size=22, color=YELLOW).to_edge(UP)
        self.play(FadeIn(rocket), Write(label1))
        self.wait(2)
        self.play(FadeOut(label1))
        
        # Scene 2: Fuel combustion
        flame = Triangle(color=ORANGE, fill_opacity=0.8).scale(0.6)
        flame.next_to(body, DOWN, buff=0)
        
        label2 = Text("Fuel Combustion", font_size=22, color=YELLOW).to_edge(UP)
        self.play(FadeIn(flame), Write(label2))
        self.wait(2)
        self.play(FadeOut(label2))
        
        # Scene 3: Launch
        label3 = Text("Thrust & Liftoff", font_size=22, color=YELLOW).to_edge(UP)
        self.play(Write(label3))
        self.play(
            rocket.animate.shift(UP * 5),
            flame.animate.shift(UP * 5),
            run_time=2
        )
        self.wait(1)
        self.play(FadeOut(VGroup(rocket, flame, label3)))
        
        # Summary
        summary = Text("Rockets Use Controlled Explosions", font_size=22, color=WHITE)
        self.play(Write(summary))
        self.wait(2)
        self.play(FadeOut(summary))
    
    # ==========================================
    # PROTOCOL VISUALIZATION
    # ==========================================
    
    def render_protocol_animation(self):
        """HTTP/Protocol visualization"""
        
        # Title
        title = Text(self.topic, font_size=36, color=WHITE)
        self.play(Write(title))
        self.wait(1)
        self.play(FadeOut(title))
        
        # Scene 1: Client and Server
        client = Rectangle(height=1.5, width=2, color=BLUE, fill_opacity=0.4).shift(LEFT * 4)
        client_label = Text("Client", font_size=20).move_to(client)
        
        server = Rectangle(height=1.5, width=2, color=ORANGE, fill_opacity=0.4).shift(RIGHT * 4)
        server_label = Text("Server", font_size=20).move_to(server)
        
        label1 = Text("Client-Server Model", font_size=22, color=YELLOW).to_edge(UP)
        self.play(
            FadeIn(client), Write(client_label),
            FadeIn(server), Write(server_label),
            Write(label1)
        )
        self.wait(2)
        self.play(FadeOut(label1))
        
        # Scene 2: Request
        request = Arrow(client.get_right(), server.get_left(), color=YELLOW, buff=0.1)
        req_label = Text("HTTP Request", font_size=18, color=YELLOW).next_to(request, UP)
        
        label2 = Text("Sending Request", font_size=22, color=YELLOW).to_edge(UP)
        self.play(Create(request), Write(req_label), Write(label2))
        self.wait(2)
        self.play(FadeOut(label2))
        
        # Scene 3: Response
        response = Arrow(server.get_left(), client.get_right(), color=GREEN, buff=0.1)
        res_label = Text("HTTP Response", font_size=18, color=GREEN).next_to(response, DOWN)
        
        label3 = Text("Receiving Response", font_size=22, color=YELLOW).to_edge(UP)
        self.play(Create(response), Write(res_label), Write(label3))
        self.wait(2)
        
        self.play(FadeOut(VGroup(client, client_label, server, server_label, 
                                 request, req_label, response, res_label, label3)))
        
        # Summary
        summary = Text("Request-Response Communication", font_size=24, color=WHITE)
        self.play(Write(summary))
        self.wait(2)
        self.play(FadeOut(summary))
    
    # ==========================================
    # NEURAL NETWORK VISUALIZATION
    # ==========================================
    
    def render_neural_network_animation(self):
        """Neural network visualization"""
        
        # Title
        title = Text("Neural Networks", font_size=36, color=WHITE)
        self.play(Write(title))
        self.wait(1)
        self.play(FadeOut(title))
        
        # Input layer
        input_layer = VGroup(*[
            Circle(radius=0.3, color=BLUE, fill_opacity=0.8).shift(LEFT * 4 + UP * i)
            for i in [-1, 0, 1]
        ])
        
        label1 = Text("Input Layer", font_size=20, color=YELLOW).shift(LEFT * 4 + DOWN * 2)
        self.play(FadeIn(input_layer), Write(label1))
        self.wait(1)
        
        # Hidden layer
        hidden_layer = VGroup(*[
            Circle(radius=0.3, color=ORANGE, fill_opacity=0.8).shift(UP * i * 1.2)
            for i in [-1.5, -0.5, 0.5, 1.5]
        ])
        
        label2 = Text("Hidden Layer", font_size=20, color=YELLOW).shift(DOWN * 2.5)
        self.play(FadeIn(hidden_layer), Write(label2))
        self.wait(1)
        
        # Output layer
        output_layer = VGroup(*[
            Circle(radius=0.3, color=GREEN, fill_opacity=0.8).shift(RIGHT * 4 + UP * i)
            for i in [-0.5, 0.5]
        ])
        
        label3 = Text("Output Layer", font_size=20, color=YELLOW).shift(RIGHT * 4 + DOWN * 2)
        self.play(FadeIn(output_layer), Write(label3))
        self.wait(2)
        
        self.play(FadeOut(VGroup(input_layer, hidden_layer, output_layer, label1, label2, label3)))
        
        # Summary
        summary = Text("Networks Learn from Data", font_size=28, color=WHITE)
        self.play(Write(summary))
        self.wait(2)
        self.play(FadeOut(summary))
    
    # ==========================================
    # MECHANICAL VISUALIZATION
    # ==========================================
    
    def render_mechanical_animation(self):
        """Gears/mechanical visualization"""
        
        # Title
        title = Text(self.topic, font_size=36, color=WHITE)
        self.play(Write(title))
        self.wait(1)
        self.play(FadeOut(title))
        
        # Two gears
        gear1 = self.create_gear(radius=1.2, color=BLUE).shift(LEFT * 2.5)
        gear2 = self.create_gear(radius=1.2, color=ORANGE).shift(RIGHT * 2.5)
        
        label = Text("Mechanical Gears", font_size=24, color=YELLOW).to_edge(UP)
        self.play(FadeIn(gear1), FadeIn(gear2), Write(label))
        self.wait(1)
        
        # Rotate gears
        self.play(
            Rotate(gear1, angle=PI, about_point=gear1.get_center()),
            Rotate(gear2, angle=-PI, about_point=gear2.get_center()),
            run_time=2
        )
        self.wait(1)
        
        self.play(FadeOut(VGroup(gear1, gear2, label)))
        
        # Summary
        summary = Text("Gears Transfer Motion & Force", font_size=26, color=WHITE)
        self.play(Write(summary))
        self.wait(2)
        self.play(FadeOut(summary))
    
    def create_gear(self, radius=1, color=BLUE):
        """Create simple gear"""
        circle = Circle(radius=radius*0.6, color=color, fill_opacity=0.6, stroke_width=2)
        teeth = VGroup(*[
            Rectangle(height=0.3, width=0.2, color=color, fill_opacity=0.9)
            .move_to(circle.get_center() + np.array([radius * np.cos(i * TAU / 8), radius * np.sin(i * TAU / 8), 0]))
            .rotate(i * TAU / 8, about_point=circle.get_center())
            for i in range(8)
        ])
        center = Circle(radius=radius*0.2, color=WHITE, fill_opacity=1).move_to(circle)
        return VGroup(circle, teeth, center)
    
    # ==========================================
    # GENERIC VISUALIZATION
    # ==========================================
    
    def render_generic_animation(self):
        """Generic visualization for unknown topics"""
        
        # Title
        title = Text(self.topic, font_size=32, color=WHITE)
        self.play(Write(title))
        self.wait(1)
        self.play(FadeOut(title))
        
        # Process blueprint scenes
        for i, scene_data in enumerate(self.blueprint.get('storyboard', [])[:6]):
            concept = scene_data.get('concept', f'Concept {i+1}')
            
            # Show concept
            concept_text = Text(concept[:35], font_size=24, color=YELLOW).to_edge(UP)
            
            # Simple visual
            shape = Circle(radius=1.5, color=BLUE, fill_opacity=0.4)
            label = Text(str(i+1), font_size=48, color=WHITE).move_to(shape)
            
            self.play(Write(concept_text), FadeIn(VGroup(shape, label)))
            self.wait(1.5)
            self.play(FadeOut(VGroup(concept_text, shape, label)))
        
        # Summary
        summary = Text("Key Concepts Explained", font_size=28, color=WHITE)
        self.play(Write(summary))
        self.wait(2)
        self.play(FadeOut(summary))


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
        
        # Find video
        video_path = None
        media_videos = os.path.join('media', 'videos', '480p15')
        
        if os.path.exists(media_videos):
            mp4_files = [f for f in os.listdir(media_videos) if f.endswith('.mp4')]
            if mp4_files:
                latest_file = max(mp4_files, key=lambda f: os.path.getmtime(os.path.join(media_videos, f)))
                video_path = os.path.join(media_videos, latest_file)
        
        if video_path and os.path.exists(video_path):
            import shutil
            final_path = f"output/{output_name}_FINAL.mp4"
            shutil.copy(video_path, final_path)
            
            print(f"\n{'='*60}")
            print(f"✅ VIDEO COMPLETE!")
            print(f"📹 Output: {final_path}")
            print(f"💾 Size: {os.path.getsize(final_path) / 1024:.1f} KB")
            print(f"{'='*60}\n")
            
            return final_path
        else:
            print(f"❌ Video not found")
            return None
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return None


if __name__ == "__main__":
    print("\n🎬 Video Generator Test\n")
