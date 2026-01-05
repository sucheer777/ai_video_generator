# from manim import *
# import json
# import os
# import re
# import numpy as np
# import random


# config.quality = "medium_quality"
# config.preview = False


# class UniversalGeneratedScene(Scene):
#     """Enhanced scene generator with advanced design templates"""
    
#     def __init__(self, blueprint_data, **kwargs):
#         self.blueprint = blueprint_data
#         self.topic = blueprint_data.get('topic', 'Unknown Topic')
#         super().__init__(**kwargs)
    
#     def construct(self):
#         # Modern gradient background
#         self.camera.background_color = "#0a0e27"
        
#         # Add subtle background effects
#         self.add_background_effects()
        
#         # Render content
#         self.render_generic_animation()
    
#     # ==========================================
#     # BACKGROUND EFFECTS
#     # ==========================================
    
#     def add_background_effects(self):
#         """Add animated background gradient"""
#         circles = VGroup()
#         for i in range(3):
#             circle = Circle(
#                 radius=2 + i * 1.5,
#                 stroke_width=0,
#                 fill_opacity=0.05,
#                 fill_color=BLUE
#             ).shift(RIGHT * (i - 1) * 2)
#             circles.add(circle)
        
#         self.add(circles)
#         self.play(
#             circles.animate.shift(LEFT * 0.5).set_opacity(0.03),
#             run_time=2,
#             rate_func=there_and_back
#         )
    
#     # ==========================================
#     # ENHANCED TITLE SCREEN
#     # ==========================================
    
#     def create_modern_title(self, text):
#         """Create a modern animated title with effects"""
#         title = Text(text[:50], font_size=36, weight=BOLD, color=WHITE)
        
#         underline = Line(
#             start=title.get_left() + DOWN * 0.5,
#             end=title.get_right() + DOWN * 0.5,
#             color=BLUE,
#             stroke_width=4
#         )
        
#         glow = underline.copy().set_stroke(width=12, opacity=0.3)
        
#         left_bracket = Text("[", font_size=48, color=YELLOW).next_to(title, LEFT, buff=0.3)
#         right_bracket = Text("]", font_size=48, color=YELLOW).next_to(title, RIGHT, buff=0.3)
        
#         title_group = VGroup(glow, underline, title, left_bracket, right_bracket)
        
#         self.play(
#             FadeIn(title, scale=1.2),
#             Create(underline),
#             FadeIn(glow),
#             run_time=0.8
#         )
#         self.play(
#             Write(left_bracket),
#             Write(right_bracket),
#             run_time=0.4
#         )
#         self.wait(1.5)
#         self.play(FadeOut(title_group), run_time=0.5)
    
#     # ==========================================
#     # GENERIC ANIMATION WITH EFFECTS
#     # ==========================================
    
#     def render_generic_animation(self):
#         """Smart visualization with special effects"""
        
#         self.create_modern_title(self.topic)
        
#         for i, scene_data in enumerate(self.blueprint.get('storyboard', [])[:6]):
#             self.current_scene_data = scene_data
            
#             text_content = ""
#             for element in scene_data.get('element_list', []):
#                 if element.get('type') == 'text':
#                     text_content = element.get('content', '')
#                     break
            
#             concept = scene_data.get('concept', text_content if text_content else f"Scene {i+1}")
#             narration = scene_data.get('narration', text_content)
            
#             concept_lower = (concept + ' ' + narration).lower()
            
#             # NEW: Advanced design templates
#             if any(word in concept_lower for word in ['code', 'programming', 'algorithm', 'binary']):
#                 self.render_matrix_code_scene(concept, narration)
            
#             elif any(word in concept_lower for word in ['network', 'connection', 'nodes', 'graph']):
#                 self.render_network_graph_scene(concept, narration)
            
#             elif any(word in concept_lower for word in ['timeline', 'history', 'evolution', 'stages']):
#                 self.render_timeline_scene(concept, narration)
            
#             elif any(word in concept_lower for word in ['transform', 'change', 'convert', 'processing']):
#                 self.render_transformation_scene(concept, narration)
            
#             elif any(word in concept_lower for word in ['analyze', 'breakdown', 'examine', 'inspect']):
#                 self.render_analysis_scene(concept, narration)
            
#             # Data-related scenes
#             elif any(word in concept_lower for word in ['data collection', 'collect data', 'gathering data', 'dataset']):
#                 self.render_data_collection_scene(concept, narration)
            
#             elif any(word in concept_lower for word in ['chart', 'graph', 'visualization', 'statistics', 'metrics']):
#                 self.render_data_visualization_scene(concept, narration)
            
#             elif any(word in concept_lower for word in ['training', 'learning', 'optimize', 'epochs', 'iteration']):
#                 self.render_training_process_scene(concept, narration)
            
#             elif any(word in concept_lower for word in ['prediction', 'classify', 'output', 'result', 'inference']):
#                 self.render_model_prediction_scene(concept, narration)
            
#             # Existing scene types
#             elif any(word in concept_lower for word in ['flow', 'process', 'step', 'handshake', 'connection']):
#                 self.render_enhanced_process(concept, narration)
            
#             elif any(word in concept_lower for word in ['architecture', 'layer', 'component', 'structure']):
#                 self.render_enhanced_architecture(concept, narration)
            
#             elif any(word in concept_lower for word in ['difference', 'vs', 'compare', 'between']):
#                 self.render_enhanced_comparison(concept, narration)
            
#             elif any(word in concept_lower for word in ['how', 'works', 'mechanism', 'internal']):
#                 self.render_enhanced_mechanism(concept, narration)
            
#             elif any(word in concept_lower for word in ['benefit', 'advantage', 'feature', 'why']):
#                 self.render_enhanced_benefits(concept, narration)
            
#             else:
#                 self.render_enhanced_concept(concept, narration)
        
#         self.create_end_card()
    
#     # ==========================================
#     # NEW ADVANCED DESIGN TEMPLATES
#     # ==========================================
    
#     def render_matrix_code_scene(self, concept, narration):
#         """Matrix-style code rain effect"""
        
#         title = Text(concept[:50], font_size=20, color=GREEN, weight=BOLD)
#         title.to_edge(UP, buff=0.3)
#         self.play(Write(title, run_time=0.5))
        
#         # Create falling code streams
#         streams = VGroup()
        
#         for i in range(12):
#             stream = VGroup()
#             x_pos = -6 + i * 1.0
            
#             for j in range(8):
#                 char = Text(
#                     random.choice("01"),
#                     font_size=16,
#                     color=GREEN,
#                     font="Monospace"
#                 ).move_to([x_pos, 3 - j * 0.6, 0])
#                 char.set_opacity(1 - j * 0.1)
#                 stream.add(char)
            
#             streams.add(stream)
        
#         # Animate falling
#         self.add(streams)
#         self.play(
#             streams.animate.shift(DOWN * 6),
#             run_time=2,
#             rate_func=linear
#         )
        
#         # Central message
#         message_box = RoundedRectangle(
#             width=5, height=1.5,
#             corner_radius=0.2,
#             color=GREEN,
#             fill_opacity=0.9,
#             stroke_width=4
#         )
#         message_text = Text("Processing...", font_size=22, color=BLACK, weight=BOLD)
#         message_text.move_to(message_box)
        
#         message = VGroup(message_box, message_text)
        
#         self.play(
#             FadeOut(streams),
#             FadeIn(message, scale=0.5),
#             run_time=0.5
#         )
        
#         self.wait(1)
#         self.play(FadeOut(VGroup(message, title)), run_time=0.5)
    
    
#     def render_network_graph_scene(self, concept, narration):
#         """Animated network graph with nodes and connections"""
        
#         title = Text(concept[:50], font_size=20, color=CYAN, weight=BOLD)
#         title.to_edge(UP, buff=0.3)
#         self.play(Write(title, run_time=0.5))
        
#         # Create network nodes
#         num_nodes = 8
#         nodes = VGroup()
#         node_positions = []
        
#         for i in range(num_nodes):
#             angle = i * TAU / num_nodes
#             radius = 2.5
#             pos = np.array([radius * np.cos(angle), radius * np.sin(angle), 0])
#             node_positions.append(pos)
            
#             node_circle = Circle(radius=0.3, color=BLUE, fill_opacity=0.8, stroke_width=3)
#             node_circle.move_to(pos)
            
#             node_label = Text(str(i+1), font_size=16, color=WHITE, weight=BOLD)
#             node_label.move_to(pos)
            
#             node = VGroup(node_circle, node_label)
#             nodes.add(node)
        
#         # Create connections
#         connections = VGroup()
#         for i in range(num_nodes):
#             for j in range(i+1, num_nodes):
#                 if random.random() > 0.6:  # Random connections
#                     line = Line(
#                         node_positions[i],
#                         node_positions[j],
#                         color=BLUE,
#                         stroke_width=2,
#                         stroke_opacity=0.4
#                     )
#                     connections.add(line)
        
#         # Animate
#         self.play(
#             LaggedStart(*[Create(conn) for conn in connections], lag_ratio=0.1),
#             run_time=1.5
#         )
        
#         self.play(
#             LaggedStart(*[FadeIn(node, scale=0.5) for node in nodes], lag_ratio=0.1),
#             run_time=1
#         )
        
#         # Pulse animation
#         self.play(
#             *[node[0].animate.set_color(random.choice([BLUE, GREEN, YELLOW, RED])) for node in nodes],
#             run_time=0.5
#         )
        
#         self.wait(1.5)
#         self.play(
#             FadeOut(VGroup(nodes, connections, title)),
#             run_time=0.5
#         )
    
    
#     def render_timeline_scene(self, concept, narration):
#         """Animated timeline with events"""
        
#         title = Text(concept[:50], font_size=20, color=ORANGE, weight=BOLD)
#         title.to_edge(UP, buff=0.3)
#         self.play(Write(title, run_time=0.5))
        
#         # Timeline base
#         timeline = Line(LEFT * 5, RIGHT * 5, color=WHITE, stroke_width=3)
#         timeline.shift(DOWN * 0.5)
        
#         self.play(Create(timeline), run_time=0.8)
        
#         # Timeline events
#         events = [
#             ("Start", -4),
#             ("Step 1", -2),
#             ("Step 2", 0),
#             ("Step 3", 2),
#             ("End", 4)
#         ]
        
#         event_groups = VGroup()
        
#         for label_text, x_pos in events:
#             # Event marker
#             marker = Circle(radius=0.15, color=YELLOW, fill_opacity=1, stroke_width=2)
#             marker.move_to([x_pos, -0.5, 0])
            
#             # Event label
#             label = Text(label_text, font_size=14, color=WHITE)
#             label.next_to(marker, UP, buff=0.3)
            
#             # Connector line
#             connector = Line(marker.get_center(), label.get_bottom(), color=YELLOW, stroke_width=2)
            
#             event_group = VGroup(marker, connector, label)
#             event_groups.add(event_group)
        
#         # Animate events appearing
#         for event in event_groups:
#             self.play(
#                 FadeIn(event[0], scale=0.5),
#                 Create(event[1]),
#                 Write(event[2]),
#                 run_time=0.4
#             )
        
#         # Progress wave
#         progress_dot = Dot(color=GREEN, radius=0.2).move_to(timeline.get_start())
        
#         self.play(
#             MoveAlongPath(progress_dot, timeline),
#             run_time=2,
#             rate_func=smooth
#         )
        
#         self.play(FadeOut(progress_dot))
        
#         self.wait(1)
#         self.play(
#             FadeOut(VGroup(timeline, event_groups, title)),
#             run_time=0.5
#         )
    
    
#     def render_transformation_scene(self, concept, narration):
#         """Show transformation/conversion process"""
        
#         title = Text(concept[:50], font_size=20, color=PURPLE, weight=BOLD)
#         title.to_edge(UP, buff=0.3)
#         self.play(Write(title, run_time=0.5))
        
#         # Input shape
#         input_shape = Square(side_length=2, color=BLUE, fill_opacity=0.3, stroke_width=3)
#         input_shape.shift(LEFT * 4)
#         input_label = Text("Input", font_size=16, color=WHITE).next_to(input_shape, DOWN, buff=0.3)
        
#         # Output shape
#         output_shape = Star(n=5, outer_radius=1.2, color=YELLOW, fill_opacity=0.3, stroke_width=3)
#         output_shape.shift(RIGHT * 4)
#         output_label = Text("Output", font_size=16, color=WHITE).next_to(output_shape, DOWN, buff=0.3)
        
#         # Transformation symbol
#         transform_text = Text("⚡", font_size=60, color=ORANGE)
        
#         # Show input
#         self.play(
#             FadeIn(input_shape, scale=0.5),
#             Write(input_label),
#             run_time=0.5
#         )
        
#         # Transformation effect
#         self.play(
#             Write(transform_text),
#             Flash(transform_text, color=ORANGE),
#             run_time=0.6
#         )
        
#         # Morph animation
#         temp_shape = input_shape.copy()
        
#         self.play(
#             Transform(temp_shape, output_shape),
#             FadeOut(transform_text),
#             run_time=1.2
#         )
        
#         self.play(
#             Write(output_label),
#             run_time=0.4
#         )
        
#         self.wait(1.5)
#         self.play(
#             FadeOut(VGroup(input_shape, input_label, temp_shape, output_label, title)),
#             run_time=0.5
#         )
    
    
#     def render_analysis_scene(self, concept, narration):
#         """Show analysis/breakdown with magnifying glass effect"""
        
#         title = Text(concept[:50], font_size=20, color=RED, weight=BOLD)
#         title.to_edge(UP, buff=0.3)
#         self.play(Write(title, run_time=0.5))
        
#         # Main object to analyze
#         main_box = RoundedRectangle(
#             width=3, height=2.5,
#             corner_radius=0.2,
#             color=BLUE,
#             fill_opacity=0.3,
#             stroke_width=3
#         ).shift(LEFT * 2.5)
        
#         main_label = Text("Data", font_size=18, color=WHITE, weight=BOLD)
#         main_label.move_to(main_box)
        
#         self.play(
#             FadeIn(main_box, scale=0.8),
#             Write(main_label),
#             run_time=0.5
#         )
        
#         # Magnifying glass
#         magnifier_circle = Circle(radius=1, color=YELLOW, stroke_width=4)
#         magnifier_handle = Line(
#             magnifier_circle.get_corner(DR),
#             magnifier_circle.get_corner(DR) + DOWN*0.8 + RIGHT*0.8,
#             color=YELLOW,
#             stroke_width=6
#         )
#         magnifier = VGroup(magnifier_circle, magnifier_handle)
#         magnifier.shift(RIGHT * 2.5 + UP * 0.5)
        
#         self.play(
#             FadeIn(magnifier, shift=LEFT*0.5),
#             run_time=0.5
#         )
        
#         # Analysis results - breakdown into parts
#         results = VGroup()
#         result_items = ["Feature 1", "Feature 2", "Feature 3"]
#         colors = [GREEN, ORANGE, RED]
        
#         for i, (item, color) in enumerate(zip(result_items, colors)):
#             result_box = RoundedRectangle(
#                 width=2, height=0.5,
#                 corner_radius=0.1,
#                 color=color,
#                 fill_opacity=0.6,
#                 stroke_width=2
#             )
#             result_box.shift(RIGHT * 3 + UP * (1 - i * 0.7))
            
#             result_text = Text(item, font_size=12, color=WHITE)
#             result_text.move_to(result_box)
            
#             result = VGroup(result_box, result_text)
#             results.add(result)
        
#         # Show results appearing
#         for result in results:
#             self.play(
#                 FadeIn(result, shift=LEFT*0.3),
#                 run_time=0.3
#             )
        
#         # Pulse magnifier
#         self.play(
#             magnifier_circle.animate.scale(1.2),
#             rate_func=there_and_back,
#             run_time=0.5
#         )
        
#         self.wait(1.5)
#         self.play(
#             FadeOut(VGroup(main_box, main_label, magnifier, results, title)),
#             run_time=0.5
#         )
    
    
#     # ==========================================
#     # DATA VISUALIZATION SCENES
#     # ==========================================
    
#     def render_data_collection_scene(self, concept, narration):
#         """Animated data collection with flowing data points"""
        
#         title = Text("Data Collection", font_size=20, color=CYAN, weight=BOLD)
#         title.to_edge(UP, buff=0.3)
#         self.play(Write(title, run_time=0.5))
        
#         # Data sources
#         sources = VGroup()
#         source_positions = [
#             UP*2 + LEFT*4,
#             UP*2 + RIGHT*4,
#             DOWN*2 + LEFT*4,
#             DOWN*2 + RIGHT*4
#         ]
#         source_icons = ["📱", "💻", "🌐", "📊"]
        
#         for pos, icon in zip(source_positions, source_icons):
#             source_circle = Circle(radius=0.5, color=BLUE, fill_opacity=0.2, stroke_width=3)
#             source_circle.move_to(pos)
#             source_icon = Text(icon, font_size=30).move_to(pos)
#             source_glow = source_circle.copy().set_stroke(width=10, opacity=0.3)
            
#             source = VGroup(source_glow, source_circle, source_icon)
#             sources.add(source)
        
#         # Central database
#         db_rect = RoundedRectangle(
#             width=2.5, height=1.8, corner_radius=0.2,
#             color=GREEN, fill_opacity=0.3, stroke_width=4
#         )
#         db_icon = Text("🗄️", font_size=40).move_to(db_rect)
#         db_label = Text("Database", font_size=14, color=WHITE).next_to(db_rect, DOWN, buff=0.2)
#         db_glow = db_rect.copy().set_stroke(width=12, opacity=0.3)
        
#         database = VGroup(db_glow, db_rect, db_icon, db_label)
        
#         self.play(
#             LaggedStart(*[FadeIn(source, scale=0.5) for source in sources], lag_ratio=0.2),
#             run_time=1
#         )
        
#         self.play(FadeIn(database, scale=0.8), run_time=0.5)
        
#         # Data flowing
#         for source in sources:
#             particles = VGroup()
#             for j in range(3):
#                 particle = Dot(
#                     color=random.choice([BLUE, GREEN, YELLOW, RED]),
#                     radius=0.08
#                 ).move_to(source.get_center())
#                 particles.add(particle)
            
#             self.play(
#                 *[particle.animate.move_to(database.get_center()) for particle in particles],
#                 run_time=0.8,
#                 rate_func=rush_into
#             )
            
#             self.play(
#                 db_glow.animate.set_stroke(opacity=0.6),
#                 rate_func=there_and_back,
#                 run_time=0.3
#             )
            
#             self.remove(particles)
        
#         self.wait(1.5)
#         self.play(
#             FadeOut(VGroup(sources, database, title)),
#             run_time=0.5
#         )
    
#     def render_data_visualization_scene(self, concept, narration):
#         """Show animated charts and graphs"""
        
#         title = Text(concept[:50], font_size=18, color=YELLOW, weight=BOLD)
#         title.to_edge(UP, buff=0.3)
#         self.play(Write(title, run_time=0.5))
        
#         # Animated bar chart
#         axes = Axes(
#             x_range=[0, 5, 1],
#             y_range=[0, 100, 25],
#             x_length=6,
#             y_length=3,
#             axis_config={"color": BLUE, "stroke_width": 2},
#             tips=False
#         ).shift(DOWN*0.5)
        
#         x_label = Text("Features", font_size=14, color=WHITE).next_to(axes, DOWN, buff=0.3)
#         y_label = Text("Values", font_size=14, color=WHITE).next_to(axes, LEFT, buff=0.3).rotate(PI/2)
        
#         self.play(
#             Create(axes),
#             Write(x_label),
#             Write(y_label),
#             run_time=0.6
#         )
        
#         # Create bars
#         bar_heights = [60, 45, 80, 70, 55]
#         colors = [BLUE, GREEN, ORANGE, PURPLE, RED]
#         bars = VGroup()
        
#         for i, (height, color) in enumerate(zip(bar_heights, colors)):
#             bar = Rectangle(
#                 width=0.6,
#                 height=height/100 * 3,
#                 color=color,
#                 fill_opacity=0.7,
#                 stroke_width=2
#             )
#             bar.move_to(axes.c2p(i+0.5, height/2))
            
#             value_label = Text(f"{height}%", font_size=12, color=WHITE)
#             value_label.next_to(bar, UP, buff=0.1)
            
#             bars.add(VGroup(bar, value_label))
        
#         # Animate bars
#         for bar_group in bars:
#             bar = bar_group[0]
#             label = bar_group[1]
            
#             bar.save_state()
#             bar.stretch(0.01, 1, about_edge=DOWN)
            
#             self.play(
#                 Restore(bar),
#                 FadeIn(label, shift=DOWN*0.2),
#                 run_time=0.4
#             )
        
#         # Highlight highest
#         highest_bar = bars[2][0]
#         self.play(
#             highest_bar.animate.set_fill(opacity=1).scale(1.1),
#             Flash(highest_bar, color=YELLOW, flash_radius=0.5),
#             run_time=0.5
#         )
#         self.play(highest_bar.animate.scale(1/1.1), run_time=0.3)
        
#         self.wait(1.5)
#         self.play(
#             FadeOut(VGroup(axes, x_label, y_label, bars, title)),
#             run_time=0.5
#         )
    
#     def render_training_process_scene(self, concept, narration):
#         """Show ML training as animated process"""
        
#         title = Text("Training Process", font_size=20, color=GREEN, weight=BOLD)
#         title.to_edge(UP, buff=0.3)
#         self.play(Write(title, run_time=0.5))
        
#         # Brain icon
#         brain_circle = Circle(radius=1.2, color=PURPLE, fill_opacity=0.2, stroke_width=3)
#         brain_icon = Text("🧠", font_size=60).move_to(brain_circle)
#         brain_glow = brain_circle.copy().set_stroke(width=15, opacity=0.2)
#         brain = VGroup(brain_glow, brain_circle, brain_icon)
        
#         # Progress bar
#         progress_bar_bg = Rectangle(
#             width=5, height=0.4,
#             color=GRAY, fill_opacity=0.3, stroke_width=2
#         ).shift(DOWN*2)
        
#         progress_bar_fill = Rectangle(
#             width=0, height=0.4,
#             color=GREEN, fill_opacity=0.8, stroke_width=0
#         ).align_to(progress_bar_bg, LEFT)
        
#         progress_text = Text("Training: 0%", font_size=14, color=WHITE)
#         progress_text.next_to(progress_bar_bg, DOWN, buff=0.2)
        
#         self.play(FadeIn(brain, scale=0.7), run_time=0.5)
#         self.play(
#             Create(progress_bar_bg),
#             Write(progress_text),
#             run_time=0.4
#         )
        
#         # Training iterations
#         for iteration in range(1, 6):
#             # Data batch
#             data_batch = VGroup(*[
#                 Dot(color=random.choice([BLUE, RED, YELLOW]), radius=0.08)
#                 .shift(LEFT*4 + UP*random.uniform(-1, 1))
#                 for _ in range(5)
#             ])
            
#             self.play(
#                 *[dot.animate.move_to(brain_circle.get_center()) for dot in data_batch],
#                 run_time=0.6
#             )
#             self.remove(data_batch)
            
#             # Brain pulse
#             self.play(
#                 brain_glow.animate.set_stroke(opacity=0.6, color=GREEN),
#                 brain_circle.animate.scale(1.1),
#                 rate_func=there_and_back,
#                 run_time=0.4
#             )
            
#             # Update progress
#             target_width = iteration * 1.0
#             new_progress = progress_bar_fill.copy()
#             new_progress.stretch_to_fit_width(target_width, about_edge=LEFT)
            
#             self.play(
#                 Transform(progress_bar_fill, new_progress),
#                 progress_text.animate.become(
#                     Text(f"Training: {iteration*20}%", font_size=14, color=WHITE)
#                     .next_to(progress_bar_bg, DOWN, buff=0.2)
#                 ),
#                 run_time=0.4
#             )
        
#         # Complete
#         checkmark = Text("✓", font_size=40, color=GREEN, weight=BOLD)
#         checkmark.next_to(brain_circle, RIGHT, buff=0.5)
        
#         self.play(
#             Write(checkmark),
#             brain_circle.animate.set_color(GREEN),
#             Flash(brain_circle, color=GREEN),
#             run_time=0.5
#         )
        
#         self.wait(1.5)
#         self.play(
#             FadeOut(VGroup(brain, progress_bar_bg, progress_bar_fill, progress_text, checkmark, title)),
#             run_time=0.5
#         )
    
#     def render_model_prediction_scene(self, concept, narration):
#         """Show model making predictions"""
        
#         title = Text("Model Prediction", font_size=20, color=BLUE, weight=BOLD)
#         title.to_edge(UP, buff=0.3)
#         self.play(Write(title, run_time=0.5))
        
#         # Input
#         input_label = Text("Input", font_size=16, color=CYAN).shift(LEFT*5 + UP*2)
#         input_box = RoundedRectangle(
#             width=2, height=1.5, corner_radius=0.2,
#             color=CYAN, fill_opacity=0.2, stroke_width=3
#         ).shift(LEFT*4.5)
#         input_icon = Text("📷", font_size=40).move_to(input_box)
        
#         # Model
#         model_rect = RoundedRectangle(
#             width=2.5, height=2, corner_radius=0.3,
#             color=PURPLE, fill_opacity=0.3, stroke_width=4
#         )
#         model_icon = Text("🤖", font_size=50).move_to(model_rect)
#         model_label = Text("ML Model", font_size=14, color=WHITE).next_to(model_rect, DOWN, buff=0.2)
#         model = VGroup(model_rect, model_icon, model_label)
        
#         # Output
#         output_label = Text("Output", font_size=16, color=GREEN).shift(RIGHT*5 + UP*2)
#         output_box = RoundedRectangle(
#             width=2, height=1.5, corner_radius=0.2,
#             color=GREEN, fill_opacity=0.2, stroke_width=3
#         ).shift(RIGHT*4.5)
#         output_icon = Text("✓", font_size=40, color=GREEN, weight=BOLD).move_to(output_box)
#         output_text = Text("Result", font_size=18, color=WHITE).next_to(output_box, DOWN, buff=0.2)
        
#         self.play(
#             FadeIn(VGroup(input_label, input_box, input_icon), shift=RIGHT*0.5),
#             run_time=0.4
#         )
#         self.play(FadeIn(model, scale=0.8), run_time=0.4)
        
#         arrow1 = Arrow(input_box.get_right(), model_rect.get_left(), 
#                        color=CYAN, stroke_width=5, buff=0.1)
#         self.play(Create(arrow1), run_time=0.3)
        
#         # Processing
#         for _ in range(3):
#             self.play(
#                 Rotate(model_icon, angle=PI/4),
#                 model_rect.animate.set_color(random.choice([PURPLE, BLUE, GREEN])),
#                 run_time=0.3
#             )
        
#         arrow2 = Arrow(model_rect.get_right(), output_box.get_left(),
#                        color=GREEN, stroke_width=5, buff=0.1)
        
#         self.play(Create(arrow2), run_time=0.3)
#         self.play(
#             FadeIn(VGroup(output_label, output_box), shift=LEFT*0.5),
#             run_time=0.4
#         )
#         self.play(
#             Write(output_icon),
#             Write(output_text),
#             Flash(output_box, color=GREEN),
#             run_time=0.5
#         )
        
#         self.wait(1.5)
#         self.play(
#             FadeOut(VGroup(
#                 input_label, input_box, input_icon,
#                 model, arrow1, arrow2,
#                 output_label, output_box, output_icon, output_text, title
#             )),
#             run_time=0.5
#         )
    
#     # ==========================================
#     # ENHANCED SCENE RENDERERS (EXISTING)
#     # ==========================================
    
#     def render_enhanced_process(self, concept, narration):
#         """Flowchart with glow effects"""
#         scene_data = self.current_scene_data
        
#         labels = []
#         for element in scene_data.get('element_list', []):
#             label = element.get('label', '')
#             if label and len(label) > 1:
#                 labels.append(label)
        
#         if not labels or len(labels) < 2:
#             labels = ["Start", "Process", "Result"]
        
#         text_content = ""
#         for element in scene_data.get('element_list', []):
#             if element.get('type') == 'text':
#                 text_content = element.get('content', '')
#                 break
        
#         title = Text(text_content[:60] if text_content else concept[:45], 
#                     font_size=18, color=YELLOW, weight=BOLD)
#         title.to_edge(UP, buff=0.3)
        
#         title_glow = title.copy().set_stroke(width=8, opacity=0.4, color=YELLOW)
        
#         self.play(
#             FadeIn(title_glow),
#             Write(title),
#             run_time=0.5
#         )
        
#         boxes = []
#         arrows = []
#         glows = []
#         num = min(len(labels), 4)
        
#         colors = [BLUE, GREEN, ORANGE, PURPLE]
        
#         spacing = 2.5
#         start_x = -(num - 1) * spacing / 2
        
#         for i, (label, color) in enumerate(zip(labels[:num], colors)):
#             box = RoundedRectangle(
#                 corner_radius=0.2,
#                 width=2.2,
#                 height=1.3,
#                 color=color,
#                 fill_opacity=0.2,
#                 stroke_width=3
#             )
#             box.shift(RIGHT * (start_x + i * spacing))
            
#             glow = box.copy().set_stroke(width=8, opacity=0.3)
#             glows.append(glow)
            
#             text = Text(label[:18], font_size=14, color=WHITE, weight=BOLD)
#             text.move_to(box)
            
#             badge = Circle(radius=0.2, color=color, fill_opacity=0.8)
#             badge_text = Text(str(i+1), font_size=12, color=BLACK, weight=BOLD)
#             badge_text.move_to(badge)
#             badge_group = VGroup(badge, badge_text)
#             badge_group.next_to(box, UP, buff=0.1)
            
#             boxes.append(VGroup(glow, box, text, badge_group))
            
#             if i < num - 1:
#                 arrow = Arrow(
#                     box.get_right(),
#                     box.get_right() + RIGHT * 0.5,
#                     color=YELLOW,
#                     stroke_width=6,
#                     buff=0.1,
#                     max_tip_length_to_length_ratio=0.3
#                 )
#                 arrow_glow = arrow.copy().set_stroke(width=12, opacity=0.3)
#                 arrows.append(VGroup(arrow_glow, arrow))
        
#         for i, box_group in enumerate(boxes):
#             self.play(
#                 FadeIn(box_group, scale=0.8, shift=DOWN*0.3),
#                 run_time=0.4
#             )
#             self.play(
#                 box_group[1].animate.set_stroke(width=5),
#                 run_time=0.2
#             )
            
#             if i < len(arrows):
#                 self.play(
#                     Create(arrows[i][1]),
#                     FadeIn(arrows[i][0]),
#                     run_time=0.3
#                 )
        
#         self.wait(2)
        
#         all_objects = [*boxes, *arrows, title, title_glow]
#         self.play(
#             *[FadeOut(obj, shift=UP*0.5) for obj in all_objects],
#             run_time=0.5
#         )
    
#     def render_enhanced_architecture(self, concept, narration):
#         """Layered architecture with 3D effect"""
#         scene_data = self.current_scene_data
        
#         labels = []
#         for element in scene_data.get('element_list', []):
#             label = element.get('label', '')
#             if label:
#                 labels.append(label)
        
#         if len(labels) < 3:
#             labels = ["Presentation Layer", "Business Logic", "Data Layer"]
        
#         text_content = ""
#         for element in scene_data.get('element_list', []):
#             if element.get('type') == 'text':
#                 text_content = element.get('content', '')
#                 break
        
#         title = Text(text_content[:60] if text_content else concept[:45], 
#                     font_size=18, color=CYAN, weight=BOLD)
#         title.to_edge(UP, buff=0.3)
        
#         self.play(Write(title, run_time=0.5))
        
#         blocks = []
#         colors = [BLUE, GREEN, ORANGE]
        
#         for i, (comp, color) in enumerate(zip(labels[:3], colors)):
#             block = RoundedRectangle(
#                 corner_radius=0.15,
#                 width=6,
#                 height=1.1,
#                 color=color,
#                 fill_opacity=0.25,
#                 stroke_width=4
#             )
#             block.shift(UP * (1.5 - i * 1.3))
            
#             shadow = block.copy().set_fill(BLACK, opacity=0.2).set_stroke(width=0)
#             shadow.shift(DOWN * 0.05 + RIGHT * 0.05)
            
#             label = Text(comp[:30], font_size=16, color=WHITE, weight=BOLD)
#             label.move_to(block)
            
#             glow = block.copy().set_stroke(width=10, opacity=0)
            
#             blocks.append(VGroup(shadow, block, label, glow))
        
#         for i, block_group in enumerate(blocks):
#             self.play(
#                 FadeIn(block_group, shift=RIGHT*0.5 + DOWN*0.2),
#                 run_time=0.5
#             )
#             self.play(
#                 block_group[3].animate.set_stroke(opacity=0.5),
#                 rate_func=there_and_back,
#                 run_time=0.4
#             )
        
#         self.wait(2)
#         self.play(*[FadeOut(b) for b in blocks], FadeOut(title), run_time=0.5)
    
#     def render_enhanced_comparison(self, concept, narration):
#         """Side-by-side comparison"""
#         scene_data = self.current_scene_data
        
#         labels = []
#         for element in scene_data.get('element_list', []):
#             label = element.get('label', '')
#             if label:
#                 labels.append(label)
        
#         left_text = labels[0] if len(labels) > 0 else "Option A"
#         right_text = labels[1] if len(labels) > 1 else "Option B"
        
#         text_content = ""
#         for element in scene_data.get('element_list', []):
#             if element.get('type') == 'text':
#                 text_content = element.get('content', '')
#                 break
        
#         title = Text(text_content[:60] if text_content else concept[:45], 
#                     font_size=18, color=YELLOW, weight=BOLD)
#         title.to_edge(UP, buff=0.3)
        
#         self.play(Write(title, run_time=0.5))
        
#         left = RoundedRectangle(
#             corner_radius=0.2, width=2.8, height=2.5,
#             color=BLUE, fill_opacity=0.2, stroke_width=4
#         ).shift(LEFT * 3.3)
#         left_glow = left.copy().set_stroke(width=12, opacity=0.3)
#         left_label = Text(left_text[:20], font_size=18, color=WHITE, weight=BOLD).move_to(left)
#         left_icon = Text("◆", font_size=40, color=BLUE).next_to(left, UP, buff=0.2)
        
#         right = RoundedRectangle(
#             corner_radius=0.2, width=2.8, height=2.5,
#             color=RED, fill_opacity=0.2, stroke_width=4
#         ).shift(RIGHT * 3.3)
#         right_glow = right.copy().set_stroke(width=12, opacity=0.3)
#         right_label = Text(right_text[:20], font_size=18, color=WHITE, weight=BOLD).move_to(right)
#         right_icon = Text("◆", font_size=40, color=RED).next_to(right, UP, buff=0.2)
        
#         vs = Text("VS", font_size=32, color=YELLOW, weight=BOLD)
#         vs_circle = Circle(radius=0.8, color=YELLOW, stroke_width=3)
#         vs_group = VGroup(vs_circle, vs)
        
#         self.play(
#             FadeIn(left_glow),
#             FadeIn(VGroup(left, left_label), shift=RIGHT*0.5),
#             FadeIn(left_icon, scale=0.5),
#             run_time=0.4
#         )
#         self.play(
#             Create(vs_circle),
#             Write(vs),
#             run_time=0.3
#         )
#         self.play(
#             FadeIn(right_glow),
#             FadeIn(VGroup(right, right_label), shift=LEFT*0.5),
#             FadeIn(right_icon, scale=0.5),
#             run_time=0.4
#         )
        
#         self.play(
#             vs_circle.animate.scale(1.2),
#             rate_func=there_and_back,
#             run_time=0.5
#         )
        
#         self.wait(2)
#         self.play(
#             FadeOut(VGroup(left, left_label, left_glow, left_icon,
#                           right, right_label, right_glow, right_icon,
#                           vs_group, title)),
#             run_time=0.5
#         )
    
#     def render_enhanced_mechanism(self, concept, narration):
#         """How it works with flow"""
#         scene_data = self.current_scene_data
        
#         labels = []
#         for element in scene_data.get('element_list', []):
#             label = element.get('label', '')
#             if label:
#                 labels.append(label)
        
#         center_text = labels[0][:20] if labels else "Core System"
        
#         text_content = ""
#         for element in scene_data.get('element_list', []):
#             if element.get('type') == 'text':
#                 text_content = element.get('content', '')
#                 break
        
#         title = Text(text_content[:60] if text_content else concept[:45], 
#                     font_size=18, color=GREEN, weight=BOLD)
#         title.to_edge(UP, buff=0.3)
        
#         self.play(Write(title, run_time=0.5))
        
#         center = RoundedRectangle(
#             corner_radius=0.3, width=3.5, height=2.5,
#             color=BLUE, fill_opacity=0.3, stroke_width=4
#         )
#         center_glow = center.copy().set_stroke(width=15, opacity=0.2, color=BLUE)
#         label = Text(center_text, font_size=18, color=WHITE, weight=BOLD).move_to(center)
        
#         self.play(
#             FadeIn(center_glow),
#             FadeIn(center, scale=0.7),
#             Write(label),
#             run_time=0.6
#         )
        
#         input_arrow = Arrow(LEFT * 6, center.get_left(), color=GREEN, stroke_width=6, buff=0.1)
#         input_label = Text("Input", font_size=15, color=GREEN).next_to(input_arrow, UP, buff=0.1)
#         input_glow = input_arrow.copy().set_stroke(width=12, opacity=0.3)
        
#         output_arrow = Arrow(center.get_right(), RIGHT * 6, color=YELLOW, stroke_width=6, buff=0.1)
#         output_label = Text("Output", font_size=15, color=YELLOW).next_to(output_arrow, UP, buff=0.1)
#         output_glow = output_arrow.copy().set_stroke(width=12, opacity=0.3)
        
#         dot = Dot(color=GREEN, radius=0.15).move_to(input_arrow.get_start())
        
#         self.play(
#             FadeIn(input_glow),
#             Create(input_arrow),
#             Write(input_label),
#             run_time=0.4
#         )
#         self.play(
#             MoveAlongPath(dot, input_arrow),
#             run_time=0.6
#         )
#         self.play(FadeOut(dot))
        
#         self.play(
#             center_glow.animate.set_stroke(opacity=0.6),
#             rate_func=there_and_back,
#             run_time=0.5
#         )
        
#         dot2 = Dot(color=YELLOW, radius=0.15).move_to(center.get_right())
        
#         self.play(
#             FadeIn(output_glow),
#             Create(output_arrow),
#             Write(output_label),
#             run_time=0.4
#         )
#         self.play(
#             MoveAlongPath(dot2, output_arrow),
#             run_time=0.6
#         )
#         self.play(FadeOut(dot2))
        
#         self.wait(1.5)
#         self.play(
#             FadeOut(VGroup(center, center_glow, label, 
#                           input_arrow, input_label, input_glow,
#                           output_arrow, output_label, output_glow, title)),
#             run_time=0.5
#         )
    
#     def render_enhanced_benefits(self, concept, narration):
#         """Benefits with checkmarks"""
#         scene_data = self.current_scene_data
        
#         labels = []
#         for element in scene_data.get('element_list', []):
#             label = element.get('label', '')
#             if label:
#                 labels.append(label)
        
#         if not labels:
#             sentences = narration.split('.')[:3]
#             labels = [s.strip()[:40] for s in sentences if s.strip()]
        
#         if not labels:
#             labels = ["Fast Performance", "Easy to Use", "Highly Scalable"]
        
#         text_content = ""
#         for element in scene_data.get('element_list', []):
#             if element.get('type') == 'text':
#                 text_content = element.get('content', '')
#                 break
        
#         title = Text(text_content[:60] if text_content else concept[:45], 
#                     font_size=18, color=GREEN, weight=BOLD)
#         title.to_edge(UP, buff=0.3)
        
#         self.play(Write(title, run_time=0.5))
        
#         bullets = VGroup()
#         for i, point in enumerate(labels[:4]):
#             check = Text("✓", font_size=24, color=GREEN, weight=BOLD)
            
#             bullet_text = Text(point[:40], font_size=16, color=WHITE)
#             bullet_text.next_to(check, RIGHT, buff=0.3)
            
#             bg = RoundedRectangle(
#                 width=bullet_text.width + 1.5,
#                 height=0.6,
#                 corner_radius=0.1,
#                 color=GREEN,
#                 fill_opacity=0.1,
#                 stroke_width=2
#             )
#             bg.move_to(bullet_text)
            
#             group = VGroup(bg, check, bullet_text)
#             group.shift(UP * (1 - i * 0.9))
            
#             bullets.add(group)
        
#         for bullet in bullets:
#             self.play(
#                 FadeIn(bullet[0], shift=RIGHT*0.3),
#                 Write(bullet[1]),
#                 Write(bullet[2]),
#                 run_time=0.5
#             )
#             self.play(
#                 bullet[0].animate.set_fill(opacity=0.3),
#                 rate_func=there_and_back,
#                 run_time=0.3
#             )
        
#         self.wait(2)
#         self.play(FadeOut(bullets), FadeOut(title), run_time=0.5)
    
#     def render_enhanced_concept(self, concept, narration):
#         """Enhanced concept card"""
#         scene_data = self.current_scene_data
        
#         text_content = ""
#         for element in scene_data.get('element_list', []):
#             if element.get('type') == 'text':
#                 text_content = element.get('content', '')
#                 break
        
#         display_text = text_content if text_content else narration
        
#         title = Text(concept[:50], font_size=20, color=YELLOW, weight=BOLD)
#         title.to_edge(UP, buff=0.3)
        
#         box = RoundedRectangle(
#             corner_radius=0.3, width=7.5, height=3,
#             color=BLUE, fill_opacity=0.2, stroke_width=4
#         )
        
#         glow1 = box.copy().set_stroke(width=10, opacity=0.2)
#         glow2 = box.copy().set_stroke(width=20, opacity=0.1)
        
#         desc = Text(display_text[:120], font_size=15, color=WHITE, line_spacing=1.2)
#         desc.move_to(box)
#         desc.set_width(min(desc.width, 6.5))
        
#         tl = Text("╔", font_size=30, color=BLUE).move_to(box.get_corner(UL) + DOWN*0.2 + RIGHT*0.2)
#         tr = Text("╗", font_size=30, color=BLUE).move_to(box.get_corner(UR) + DOWN*0.2 + LEFT*0.2)
#         bl = Text("╚", font_size=30, color=BLUE).move_to(box.get_corner(DL) + UP*0.2 + RIGHT*0.2)
#         br = Text("╝", font_size=30, color=BLUE).move_to(box.get_corner(DR) + UP*0.2 + LEFT*0.2)
        
#         self.play(Write(title, run_time=0.5))
#         self.play(
#             FadeIn(glow2),
#             FadeIn(glow1),
#             FadeIn(box, scale=0.9),
#             run_time=0.5
#         )
#         self.play(
#             Write(desc),
#             FadeIn(VGroup(tl, tr, bl, br)),
#             run_time=0.7
#         )
        
#         self.play(
#             glow1.animate.set_stroke(opacity=0.4),
#             rate_func=there_and_back,
#             run_time=0.6
#         )
        
#         self.wait(1.5)
#         self.play(
#             FadeOut(VGroup(title, box, glow1, glow2, desc, tl, tr, bl, br)),
#             run_time=0.5
#         )
    
#     # ==========================================
#     # END CARD
#     # ==========================================
    
#     def create_end_card(self):
#         """Professional end card"""
#         thanks = Text("Thanks for Watching!", font_size=32, color=YELLOW, weight=BOLD)
        
#         circle = Circle(radius=2, color=BLUE, stroke_width=4)
#         circle_glow = circle.copy().set_stroke(width=12, opacity=0.3)
        
#         like = Text("👍", font_size=40).shift(LEFT * 1.5 + DOWN * 0.3)
#         subscribe = Text("🔔", font_size=40).shift(RIGHT * 1.5 + DOWN * 0.3)
        
#         self.play(
#             FadeIn(circle_glow),
#             Create(circle),
#             Write(thanks),
#             run_time=0.8
#         )
#         self.play(
#             FadeIn(like, scale=0.5),
#             FadeIn(subscribe, scale=0.5),
#             run_time=0.5
#         )
        
#         self.play(
#             circle.animate.scale(1.1),
#             circle_glow.animate.set_stroke(opacity=0.6),
#             rate_func=there_and_back,
#             run_time=1
#         )
        
#         self.wait(1.5)
#         self.play(
#             FadeOut(VGroup(thanks, circle, circle_glow, like, subscribe)),
#             run_time=0.7
#         )



# # ==========================================
# # VIDEO GENERATOR FUNCTION
# # ==========================================


# def generate_video_windows(blueprint_json, topic):
#     """Generate enhanced video from blueprint"""
    
#     print(f"\n{'='*60}")
#     print(f"STAGE 3: Generating Enhanced Video for '{topic}'")
#     print(f"{'='*60}\n")
    
#     print("🎬 Rendering with advanced effects...")
#     print("⏳ Please wait 45-90 seconds...\n")
    
#     try:
#         os.makedirs('output', exist_ok=True)
#         output_name = topic.replace(' ', '_').replace(',', '').replace("'", '')
#         config.output_file = output_name
        
#         scene = UniversalGeneratedScene(blueprint_json)
#         scene.render()
        
#         # Find video
#         video_path = None
#         possible_paths = [
#             os.path.join('media', 'videos', '720p30'),
#             os.path.join('media', 'videos', '480p15'),
#             os.path.join('media', 'videos', '1080p60')
#         ]
        
#         print("🔍 Searching for generated video...\n")
        
#         for media_videos in possible_paths:
#             if os.path.exists(media_videos):
#                 mp4_files = [f for f in os.listdir(media_videos) if f.endswith('.mp4')]
#                 if mp4_files:
#                     latest_file = max(mp4_files, key=lambda f: os.path.getmtime(os.path.join(media_videos, f)))
#                     video_path = os.path.join(media_videos, latest_file)
#                     print(f"✅ Found video: {video_path}")
#                     break
        
#         if not video_path and os.path.exists('media'):
#             print("   Searching entire media folder...")
#             for root, dirs, files in os.walk('media'):
#                 for file in files:
#                     if file.endswith('.mp4') and output_name in file:
#                         video_path = os.path.join(root, file)
#                         print(f"✅ Found video: {video_path}")
#                         break
#                 if video_path:
#                     break
        
#         # Copy to output
#         if video_path and os.path.exists(video_path):
#             import shutil
#             final_path = f"output/{output_name}_FINAL.mp4"
#             shutil.copy(video_path, final_path)
            
#             print(f"\n{'='*60}")
#             print(f"✅ ENHANCED VIDEO COMPLETE!")
#             print(f"📹 Output: {final_path}")
#             print(f"💾 Size: {os.path.getsize(final_path) / (1024*1024):.2f} MB")
#             print(f"✨ Special effects: Enabled")
#             print(f"{'='*60}\n")
            
#             return final_path
#         else:
#             print(f"\n❌ Video not found in any location")
#             return None
    
#     except Exception as e:
#         print(f"\n❌ Error: {str(e)}")
#         import traceback
#         traceback.print_exc()
#         return None



# if __name__ == "__main__":
#     print("\n🎬 Enhanced Video Generator Ready\n")

from manim import *
import json
import os
import re
import numpy as np
import random


config.quality = "medium_quality"
config.preview = False


# ==========================================
# COLOR PALETTE
# ==========================================

# Map missing colors to Manim built-ins
CYAN = TEAL
GOLD = YELLOW_D

# Rest of your code...


class UniversalGeneratedScene(Scene):
    """Smart scene generator with topic-specific interactive animations"""
    
    def __init__(self, blueprint_data, **kwargs):
        self.blueprint = blueprint_data
        self.topic = blueprint_data.get('topic', 'Unknown Topic')
        super().__init__(**kwargs)
    
    def construct(self):
        self.camera.background_color = "#0a0e27"
        self.add_background_effects()
        self.render_smart_animation()
    
    def add_background_effects(self):
        """Add animated background gradient"""
        circles = VGroup()
        for i in range(3):
            circle = Circle(
                radius=2 + i * 1.5,
                stroke_width=0,
                fill_opacity=0.05,
                fill_color=BLUE
            ).shift(RIGHT * (i - 1) * 2)
            circles.add(circle)
        
        self.add(circles)
        self.play(
            circles.animate.shift(LEFT * 0.5).set_opacity(0.03),
            run_time=2,
            rate_func=there_and_back
        )
    
    def create_modern_title(self, text):
        """Create a modern animated title"""
        title = Text(text[:50], font_size=36, weight=BOLD, color=WHITE)
        underline = Line(
            start=title.get_left() + DOWN * 0.5,
            end=title.get_right() + DOWN * 0.5,
            color=BLUE, stroke_width=4
        )
        glow = underline.copy().set_stroke(width=12, opacity=0.3)
        left_bracket = Text("[", font_size=48, color=YELLOW).next_to(title, LEFT, buff=0.3)
        right_bracket = Text("]", font_size=48, color=YELLOW).next_to(title, RIGHT, buff=0.3)
        title_group = VGroup(glow, underline, title, left_bracket, right_bracket)
        
        self.play(FadeIn(title, scale=1.2), Create(underline), FadeIn(glow), run_time=0.8)
        self.play(Write(left_bracket), Write(right_bracket), run_time=0.4)
        self.wait(1.5)
        self.play(FadeOut(title_group), run_time=0.5)
    
    # ==========================================
    # SMART TOPIC DETECTION
    # ==========================================
    
    def render_smart_animation(self):
        """Detect topic and render appropriate animation"""
        
        self.create_modern_title(self.topic)
        
        topic_lower = self.topic.lower()
        
        # NEURAL NETWORKS / AI / ML
        if any(word in topic_lower for word in ['neural', 'neuron', 'deep learning', 'cnn', 'rnn', 'perceptron']):
            self.render_neural_network_animation()
        
        # ROCKET / SPACE / PHYSICS
        elif any(word in topic_lower for word in ['rocket', 'space', 'launch', 'thrust', 'propulsion']):
            self.render_rocket_animation()
        
        # BLOCKCHAIN / CRYPTO
        elif any(word in topic_lower for word in ['blockchain', 'crypto', 'bitcoin', 'ethereum', 'block chain']):
            self.render_blockchain_animation()
        
        # DNA / BIOLOGY
        elif any(word in topic_lower for word in ['dna', 'gene', 'genome', 'helix', 'biology']):
            self.render_dna_animation()
        
        # TREE / GRAPH ALGORITHMS
        elif any(word in topic_lower for word in ['tree', 'binary tree', 'graph', 'bfs', 'dfs']):
            self.render_tree_algorithm_animation()
        
        # SORTING ALGORITHMS
        elif any(word in topic_lower for word in ['sort', 'bubble sort', 'quick sort', 'merge sort']):
            self.render_sorting_animation()
        
        # PHYSICS - WAVES
        elif any(word in topic_lower for word in ['wave', 'sound', 'frequency', 'amplitude', 'oscillation']):
            self.render_wave_animation()
        
        # NETWORKING / INTERNET
        elif any(word in topic_lower for word in ['network', 'tcp', 'ip', 'internet', 'packet', 'protocol']):
            self.render_network_packet_animation()
        
        # CHEMICAL REACTIONS
        elif any(word in topic_lower for word in ['chemical', 'reaction', 'molecule', 'atom', 'chemistry']):
            self.render_chemical_reaction_animation()
        
        # SOLAR SYSTEM / PLANETS
        elif any(word in topic_lower for word in ['solar', 'planet', 'orbit', 'sun', 'astronomy']):
            self.render_solar_system_animation()
        
        # DEFAULT: Use generic scene-by-scene rendering
        else:
            self.render_generic_scenes()
        
        self.create_end_card()
    
    # ==========================================
    # TOPIC-SPECIFIC ANIMATIONS
    # ==========================================
    
    def render_neural_network_animation(self):
        """Interactive Neural Network with flowing signals"""
        
        title = Text("Neural Network", font_size=22, color=CYAN, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title, run_time=0.5))
        
        # Network architecture [3, 4, 4, 2]
        layers = [3, 4, 4, 2]
        layer_spacing = 3
        neuron_radius = 0.25
        
        neurons = []
        connections = []
        
        # Create neurons
        for l_idx, layer_size in enumerate(layers):
            layer_neurons = []
            x_pos = -4.5 + l_idx * layer_spacing
            
            for n_idx in range(layer_size):
                y_pos = (layer_size - 1) * 0.8 / 2 - n_idx * 0.8
                
                neuron = Circle(
                    radius=neuron_radius,
                    color=BLUE,
                    fill_opacity=0.8,
                    stroke_width=2
                )
                neuron.move_to([x_pos, y_pos, 0])
                layer_neurons.append(neuron)
            
            neurons.append(layer_neurons)
        
        # Create connections
        for l_idx in range(len(layers) - 1):
            for n1 in neurons[l_idx]:
                for n2 in neurons[l_idx + 1]:
                    line = Line(
                        n1.get_center(),
                        n2.get_center(),
                        color=GRAY,
                        stroke_width=1,
                        stroke_opacity=0.3
                    )
                    connections.append(line)
        
        # Animate network creation
        self.play(
            *[Create(conn) for conn in connections],
            run_time=1.5
        )
        
        self.play(
            *[FadeIn(neuron, scale=0.5) for layer in neurons for neuron in layer],
            run_time=1
        )
        
        # Forward propagation animation
        for _ in range(2):
            for l_idx in range(len(layers) - 1):
                # Activate current layer
                self.play(
                    *[neuron.animate.set_color(GREEN) for neuron in neurons[l_idx]],
                    run_time=0.3
                )
                
                # Signal flows through connections
                active_connections = []
                for n1 in neurons[l_idx]:
                    for n2 in neurons[l_idx + 1]:
                        for conn in connections:
                            if np.allclose(conn.get_start(), n1.get_center(), atol=0.01):
                                if np.allclose(conn.get_end(), n2.get_center(), atol=0.01):
                                    active_connections.append(conn)
                
                self.play(
                    *[conn.animate.set_stroke(color=YELLOW, width=3, opacity=0.8) 
                      for conn in active_connections],
                    run_time=0.4
                )
                
                # Reset connections
                self.play(
                    *[conn.animate.set_stroke(color=GRAY, width=1, opacity=0.3) 
                      for conn in active_connections],
                    run_time=0.2
                )
                
                # Reset previous layer
                self.play(
                    *[neuron.animate.set_color(BLUE) for neuron in neurons[l_idx]],
                    run_time=0.2
                )
        
        # Final output activation
        self.play(
            *[neuron.animate.set_color(RED).scale(1.3) for neuron in neurons[-1]],
            run_time=0.5
        )
        
        self.wait(1.5)
        self.play(
            FadeOut(VGroup(*[n for layer in neurons for n in layer], *connections, title)),
            run_time=0.5
        )
    
    
    def render_rocket_animation(self):
        """Animated rocket launch with thrust"""
        
        title = Text("Rocket Launch", font_size=22, color=ORANGE, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title, run_time=0.5))
        
        # Ground
        ground = Line(LEFT * 7, RIGHT * 7, color=GREEN, stroke_width=5)
        ground.shift(DOWN * 3)
        self.play(Create(ground), run_time=0.4)
        
        # Rocket body
        rocket_body = RoundedRectangle(
            width=0.6, height=2.5,
            corner_radius=0.1,
            color=WHITE,
            fill_opacity=0.9,
            stroke_width=3
        ).shift(DOWN * 1.5)
        
        # Rocket nose (triangle)
        nose = Triangle(color=RED, fill_opacity=1, stroke_width=2)
        nose.scale(0.4)
        nose.rotate(-PI/2)
        nose.next_to(rocket_body, UP, buff=0)
        
        # Fins
        left_fin = Triangle(color=BLUE, fill_opacity=0.8)
        left_fin.scale(0.3)
        left_fin.rotate(PI)
        left_fin.next_to(rocket_body, DOWN + LEFT, buff=0)
        
        right_fin = Triangle(color=BLUE, fill_opacity=0.8)
        right_fin.scale(0.3)
        right_fin.rotate(PI)
        right_fin.next_to(rocket_body, DOWN + RIGHT, buff=0)
        
        # Window
        window = Circle(radius=0.15, color=BLUE, fill_opacity=1)
        window.move_to(rocket_body.get_center() + UP * 0.5)
        
        rocket = VGroup(rocket_body, nose, left_fin, right_fin, window)
        
        self.play(FadeIn(rocket, shift=UP*0.5), run_time=0.6)
        
        # Countdown
        countdown = Text("3", font_size=48, color=YELLOW, weight=BOLD)
        countdown.shift(RIGHT * 3)
        
        for num in ["3", "2", "1", "🚀"]:
            countdown.become(Text(num, font_size=48, color=YELLOW, weight=BOLD).shift(RIGHT * 3))
            self.play(FadeIn(countdown, scale=1.5), run_time=0.3)
            self.play(FadeOut(countdown, scale=0.5), run_time=0.3)
        
        # Thrust flames
        def create_flame():
            flame = VGroup()
            for i in range(3):
                particle = Triangle(color=random.choice([RED, ORANGE, YELLOW]))
                particle.scale(0.2 + random.random() * 0.2)
                particle.move_to(rocket_body.get_bottom() + DOWN * (0.2 + i * 0.3) + 
                               LEFT * random.uniform(-0.2, 0.2))
                flame.add(particle)
            return flame
        
        # Launch sequence
        flames = []
        for _ in range(5):
            flame = create_flame()
            flames.append(flame)
            self.add(flame)
        
        # Rocket lifts off
        self.play(
            rocket.animate.shift(UP * 6),
            *[flame.animate.shift(UP * 6).set_opacity(0) for flame in flames],
            run_time=3,
            rate_func=rush_from
        )
        
        # Add smoke trail
        smoke_dots = VGroup(*[
            Dot(color=GRAY, radius=0.1).move_to(rocket.get_bottom() + DOWN * i * 0.5)
            for i in range(8)
        ])
        
        self.play(FadeIn(smoke_dots, lag_ratio=0.2), run_time=0.8)
        
        self.wait(1)
        self.play(
            FadeOut(VGroup(rocket, ground, smoke_dots, *flames, title)),
            run_time=0.5
        )
    
    
    def render_blockchain_animation(self):
        """Blockchain with connected blocks"""
        
        title = Text("Blockchain", font_size=22, color=GOLD, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title, run_time=0.5))
        
        blocks = VGroup()
        chains = VGroup()
        
        for i in range(4):
            # Block
            block = RoundedRectangle(
                width=1.8, height=1.5,
                corner_radius=0.15,
                color=BLUE,
                fill_opacity=0.3,
                stroke_width=3
            )
            block.shift(LEFT * (4.5 - i * 3))
            
            # Block number
            block_num = Text(f"Block {i+1}", font_size=14, color=WHITE, weight=BOLD)
            block_num.move_to(block.get_top() + DOWN * 0.3)
            
            # Hash visualization
            hash_lines = VGroup(*[
                Line(LEFT * 0.7, RIGHT * 0.7, color=GREEN, stroke_width=2)
                .move_to(block.get_center() + DOWN * 0.1 + DOWN * j * 0.25)
                for j in range(3)
            ])
            
            block_group = VGroup(block, block_num, hash_lines)
            blocks.add(block_group)
            
            # Chain link
            if i > 0:
                chain = Arrow(
                    blocks[i-1][0].get_right(),
                    block.get_left(),
                    color=YELLOW,
                    stroke_width=5,
                    buff=0.1
                )
                chains.add(chain)
        
        # Animate blockchain creation
        for i, block in enumerate(blocks):
            self.play(FadeIn(block, scale=0.8), run_time=0.5)
            
            # Mining animation
            self.play(
                block[2].animate.set_color(YELLOW),
                Flash(block[0], color=YELLOW),
                run_time=0.4
            )
            self.play(block[2].animate.set_color(GREEN), run_time=0.3)
            
            if i < len(chains):
                self.play(Create(chains[i]), run_time=0.4)
        
        # Show immutability - try to change block 2
        tamper_mark = Text("❌", font_size=40, color=RED).move_to(blocks[1])
        
        self.play(FadeIn(tamper_mark, scale=1.5), run_time=0.4)
        self.play(
            blocks[1][0].animate.set_color(RED),
            *[blocks[i][0].animate.set_color(RED) for i in range(2, 4)],
            run_time=0.6
        )
        
        self.wait(0.5)
        
        # Reset
        self.play(
            FadeOut(tamper_mark),
            *[blocks[i][0].animate.set_color(BLUE) for i in range(1, 4)],
            run_time=0.5
        )
        
        self.wait(1)
        self.play(FadeOut(VGroup(blocks, chains, title)), run_time=0.5)
    
    
    def render_dna_animation(self):
        """DNA double helix animation"""
        
        title = Text("DNA Structure", font_size=22, color=GREEN, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title, run_time=0.5))
        
        # Create DNA helix
        num_pairs = 12
        helix_height = 6
        
        left_strand = []
        right_strand = []
        connections = []
        
        for i in range(num_pairs):
            t = i / num_pairs
            angle = t * 4 * PI
            y = -helix_height/2 + t * helix_height
            
            # Left strand nucleotide
            left_dot = Dot(
                point=[1.5 * np.cos(angle), y, 0],
                color=BLUE,
                radius=0.15
            )
            left_strand.append(left_dot)
            
            # Right strand nucleotide
            right_dot = Dot(
                point=[1.5 * np.cos(angle + PI), y, 0],
                color=RED,
                radius=0.15
            )
            right_strand.append(right_dot)
            
            # Base pair connection
            connection = Line(
                left_dot.get_center(),
                right_dot.get_center(),
                color=YELLOW,
                stroke_width=2
            )
            connections.append(connection)
        
        # Animate DNA formation
        self.play(
            *[FadeIn(dot, scale=0.5) for dot in left_strand + right_strand],
            run_time=1.5,
            lag_ratio=0.05
        )
        
        self.play(
            *[Create(conn) for conn in connections],
            run_time=1,
            lag_ratio=0.05
        )
        
        # Rotate the helix
        dna = VGroup(*left_strand, *right_strand, *connections)
        
        self.play(
            Rotate(dna, angle=2*PI, axis=UP),
            run_time=3,
            rate_func=linear
        )
        
        self.wait(1)
        self.play(FadeOut(VGroup(dna, title)), run_time=0.5)
    
    
    def render_tree_algorithm_animation(self):
        """Binary tree traversal animation"""
        
        title = Text("Binary Tree", font_size=22, color=PURPLE, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title, run_time=0.5))
        
        # Tree structure
        node_positions = {
            1: [0, 2, 0],
            2: [-2, 0.5, 0],
            3: [2, 0.5, 0],
            4: [-3, -1, 0],
            5: [-1, -1, 0],
            6: [1, -1, 0],
            7: [3, -1, 0]
        }
        
        nodes = {}
        edges = []
        
        # Create nodes
        for node_id, pos in node_positions.items():
            circle = Circle(radius=0.35, color=BLUE, fill_opacity=0.8, stroke_width=3)
            circle.move_to(pos)
            label = Text(str(node_id), font_size=20, color=WHITE, weight=BOLD)
            label.move_to(pos)
            nodes[node_id] = VGroup(circle, label)
        
        # Create edges
        connections = [(1,2), (1,3), (2,4), (2,5), (3,6), (3,7)]
        for parent, child in connections:
            edge = Line(
                nodes[parent][0].get_center(),
                nodes[child][0].get_center(),
                color=GRAY,
                stroke_width=3
            )
            edges.append(edge)
        
        # Animate tree creation
        self.play(*[Create(edge) for edge in edges], run_time=1)
        self.play(*[FadeIn(node, scale=0.5) for node in nodes.values()], run_time=1)
        
        # BFS Traversal animation
        traversal_order = [1, 2, 3, 4, 5, 6, 7]
        
        for node_id in traversal_order:
            self.play(
                nodes[node_id][0].animate.set_color(GREEN).scale(1.3),
                Flash(nodes[node_id][0], color=YELLOW),
                run_time=0.5
            )
            self.wait(0.3)
            self.play(
                nodes[node_id][0].animate.scale(1/1.3),
                run_time=0.2
            )
        
        self.wait(1)
        self.play(
            FadeOut(VGroup(*nodes.values(), *edges, title)),
            run_time=0.5
        )
    
    
    def render_sorting_animation(self):
        """Sorting algorithm visualization"""
        
        title = Text("Sorting Algorithm", font_size=22, color=RED, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title, run_time=0.5))
        
        # Create bars
        values = [5, 2, 8, 1, 9, 3, 7, 4, 6]
        max_val = max(values)
        bars = VGroup()
        
        for i, val in enumerate(values):
            height = val / max_val * 3
            bar = Rectangle(
                width=0.6,
                height=height,
                color=BLUE,
                fill_opacity=0.8,
                stroke_width=2
            )
            bar.move_to([-4 + i * 1, -2 + height/2, 0])
            
            label = Text(str(val), font_size=16, color=WHITE)
            label.next_to(bar, DOWN, buff=0.2)
            
            bars.add(VGroup(bar, label))
        
        self.play(*[FadeIn(bar, shift=UP) for bar in bars], run_time=1)
        
        # Bubble sort visualization
        n = len(values)
        for i in range(n):
            for j in range(0, n-i-1):
                # Highlight comparing bars
                self.play(
                    bars[j][0].animate.set_color(YELLOW),
                    bars[j+1][0].animate.set_color(YELLOW),
                    run_time=0.2
                )
                
                # Swap if needed
                if values[j] > values[j+1]:
                    # Swap values
                    values[j], values[j+1] = values[j+1], values[j]
                    
                    # Swap positions
                    pos1 = bars[j].get_center()
                    pos2 = bars[j+1].get_center()
                    
                    self.play(
                        bars[j].animate.move_to(pos2),
                        bars[j+1].animate.move_to(pos1),
                        run_time=0.4
                    )
                    
                    # Swap in list
                    bars[j], bars[j+1] = bars[j+1], bars[j]
                
                # Reset color
                self.play(
                    bars[j][0].animate.set_color(BLUE),
                    bars[j+1][0].animate.set_color(BLUE),
                    run_time=0.2
                )
            
            # Mark sorted
            bars[n-1-i][0].set_color(GREEN)
        
        # All sorted
        self.play(*[bar[0].animate.set_color(GREEN) for bar in bars], run_time=0.5)
        
        self.wait(1.5)
        self.play(FadeOut(VGroup(bars, title)), run_time=0.5)
    
    
    def render_wave_animation(self):
        """Wave oscillation animation"""
        
        title = Text("Wave Motion", font_size=22, color=BLUE, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title, run_time=0.5))
        
        # Axes
        axes = Axes(
            x_range=[0, 10, 1],
            y_range=[-2, 2, 1],
            x_length=10,
            y_length=4,
            axis_config={"color": GRAY}
        )
        
        self.play(Create(axes), run_time=0.8)
        
        # Wave function
        def wave_func(x, time=0):
            return np.sin(x - time * 2)
        
        wave = always_redraw(lambda: axes.plot(
            lambda x: wave_func(x, self.time),
            color=BLUE,
            stroke_width=4
        ))
        
        # Animated particles on wave
        particles = VGroup(*[
            Dot(color=YELLOW, radius=0.1)
            for _ in range(10)
        ])
        
        def update_particles(mob):
            for i, particle in enumerate(mob):
                x = i
                y = wave_func(x, self.time)
                particle.move_to(axes.c2p(x, y))
        
        particles.add_updater(update_particles)
        
        self.add(wave, particles)
        self.wait(0.5)
        
        # Animate wave
        self.play(self.time_tracker.animate.set_value(10), run_time=5, rate_func=linear)
        
        particles.clear_updaters()
        
        self.wait(0.5)
        self.play(FadeOut(VGroup(axes, wave, particles, title)), run_time=0.5)
    
    def time_tracker(self):
        """Time tracker for wave animation"""
        return ValueTracker(0)
    
    @property
    def time(self):
        """Get current time"""
        if not hasattr(self, '_time_tracker'):
            self._time_tracker = ValueTracker(0)
        return self._time_tracker.get_value()
    
    
    def render_network_packet_animation(self):
        """Network packet transfer animation"""
        
        title = Text("Network Packet Transfer", font_size=22, color=GREEN, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title, run_time=0.5))
        
        # Devices
        device1 = VGroup(
            RoundedRectangle(width=1.5, height=1.2, corner_radius=0.15, 
                           color=BLUE, fill_opacity=0.5),
            Text("💻", font_size=40)
        ).shift(LEFT * 5)
        
        device2 = VGroup(
            RoundedRectangle(width=1.5, height=1.2, corner_radius=0.15,
                           color=GREEN, fill_opacity=0.5),
            Text("🖥️", font_size=40)
        ).shift(RIGHT * 5)
        
        self.play(FadeIn(device1), FadeIn(device2), run_time=0.6)
        
        # Network line
        network_line = Line(device1.get_right(), device2.get_left(), color=GRAY, stroke_width=3)
        self.play(Create(network_line), run_time=0.5)
        
        # Send packets
        for i in range(5):
            packet = Square(side_length=0.4, color=YELLOW, fill_opacity=0.8)
            packet.move_to(device1.get_right())
            
            packet_label = Text(f"P{i+1}", font_size=12, color=BLACK, weight=BOLD)
            packet_label.move_to(packet)
            
            packet_group = VGroup(packet, packet_label)
            
            self.play(FadeIn(packet_group, scale=0.5), run_time=0.2)
            self.play(
                packet_group.animate.move_to(device2.get_left()),
                run_time=0.8,
                rate_func=linear
            )
            self.play(FadeOut(packet_group, scale=0.5), run_time=0.2)
            
            # Device 2 flashes
            self.play(
                device2[0].animate.set_color(YELLOW),
                rate_func=there_and_back,
                run_time=0.3
            )
        
        self.wait(1)
        self.play(FadeOut(VGroup(device1, device2, network_line, title)), run_time=0.5)
    
    
    def render_chemical_reaction_animation(self):
        """Chemical reaction animation"""
        
        title = Text("Chemical Reaction", font_size=22, color=ORANGE, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title, run_time=0.5))
        
        # Reactants
        h2o_text = Text("H₂O", font_size=36, color=BLUE)
        h2o_text.shift(LEFT * 4)
        
        co2_text = Text("CO₂", font_size=36, color=GREEN)
        co2_text.shift(LEFT * 2)
        
        plus = Text("+", font_size=36, color=WHITE).shift(LEFT * 3)
        
        self.play(Write(h2o_text), Write(plus), Write(co2_text), run_time=1)
        
        # Reaction arrow
        arrow = Arrow(LEFT * 0.5, RIGHT * 2, color=YELLOW, stroke_width=6)
        self.play(Create(arrow), run_time=0.6)
        
        # Energy burst
        explosion = Star(n=8, outer_radius=1, color=ORANGE, fill_opacity=0.5)
        explosion.move_to(arrow.get_center() + UP * 0.5)
        
        self.play(
            FadeIn(explosion, scale=0.1),
            Flash(explosion, color=YELLOW),
            run_time=0.5
        )
        self.play(FadeOut(explosion, scale=2), run_time=0.5)
        
        # Products
        h2co3_text = Text("H₂CO₃", font_size=36, color=RED)
        h2co3_text.shift(RIGHT * 4)
        
        self.play(Write(h2co3_text), run_time=0.8)
        
        self.wait(1.5)
        self.play(
            FadeOut(VGroup(h2o_text, co2_text, plus, arrow, h2co3_text, title)),
            run_time=0.5
        )
    
    
    def render_solar_system_animation(self):
        """Solar system with orbiting planets"""
        
        title = Text("Solar System", font_size=22, color=YELLOW, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title, run_time=0.5))
        
        # Sun
        sun = Circle(radius=0.5, color=YELLOW, fill_opacity=1)
        sun_glow = Circle(radius=0.7, color=YELLOW, fill_opacity=0.3, stroke_width=0)
        
        self.play(FadeIn(VGroup(sun_glow, sun), scale=0.5), run_time=0.6)
        
        # Planets
        planets_data = [
            ("Mercury", 1.2, 0.15, GRAY, 3),
            ("Venus", 1.8, 0.2, ORANGE, 4),
            ("Earth", 2.5, 0.22, BLUE, 5),
            ("Mars", 3.2, 0.18, RED, 6)
        ]
        
        orbits = VGroup()
        planets = []
        
        for name, radius, size, color, speed in planets_data:
            # Orbit
            orbit = Circle(radius=radius, color=GRAY, stroke_width=1, stroke_opacity=0.4)
            orbits.add(orbit)
            
            # Planet
            planet = Circle(radius=size, color=color, fill_opacity=0.9)
            planet.move_to([radius, 0, 0])
            
            planets.append((planet, radius, speed))
        
        self.play(Create(orbits), run_time=1)
        self.play(*[FadeIn(p[0], scale=0.5) for p in planets], run_time=0.8)
        
        # Animate orbits
        def update_planet(planet, radius, speed):
            def updater(mob, dt):
                angle = dt * speed / 10
                current_angle = np.arctan2(mob.get_y(), mob.get_x())
                new_angle = current_angle + angle
                mob.move_to([radius * np.cos(new_angle), radius * np.sin(new_angle), 0])
            return updater
        
        for planet, radius, speed in planets:
            planet.add_updater(update_planet(planet, radius, speed))
        
        self.wait(8)
        
        for planet, _, _ in planets:
            planet.clear_updaters()
        
        self.play(
            FadeOut(VGroup(*[p[0] for p in planets], orbits, sun, sun_glow, title)),
            run_time=0.5
        )
    
    
    # ==========================================
    # GENERIC FALLBACK SCENES
    # ==========================================
    
    def render_generic_scenes(self):
        """Fallback to generic scene rendering"""
        
        for i, scene_data in enumerate(self.blueprint.get('storyboard', [])[:6]):
            text_content = ""
            for element in scene_data.get('element_list', []):
                if element.get('type') == 'text':
                    text_content = element.get('content', '')
                    break
            
            concept = scene_data.get('concept', text_content if text_content else f"Scene {i+1}")
            
            # Simple concept card
            title = Text(concept[:50], font_size=20, color=YELLOW, weight=BOLD)
            title.to_edge(UP, buff=0.3)
            
            box = RoundedRectangle(
                corner_radius=0.3, width=7, height=3,
                color=BLUE, fill_opacity=0.2, stroke_width=4
            )
            
            desc = Text(text_content[:100] if text_content else concept, 
                       font_size=16, color=WHITE)
            desc.move_to(box)
            desc.set_width(min(desc.width, 6))
            
            self.play(Write(title, run_time=0.5))
            self.play(FadeIn(box, scale=0.9), run_time=0.4)
            self.play(Write(desc), run_time=0.7)
            
            self.wait(1.5)
            self.play(FadeOut(VGroup(title, box, desc)), run_time=0.5)
    
    
    # ==========================================
    # END CARD
    # ==========================================
    
    def create_end_card(self):
        """Professional end card"""
        thanks = Text("Thanks for Watching!", font_size=32, color=YELLOW, weight=BOLD)
        
        circle = Circle(radius=2, color=BLUE, stroke_width=4)
        circle_glow = circle.copy().set_stroke(width=12, opacity=0.3)
        
        like = Text("👍", font_size=40).shift(LEFT * 1.5 + DOWN * 0.3)
        subscribe = Text("🔔", font_size=40).shift(RIGHT * 1.5 + DOWN * 0.3)
        
        self.play(
            FadeIn(circle_glow),
            Create(circle),
            Write(thanks),
            run_time=0.8
        )
        self.play(
            FadeIn(like, scale=0.5),
            FadeIn(subscribe, scale=0.5),
            run_time=0.5
        )
        
        self.play(
            circle.animate.scale(1.1),
            circle_glow.animate.set_stroke(opacity=0.6),
            rate_func=there_and_back,
            run_time=1
        )
        
        self.wait(1.5)
        self.play(
            FadeOut(VGroup(thanks, circle, circle_glow, like, subscribe)),
            run_time=0.7
        )



# ==========================================
# VIDEO GENERATOR FUNCTION
# ==========================================


def generate_video_windows(blueprint_json, topic):
    """Generate topic-specific interactive video"""
    
    print(f"\n{'='*60}")
    print(f"STAGE 3: Generating Interactive Video for '{topic}'")
    print(f"{'='*60}\n")
    
    print("🎬 Detecting topic and rendering custom animations...")
    print("⏳ Please wait 60-120 seconds...\n")
    
    try:
        os.makedirs('output', exist_ok=True)
        output_name = topic.replace(' ', '_').replace(',', '').replace("'", '')
        config.output_file = output_name
        
        scene = UniversalGeneratedScene(blueprint_json)
        scene.render()
        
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
        
        if video_path and os.path.exists(video_path):
            import shutil
            final_path = f"output/{output_name}_FINAL.mp4"
            shutil.copy(video_path, final_path)
            
            print(f"\n{'='*60}")
            print(f"✅ INTERACTIVE VIDEO COMPLETE!")
            print(f"📹 Output: {final_path}")
            print(f"💾 Size: {os.path.getsize(final_path) / (1024*1024):.2f} MB")
            print(f"🎨 Custom animations: Enabled")
            print(f"{'='*60}\n")
            
            return final_path
        else:
            print(f"\n❌ Video not found")
            return None
    
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return None



if __name__ == "__main__":
    print("\n🎬 Interactive Video Generator Ready\n")
